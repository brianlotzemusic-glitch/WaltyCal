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

\bookpart {  \header { title = "No. 1" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Sing every long note with a warm, connected sound, and let the tune pass from the woodwinds to the brass like a conversation." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \major \tempo "Andante" 4 = 66 \mark \default g'1--\p | % 1
  c'1-- \breathe | % 2
  c'1-- | % 3
  g'1-- \breathe | % 4
  g'1-- | % 5
  c'1-- \breathe | % 6
  fis'1-- | % 7
  g'1-- \breathe | % 8
  \break
  \mark \default b4-.\mp r4 fis'4-. r4 | % 9
  c'4-. r4 g'4-. r4 | % 10
  c'4-. r4 g'4-. r4 | % 11
  g'4-. r4 d'4-. r4 | % 12
  g'4-.\< r4 d'4-. r4 | % 13
  c'4-. r4 g'4-. r4 | % 14
  c'4-. r4 e'4-. r4 | % 15
  d'4-.\! r4 fis'4-. r4 | % 16
  \break
  \mark \default g'4--\f b4-- d'4-- g'4-- | % 17
  c'4-- g'4-- g'4-- d'4-- \breathe | % 18
  b4-- d'4-- fis'4-- c'4-- | % 19
  e'4-- b4-- b4-- fis'4-- \breathe | % 20
  c'4--\< e'4-- g'4-- d'4-- | % 21
  d'4-- fis'4-- fis'4-- e'4-- \breathe | % 22
  c'4-- c'4-- e'4-- d'4-- | % 23
  d'4--\! fis'4-- fis'4-- e'4-- \breathe | % 24
  \break
  \mark \default g'2\mf g'2 | % 25
  g'1 \breathe | % 26
  c'2 c'2 | % 27
  d'1 \breathe | % 28
  g'4\> g'4 g'2 | % 29
  c'4 c'4 c'2 \breathe | % 30
  fis'2^\markup { \italic "rit." } fis'2 | % 31
  g'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 2" opus = "A short bass theme repeats four times and every time another layer joins. Keep your own line steady and in balance, and hear the bass underneath everything." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \major \tempo "Adagio" 4 = 58 \mark \default c'1--\p | % 1
  g'1-- \breathe | % 2
  c'1-- | % 3
  e'1-- \breathe | % 4
  f'1-- | % 5
  c'1-- \breathe | % 6
  f'1-- | % 7
  g'1-- \breathe | % 8
  \break
  \mark \default c'4-.\mp r4 g'4-. r4 | % 9
  g'4-. r4 d'4-. r4 | % 10
  c'4-. r4 e'4-. r4 | % 11
  g'4-. r4 b4-. r4 | % 12
  f'4-.\< r4 c'4-. r4 | % 13
  c'4-. r4 g'4-. r4 | % 14
  f'4-. r4 c'4-. r4 | % 15
  g'4-.\! r4 d'4-. r4 | % 16
  \break
  \mark \default c'4--\mf e'4-- g'4-- d'4-- | % 17
  g'4-- d'4-- d'4-- g'4-- \breathe | % 18
  c'4-- c'4-- e'4-- d'4-- | % 19
  g'4-- b4-- b4-- g'4-- \breathe | % 20
  f'4--\< c'4-- c'4-- g'4-- | % 21
  c'4-- g'4-- g'4-- d'4-- \breathe | % 22
  f'4-- c'4-- c'4-- g'4-- | % 23
  g'4--\! d'4-- d'4-- g'4-- \breathe | % 24
  \break
  \mark \default c'2--\f g'2-- | % 25
  g'2-- \breathe d'2-- | % 26
  c'2-- e'2-- \breathe | % 27
  g'2-- b2-- | % 28
  f'2--\> \breathe c'2-- | % 29
  c'2-- g'2-- \breathe | % 30
  b2--^\markup { \italic "rit." } d'2-- | % 31
  c'2--\!\mp \breathe g'2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 3" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 3" opus = "The same tune enters again four bars later, so you are always playing a different bar from your neighbours. Count your entrance and listen across the band." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \major \tempo "Moderato" 4 = 84 \mark \default d'1--\mp | % 1
  b1-- | % 2
  g'1-- \breathe | % 3
  cis'1-- | % 4
  fis'1-- | % 5
  b1-- \breathe | % 6
  g'1-- | % 7
  cis'1-- | % 8
  \break
  \mark \default d'4-. r4 fis'4-. r4 | % 9
  b4-. r4 fis'4-. r4 | % 10
  g'4-. r4 d'4-. r4 | % 11
  cis'4-. r4 e'4-. r4 | % 12
  fis'4-.\< r4 fis'4-. r4 | % 13
  b4-. r4 fis'4-. r4 | % 14
  g'4-. r4 d'4-. r4 | % 15
  cis'4-.\! r4 e'4-. r4 | % 16
  \break
  \mark \default d'4--\mf fis'4-- fis'4-- e'4-- | % 17
  b4-- fis'4-- fis'4-- cis'4-- | % 18
  g'4-- b4-- d'4-- g'4-- \breathe | % 19
  cis'4-- e'4-- e'4-- d'4-- | % 20
  fis'4--\< fis'4-- fis'4-- g'4-- | % 21
  b4-- fis'4-- fis'4-- cis'4-- \breathe | % 22
  g'4-- b4-- d'4-- g'4-- | % 23
  cis'4--\! e'4-- e'4-- d'4-- | % 24
  \break
  \mark \default d'2--\f \breathe fis'2-- | % 25
  b2-- fis'2-- | % 26
  g'2-- d'2-- \breathe | % 27
  cis'2-- e'2-- | % 28
  fis'2--\> fis'2-- | % 29
  g'2-- \breathe d'2-- | % 30
  cis'2--^\markup { \italic "rit." } e'2-- | % 31
  d'2--\!\mp fis'2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 4" opus = "Play the quarter notes short and crisp, with a strong beat 1 in every bar, and keep the tempo steady: the drums set the pace." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key g \major \tempo "March" 2 = 54 \mark \default g'4-.\mf r4 d'4-. r4 | % 1
  g'4-. r4 d'4-. r4 | % 2
  d'4-. r4 fis'4-. r4 | % 3
  d'4-. r4 fis'4-. r4 | % 4
  g'4-. r4 d'4-. r4 | % 5
  g'4-. r4 d'4-. r4 | % 6
  fis'4-. r4 fis'4-. r4 | % 7
  g'4-. r4 d'4-. r4 | % 8
  \break
  \mark \default g'4-.\f r4 d'4-. r4 | % 9
  g'4-. r4 d'4-. r4 | % 10
  d'4-. r4 fis'4-. r4 | % 11
  d'4-. r4 fis'4-. r4 | % 12
  g'4-.\< r4 d'4-. r4 | % 13
  c'4-. r4 g'4-. r4 | % 14
  c'4-. r4 e'4-. r4 | % 15
  d'4-.\! r4 fis'4-. r4 | % 16
  \break
  \mark \default g'4-. r4 d'4-. r4 | % 17
  g'4-. r4 d'4-. r4 | % 18
  b4-. r4 fis'4-. r4 | % 19
  b4-. r4 fis'4-. r4 | % 20
  e'4-.\< r4 b4-. r4 | % 21
  c'4-. r4 g'4-. r4 | % 22
  c'4-. r4 e'4-. r4 | % 23
  d'4-.\! r4 fis'4-. r4 | % 24
  \break
  \mark \default g'4-.\ff r4 d'4-. r4 | % 25
  g'4-. r4 d'4-. r4 | % 26
  c'4-. r4 e'4-. r4 | % 27
  c'4-. r4 g'4-. r4 | % 28
  c'4-.\> r4 g'4-. r4 | % 29
  c'4-. r4 e'4-. r4 | % 30
  fis'4-.^\markup { \italic "rit." } r4 fis'4-. r4 | % 31
  g'4-.\!\mp r4 d'4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 5" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 5" opus = "Listen for the bass theme coming round again under a different tune each time, and match the length of your notes to the players around you." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \major \tempo "Andante" 4 = 76 \mark \default d'1--\p | % 1
  cis'1-- \breathe | % 2
  b1-- | % 3
  fis'1-- \breathe | % 4
  g'1-- | % 5
  d'1-- \breathe | % 6
  g'1-- | % 7
  cis'1-- \breathe | % 8
  \break
  \mark \default fis'4-.\mp r4 fis'4-. r4 | % 9
  cis'4-. r4 e'4-. r4 | % 10
  b4-. r4 fis'4-. r4 | % 11
  fis'4-. r4 cis'4-. r4 | % 12
  b4-.\< r4 d'4-. r4 | % 13
  d'4-. r4 fis'4-. r4 | % 14
  g'4-. r4 d'4-. r4 | % 15
  cis'4-.\! r4 e'4-. r4 | % 16
  \break
  \mark \default fis'4--\f fis'4-- fis'4-- g'4-- | % 17
  cis'4-- e'4-- e'4-- d'4-- \breathe | % 18
  b4-- d'4-- fis'4-- cis'4-- | % 19
  fis'4-- cis'4-- cis'4-- g'4-- \breathe | % 20
  b4--\< b4-- d'4-- cis'4-- | % 21
  d'4-- fis'4-- fis'4-- e'4-- \breathe | % 22
  g'4-- b4-- d'4-- g'4-- | % 23
  cis'4--\! e'4-- e'4-- d'4-- \breathe | % 24
  \break
  \mark \default d'2--\mf fis'2-- | % 25
  cis'2-- e'2-- \breathe | % 26
  b2-- fis'2-- | % 27
  fis'2-- cis'2-- \breathe | % 28
  g'2--\> d'2-- | % 29
  fis'2-- fis'2-- \breathe | % 30
  cis'2--^\markup { \italic "rit." } e'2-- | % 31
  fis'2--\!\mp fis'2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 6" opus = "Keep it light and bouncy: short notes, a steady pulse, and the off-beat notes in the accompaniment placed exactly between the beats." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \major \tempo "Allegretto" 4 = 104 \mark \default c'2--\mf g'2-- | % 1
  c'2-- e'2-- | % 2
  f'2-- f'2-- \breathe | % 3
  g'2-- d'2-- | % 4
  c'2-- g'2-- | % 5
  c'2-- g'2-- \breathe | % 6
  b2-- d'2-- | % 7
  c'2-- g'2-- | % 8
  \break
  \mark \default c'4-.\mp r4 e'4-. r4 | % 9
  e'4-. r4 b4-. r4 | % 10
  d'4-. r4 f'4-. r4 | % 11
  d'4-. r4 f'4-. r4 | % 12
  g'4-.\< r4 b4-. r4 | % 13
  f'4-. r4 c'4-. r4 | % 14
  c'4-. r4 g'4-. r4 | % 15
  g'4-.\! r4 d'4-. r4 | % 16
  \break
  \mark \default c'2--\mf g'2-- | % 17
  c'2-- g'2-- | % 18
  b2-- d'2-- \breathe | % 19
  c'2-- g'2-- | % 20
  c'2--\< e'2-- | % 21
  f'2-- c'2-- \breathe | % 22
  d'2-- f'2-- | % 23
  g'2--\! d'2-- | % 24
  \break
  \mark \default c'4--\f e'4-- g'4-- d'4-- \breathe | % 25
  c'4-- e'4-- e'4-- d'4-- | % 26
  d'4-- f'4-- f'4-- e'4-- | % 27
  g'4-- d'4-- d'4-- g'4-- \breathe | % 28
  c'4--\> c'4-- e'4-- d'4-- | % 29
  d'4-- f'4-- f'4-- e'4-- | % 30
  b4--^\markup { \italic "rit." } b4-- d'4-- c'4-- \breathe | % 31
  c'4--\!\mp g'4-- g'4-- d'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 7" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 7" opus = "Play very softly and smoothly, as if rocking a baby: no accents, just long, even, gentle sounds that blend into one." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \major \tempo "Lento" 4 = 54 \mark \default d'1--\pp | % 1
  d'1-- \breathe | % 2
  d'1-- | % 3
  cis'1-- \breathe | % 4
  d'1-- | % 5
  d'1-- \breathe | % 6
  cis'1-- | % 7
  d'1-- \breathe | % 8
  \break
  \mark \default d'1--\p | % 9
  b1-- \breathe | % 10
  e'1-- | % 11
  cis'1-- \breathe | % 12
  d'1--\< | % 13
  e'1-- \breathe | % 14
  d'1-- | % 15
  cis'1--\! \breathe | % 16
  \break
  \mark \default d'4-.\mp r4 fis'4-. r4 | % 17
  d'4-. r4 fis'4-. r4 | % 18
  d'4-. r4 fis'4-. r4 | % 19
  d'4-. r4 fis'4-. r4 | % 20
  g'4-.\< r4 d'4-. r4 | % 21
  g'4-. r4 d'4-. r4 | % 22
  e'4-. r4 b4-. r4 | % 23
  cis'4-.\! r4 e'4-. r4 | % 24
  \break
  \mark \default d'1--\p | % 25
  g'1-- \breathe | % 26
  e'1-- | % 27
  fis'1-- \breathe | % 28
  e'1--\> | % 29
  e'1-- \breathe | % 30
  cis'1--^\markup { \italic "rit." } | % 31
  d'1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 8" opus = "Open with a big, proud brass sound, answer softly in the woodwinds, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key c \major \tempo "Maestoso" 2 = 50 \mark \default c'4\f c'4 c'2 | % 1
  c'1 | % 2
  d'4 d'4 d'2 \breathe | % 3
  g'1 | % 4
  c'2 c'2 | % 5
  c'1 \breathe | % 6
  b4 b4 b2 | % 7
  c'1 | % 8
  \break
  \mark \default c'2--\mp \breathe g'2-- | % 9
  c'2-- g'2-- | % 10
  g'2-- d'2-- \breathe | % 11
  g'2-- d'2-- | % 12
  c'2--\< g'2-- | % 13
  f'2-- \breathe c'2-- | % 14
  d'2-- f'2-- | % 15
  g'2--\! d'2-- \breathe | % 16
  \break
  \mark \default c'4--\f e'4-- g'4-- d'4-- | % 17
  c'4-- g'4-- g'4-- d'4-- | % 18
  g'4-- b4-- d'4-- g'4-- \breathe | % 19
  c'4-- g'4-- g'4-- d'4-- | % 20
  c'4--\< c'4-- e'4-- d'4-- | % 21
  f'4-- c'4-- c'4-- g'4-- \breathe | % 22
  d'4-- f'4-- f'4-- e'4-- | % 23
  g'4--\! d'4-- d'4-- g'4-- | % 24
  \break
  \mark \default c'4-.\ff r4 g'4-. r4 | % 25
  c'4-. r4 g'4-. r4 | % 26
  f'4-. r4 f'4-. r4 | % 27
  f'4-. r4 c'4-. r4 | % 28
  f'4-.\> r4 c'4-. r4 | % 29
  d'4-. r4 f'4-. r4 | % 30
  b4-.^\markup { \italic "rit." } r4 d'4-. r4 | % 31
  c'4-.\!\mp r4 g'4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 9" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 9" opus = "This round moves fast, so keep your notes short and your count exact. Know which bar of the tune you are on, and do not rush your entrance." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key g \major \tempo "Allegro" 2 = 58 \mark \default g'1--\mf | % 1
  d'1-- | % 2
  e'1-- \breathe | % 3
  d'1-- | % 4
  g'1-- | % 5
  d'1-- \breathe | % 6
  c'1-- | % 7
  d'1-- | % 8
  \break
  \mark \default g'4-. r4 d'4-. r4 | % 9
  d'4-. r4 fis'4-. r4 | % 10
  e'4-. r4 g'4-. r4 | % 11
  d'4-. r4 fis'4-. r4 | % 12
  g'4-.\< r4 d'4-. r4 | % 13
  d'4-. r4 fis'4-. r4 | % 14
  c'4-. r4 g'4-. r4 | % 15
  d'4-.\! r4 fis'4-. r4 | % 16
  \break
  \mark \default g'4--\f b4-- d'4-- g'4-- | % 17
  d'4-- fis'4-- fis'4-- e'4-- | % 18
  e'4-- e'4-- g'4-- fis'4-- \breathe | % 19
  d'4-- fis'4-- fis'4-- e'4-- | % 20
  g'4--\< b4-- d'4-- g'4-- | % 21
  d'4-- fis'4-- fis'4-- e'4-- \breathe | % 22
  c'4-- e'4-- g'4-- d'4-- | % 23
  d'4--\! fis'4-- fis'4-- e'4-- | % 24
  \break
  \mark \default g'2--\ff d'2-- \breathe | % 25
  d'2-- fis'2-- | % 26
  e'2-- g'2-- | % 27
  d'2-- fis'2-- \breathe | % 28
  g'2--\> d'2-- | % 29
  c'2-- g'2-- | % 30
  d'2--^\markup { \italic "rit." } fis'2-- \breathe | % 31
  g'2--\!\mp d'2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 10" opus = "Build from a steady walking bass to the big ending: watch how the tune keeps coming back in a new setting and save your loudest playing for the last phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \major \tempo "Moderato" 4 = 92 \mark \default d'4--\mf fis'4-- fis'4-- e'4-- | % 1
  b4-- fis'4-- fis'4-- cis'4-- | % 2
  fis'4-- cis'4-- cis'4-- g'4-- \breathe | % 3
  cis'4-- e'4-- e'4-- d'4-- | % 4
  d'4-- fis'4-- fis'4-- e'4-- | % 5
  d'4-- fis'4-- fis'4-- e'4-- \breathe | % 6
  cis'4-- cis'4-- e'4-- d'4-- | % 7
  d'4-- fis'4-- fis'4-- e'4-- | % 8
  \break
  \mark \default g'2--\mp \breathe d'2-- | % 9
  g'2-- b2-- | % 10
  cis'2-- e'2-- \breathe | % 11
  d'2-- fis'2-- | % 12
  b2--\< d'2-- | % 13
  cis'2-- \breathe e'2-- | % 14
  d'2-- fis'2-- | % 15
  cis'2--\! e'2-- \breathe | % 16
  \break
  \mark \default d'4-.\f r4 fis'4-. r4 | % 17
  d'4-. r4 fis'4-. r4 | % 18
  b4-. r4 fis'4-. r4 | % 19
  fis'4-. r4 cis'4-. r4 | % 20
  g'4-.\< r4 d'4-. r4 | % 21
  g'4-. r4 d'4-. r4 | % 22
  e'4-. r4 b4-. r4 | % 23
  cis'4-.\! r4 e'4-. r4 | % 24
  \break
  \mark \default d'2\ff d'2 | % 25
  b1 | % 26
  fis'2 \breathe fis'2 | % 27
  fis'1 | % 28
  g'4\> g'4 g'2 \breathe | % 29
  e'4 e'4 e'2 | % 30
  cis'2^\markup { \italic "rit." } cis'2 | % 31
  d'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 11" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 11" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  This piece uses dotted half notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \minor \tempo "Moderato" 4 = 64 \mark \default c'1--\p | % 1
  e'1-- \breathe | % 2
  f'1-- | % 3
  f'1-- \breathe | % 4
  e'1-- | % 5
  e'1-- \breathe | % 6
  e'1-- | % 7
  c'1-- \breathe | % 8
  \break
  \mark \default c'4-.\mp r4 e'4-. r4 | % 9
  f'4-. r4 c'4-. r4 | % 10
  b4-. r4 d'4-. r4 | % 11
  g'4-. r4 d'4-. r4 | % 12
  c'4-.\< r4 g'4-. r4 | % 13
  f'4-. r4 c'4-. r4 | % 14
  d'4-. r4 f'4-. r4 | % 15
  e'4-.\! r4 b4-. r4 | % 16
  \break
  \mark \default e'4--\f b4-- b4-- f'4-- | % 17
  e'4-- b4-- b4-- f'4-- \breathe | % 18
  e'4-- b4-- b4-- f'4-- | % 19
  e'4-- b4-- b4-- f'4-- \breathe | % 20
  c'4--\< c'4-- e'4-- d'4-- | % 21
  f'4-- c'4-- c'4-- g'4-- \breathe | % 22
  d'4-- f'4-- f'4-- e'4-- | % 23
  e'4--\! b4-- b4-- f'4-- \breathe | % 24
  \break
  \mark \default c'1\mf | % 25
  c'2 c'2 \breathe | % 26
  d'1 | % 27
  d'2 d'2 \breathe | % 28
  f'2\> f'4 f'4 | % 29
  f'2 f'4 f'4 \breathe | % 30
  e'2.^\markup { \italic "rit." } e'4 | % 31
  c'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 12" opus = "Feel one big beat to the bar: a light first beat, then two soft ones." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key c \major \tempo "Waltz" 4 = 116 \mark \default c'4--\mp r2 | % 1
  f'4-- r2 | % 2
  f'4-- r2 | % 3
  g'4-- r2 | % 4
  c'4-- r2 | % 5
  f'4-- r2 | % 6
  b4-- r2 | % 7
  g'4-- r2 | % 8
  \break
  \mark \default c'4--\mf r2 | % 9
  f'4-- r2 | % 10
  g'4-- r2 | % 11
  g'4-- r2 | % 12
  c'4--\< r2 | % 13
  c'4-- r2 | % 14
  d'4-- r2 | % 15
  d'4--\! r2 | % 16
  \break
  \mark \default c'4--\f r2 | % 17
  d'4-- r2 | % 18
  e'4-- r2 | % 19
  c'4-- r2 | % 20
  e'4--\< r2 | % 21
  c'4-- r2 | % 22
  d'4-- r2 | % 23
  d'4--\! r2 | % 24
  \break
  \mark \default g'4\mf g'2 | % 25
  c'4 c'2 | % 26
  c'4 c'2 | % 27
  d'4 d'2 \breathe | % 28
  f'4\> f'2 | % 29
  d'4 d'2 | % 30
  g'2^\markup { \italic "rit." } g'4 | % 31
  e'2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 13" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 13" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses dotted half notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \minor \tempo "Andante" 4 = 74 \mark \default c'1--\p | % 1
  f'1-- \breathe | % 2
  f'1-- | % 3
  e'1-- \breathe | % 4
  c'1-- | % 5
  f'1-- \breathe | % 6
  f'1-- | % 7
  e'1-- \breathe | % 8
  \break
  \mark \default c'4-.\mp r4 e'4-. r4 | % 9
  f'4-. r4 c'4-. r4 | % 10
  f'4-. r4 f'4-. r4 | % 11
  e'4-. r4 b4-. r4 | % 12
  c'4-.\< r4 e'4-. r4 | % 13
  f'4-. r4 c'4-. r4 | % 14
  f'4-. r4 f'4-. r4 | % 15
  e'4-.\! r4 b4-. r4 | % 16
  \break
  \mark \default c'4--\mf c'4-- e'4-- d'4-- | % 17
  f'4-- c'4-- c'4-- g'4-- \breathe | % 18
  f'4-- f'4-- f'4-- g'4-- | % 19
  e'4-- b4-- b4-- f'4-- \breathe | % 20
  c'4--\< c'4-- e'4-- d'4-- | % 21
  f'4-- c'4-- c'4-- g'4-- \breathe | % 22
  f'4-- f'4-- f'4-- g'4-- | % 23
  e'4--\! b4-- b4-- f'4-- \breathe | % 24
  \break
  \mark \default c'2--\f e'2-- | % 25
  f'2-- c'2-- \breathe | % 26
  d'2-- f'2-- | % 27
  e'2-- b2-- \breathe | % 28
  c'2--\> e'2-- | % 29
  f'2-- c'2-- \breathe | % 30
  e'2--^\markup { \italic "rit." } b2-- | % 31
  c'2--\!\mp e'2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 14" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \major \tempo "Vivace" 4 = 108 \mark \default c'2--\mf g'2-- | % 1
  g'2-- d'2-- | % 2
  c'2-- g'2-- \breathe | % 3
  g'2-- d'2-- | % 4
  c'2-- g'2-- | % 5
  c'2-- g'2-- \breathe | % 6
  b2-- d'2-- | % 7
  c'2-- g'2-- | % 8
  \break
  \mark \default c'4-.\mp r4 g'4-. r4 | % 9
  c'4-. r4 e'4-. r4 | % 10
  f'4-. r4 f'4-. r4 | % 11
  g'4-. r4 d'4-. r4 | % 12
  c'4-.\< r4 g'4-. r4 | % 13
  d'4-. r4 f'4-. r4 | % 14
  d'4-. r4 f'4-. r4 | % 15
  g'4-.\! r4 d'4-. r4 | % 16
  \break
  \mark \default c'2--\mf g'2-- | % 17
  g'2-- d'2-- | % 18
  c'2-- g'2-- \breathe | % 19
  g'2-- b2-- | % 20
  f'2--\< c'2-- | % 21
  f'2-- c'2-- \breathe | % 22
  f'2-- f'2-- | % 23
  g'2--\! d'2-- | % 24
  \break
  \mark \default c'4--\f e'4-- g'4-- d'4-- \breathe | % 25
  c'4-- e'4-- e'4-- d'4-- | % 26
  f'4-- f'4-- f'4-- g'4-- | % 27
  g'4-- d'4-- d'4-- g'4-- \breathe | % 28
  c'4--\> c'4-- e'4-- d'4-- | % 29
  d'4-- f'4-- f'4-- e'4-- | % 30
  b4--^\markup { \italic "rit." } b4-- d'4-- c'4-- \breathe | % 31
  c'4--\!\mp g'4-- g'4-- d'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 15" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 15" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted half notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \minor \tempo "Moderato" 4 = 82 \mark \default c'1--\mp | % 1
  f'1-- | % 2
  d'1-- \breathe | % 3
  e'1-- | % 4
  c'1-- | % 5
  f'1-- \breathe | % 6
  f'1-- | % 7
  e'1-- | % 8
  \break
  \mark \default c'4-. r4 e'4-. r4 | % 9
  f'4-. r4 c'4-. r4 | % 10
  d'4-. r4 f'4-. r4 | % 11
  e'4-. r4 b4-. r4 | % 12
  c'4-.\< r4 e'4-. r4 | % 13
  f'4-. r4 c'4-. r4 | % 14
  f'4-. r4 f'4-. r4 | % 15
  e'4-.\! r4 b4-. r4 | % 16
  \break
  \mark \default c'4--\mf c'4-- e'4-- d'4-- | % 17
  f'4-- c'4-- c'4-- g'4-- | % 18
  d'4-- f'4-- f'4-- e'4-- \breathe | % 19
  e'4-- b4-- b4-- f'4-- | % 20
  c'4--\< c'4-- e'4-- d'4-- | % 21
  f'4-- c'4-- c'4-- g'4-- \breathe | % 22
  f'4-- f'4-- f'4-- g'4-- | % 23
  e'4--\! b4-- b4-- f'4-- | % 24
  \break
  \mark \default c'2--\f \breathe e'2-- | % 25
  f'2-- c'2-- | % 26
  d'2-- f'2-- \breathe | % 27
  e'2-- b2-- | % 28
  c'2--\> e'2-- | % 29
  f'2-- \breathe f'2-- | % 30
  e'2--^\markup { \italic "rit." } b2-- | % 31
  c'2--\!\mp e'2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 16" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \major \tempo "Andante" 4 = 92 \mark \default c'4-.\mf r4 g'4-. r4 | % 1
  f'4-. r4 c'4-. r4 | % 2
  d'4-. r4 f'4-. r4 | % 3
  g'4-. r4 d'4-. r4 | % 4
  c'4-. r4 g'4-. r4 | % 5
  f'4-. r4 c'4-. r4 | % 6
  g'4-. r4 d'4-. r4 | % 7
  e'4-. r4 g'4-. r4 | % 8
  \break
  \mark \default c'2--\mp g'2-- | % 9
  d'2-- f'2-- | % 10
  f'2-- \breathe c'2-- | % 11
  c'2-- g'2-- | % 12
  c'2--\< g'2-- \breathe | % 13
  f'2-- c'2-- | % 14
  c'2-- g'2-- | % 15
  g'2--\! \breathe d'2-- | % 16
  \break
  \mark \default c'4--\mf e'4-- g'4-- d'4-- | % 17
  f'4-- c'4-- c'4-- g'4-- \breathe | % 18
  g'4-- b4-- d'4-- g'4-- | % 19
  c'4-- g'4-- g'4-- d'4-- | % 20
  g'4--\< b4-- d'4-- g'4-- \breathe | % 21
  c'4-- g'4-- g'4-- d'4-- | % 22
  d'4-- f'4-- f'4-- e'4-- | % 23
  g'4--\! d'4-- d'4-- g'4-- \breathe | % 24
  \break
  \mark \default c'1--\f | % 25
  c'1-- | % 26
  f'1-- \breathe | % 27
  d'1-- | % 28
  f'1--\> | % 29
  d'1-- \breathe | % 30
  g'1--^\markup { \italic "rit." } | % 31
  e'1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 17" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 17" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  This piece uses dotted half notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \minor \tempo "Moderato" 4 = 66 \mark \default c'1--\p | % 1
  c'1-- \breathe | % 2
  d'1-- | % 3
  d'1-- \breathe | % 4
  c'1-- | % 5
  c'1-- \breathe | % 6
  e'1-- | % 7
  c'1-- \breathe | % 8
  \break
  \mark \default f'4-.\mp r4 c'4-. r4 | % 9
  f'4-. r4 f'4-. r4 | % 10
  e'4-. r4 b4-. r4 | % 11
  e'4-. r4 b4-. r4 | % 12
  c'4-.\< r4 e'4-. r4 | % 13
  f'4-. r4 f'4-. r4 | % 14
  d'4-. r4 f'4-. r4 | % 15
  e'4-.\! r4 b4-. r4 | % 16
  \break
  \mark \default c'4--\f c'4-- e'4-- d'4-- | % 17
  c'4-- e'4-- e'4-- d'4-- \breathe | % 18
  c'4-- e'4-- g'4-- d'4-- | % 19
  g'4-- d'4-- d'4-- g'4-- \breathe | % 20
  d'4--\< f'4-- f'4-- e'4-- | % 21
  c'4-- e'4-- e'4-- d'4-- \breathe | % 22
  d'4-- f'4-- f'4-- e'4-- | % 23
  e'4--\! b4-- b4-- f'4-- \breathe | % 24
  \break
  \mark \default c'1\mf | % 25
  c'1 \breathe | % 26
  g'1 | % 27
  f'1 \breathe | % 28
  f'2\> f'2 | % 29
  g'2 g'2 \breathe | % 30
  e'2.^\markup { \italic "rit." } e'4 | % 31
  c'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 18" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key c \major \tempo "Adagio" 4 = 64 \mark \default c'2.--\p | % 1
  c'2.-- | % 2
  f'2.-- \breathe | % 3
  g'2.-- | % 4
  c'2.-- | % 5
  c'2.-- \breathe | % 6
  f'2.-- | % 7
  g'2.-- | % 8
  \break
  \mark \default c'4--\mp e'4-- g'4-- \breathe | % 9
  c'4-- e'4-- e'4-- | % 10
  f'4-- c'4-- c'4-- | % 11
  g'4-- d'4-- d'4-- \breathe | % 12
  c'4--\< e'4-- g'4-- | % 13
  c'4-- e'4-- e'4-- | % 14
  f'4-- c'4-- c'4-- \breathe | % 15
  g'4--\! d'4-- d'4-- | % 16
  \break
  \mark \default c'4--\mf e'4-- g'4-- | % 17
  c'4-- e'4-- e'4-- \breathe | % 18
  f'4-- c'4-- c'4-- | % 19
  g'4-- d'4-- d'4-- | % 20
  c'4--\< e'4-- g'4-- \breathe | % 21
  c'4-- e'4-- e'4-- | % 22
  f'4-- c'4-- c'4-- | % 23
  g'4--\! d'4-- d'4-- \breathe | % 24
  \break
  \mark \default c'4--\f e'4-- g'4-- | % 25
  c'4-- e'4-- e'4-- | % 26
  f'4-- c'4-- c'4-- \breathe | % 27
  b4-- d'4-- d'4-- | % 28
  c'4--\> e'4-- g'4-- | % 29
  c'4-- e'4-- e'4-- \breathe | % 30
  g'4--^\markup { \italic "rit." } b4-- d'4-- | % 31
  c'4--\!\mp g'4-- g'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 19" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 19" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted half notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \minor \tempo "Allegro" 4 = 80 \mark \default c'1--\mp | % 1
  d'1-- \breathe | % 2
  g'1-- | % 3
  e'1-- \breathe | % 4
  c'1-- | % 5
  d'1-- \breathe | % 6
  g'1-- | % 7
  e'1-- \breathe | % 8
  \break
  \mark \default c'4-. r4 e'4-. r4 | % 9
  d'4-. r4 f'4-. r4 | % 10
  g'4-. r4 d'4-. r4 | % 11
  e'4-. r4 b4-. r4 | % 12
  c'4-.\< r4 e'4-. r4 | % 13
  d'4-. r4 f'4-. r4 | % 14
  g'4-. r4 d'4-. r4 | % 15
  e'4-.\! r4 b4-. r4 | % 16
  \break
  \mark \default c'4--\mf c'4-- e'4-- d'4-- | % 17
  d'4-- f'4-- f'4-- e'4-- \breathe | % 18
  g'4-- b4-- d'4-- g'4-- | % 19
  e'4-- b4-- b4-- f'4-- \breathe | % 20
  c'4--\< c'4-- e'4-- d'4-- | % 21
  d'4-- f'4-- f'4-- e'4-- \breathe | % 22
  g'4-- b4-- d'4-- g'4-- | % 23
  e'4--\! b4-- b4-- f'4-- \breathe | % 24
  \break
  \mark \default c'2--\f e'2-- | % 25
  d'2-- f'2-- \breathe | % 26
  g'2-- d'2-- | % 27
  e'2-- b2-- \breathe | % 28
  c'2--\> e'2-- | % 29
  d'2-- f'2-- \breathe | % 30
  e'2--^\markup { \italic "rit." } b2-- | % 31
  c'2--\!\mp e'2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 20" opus = "Short notes, bright sound: do not let the tempo drag." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \major \tempo "Vivace" 4 = 98 \mark \default c'2--\mf g'2-- | % 1
  f'2-- f'2-- | % 2
  f'2-- \breathe c'2-- | % 3
  c'2-- g'2-- | % 4
  c'2-- e'2-- \breathe | % 5
  d'2-- f'2-- | % 6
  b2-- d'2-- | % 7
  c'2-- \breathe g'2-- | % 8
  \break
  \mark \default c'4-.\mp r4 e'4-. r4 | % 9
  d'4-. r4 f'4-. r4 | % 10
  g'4-. r4 d'4-. r4 | % 11
  c'4-. r4 g'4-. r4 | % 12
  c'4-.\< r4 e'4-. r4 | % 13
  f'4-. r4 c'4-. r4 | % 14
  d'4-. r4 f'4-. r4 | % 15
  g'4-.\! r4 d'4-. r4 | % 16
  \break
  \mark \default c'2--\mf g'2-- | % 17
  g'2-- d'2-- | % 18
  e'2-- \breathe g'2-- | % 19
  f'2-- c'2-- | % 20
  e'2--\< b2-- \breathe | % 21
  f'2-- c'2-- | % 22
  d'2-- f'2-- | % 23
  g'2--\! \breathe d'2-- | % 24
  \break
  \mark \default c'4--\f e'4-- g'4-- d'4-- | % 25
  c'4-- e'4-- e'4-- d'4-- \breathe | % 26
  d'4-- f'4-- f'4-- e'4-- | % 27
  g'4-- d'4-- d'4-- g'4-- | % 28
  c'4--\> c'4-- e'4-- d'4-- \breathe | % 29
  d'4-- f'4-- f'4-- e'4-- | % 30
  b4--^\markup { \italic "rit." } b4-- d'4-- c'4-- | % 31
  c'4--\!\mp g'4-- g'4-- d'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 21" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 21" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  This piece uses eighth notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \minor \tempo "Allegretto" 4 = 108 \mark \default c'2--\mf e'2-- | % 1
  c'2-- g'2-- | % 2
  d'2-- f'2-- \breathe | % 3
  d'2-- f'2-- | % 4
  c'2-- e'2-- | % 5
  e'2-- b2-- \breathe | % 6
  e'2-- b2-- | % 7
  c'2-- e'2-- | % 8
  \break
  \mark \default e'4-.\mp r4 b4-. r4 | % 9
  c'4-. r4 e'4-. r4 | % 10
  f'4-. r4 f'4-. r4 | % 11
  g'4-. r4 d'4-. r4 | % 12
  c'4-.\< r4 g'4-. r4 | % 13
  d'4-. r4 f'4-. r4 | % 14
  c'4-. r4 e'4-. r4 | % 15
  e'4-.\! r4 b4-. r4 | % 16
  \break
  \mark \default c'2--\mf e'2-- | % 17
  c'2-- g'2-- | % 18
  g'2-- d'2-- \breathe | % 19
  e'2-- b2-- | % 20
  c'2--\< e'2-- | % 21
  f'2-- c'2-- \breathe | % 22
  d'2-- f'2-- | % 23
  e'2--\! b2-- | % 24
  \break
  \mark \default d'4--\f f'4-- f'4-- e'4-- \breathe | % 25
  d'4-- f'4-- f'4-- e'4-- | % 26
  c'4-- c'4-- e'4-- d'4-- | % 27
  e'4-- b4-- b4-- f'4-- \breathe | % 28
  f'4--\> c'4-- c'4-- g'4-- | % 29
  f'4-- f'4-- f'4-- g'4-- | % 30
  e'4--^\markup { \italic "rit." } b4-- b4-- f'4-- \breathe | % 31
  c'4--\!\mp e'4-- e'4-- d'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 22" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \minor \tempo "Adagio" 4 = 50 \mark \default d'1--\pp | % 1
  cis'1-- \breathe | % 2
  d'1-- | % 3
  c'1-- \breathe | % 4
  f'1-- | % 5
  e'1-- \breathe | % 6
  cis'1-- | % 7
  d'1-- \breathe | % 8
  \break
  \mark \default bes1--\p | % 9
  g'1-- \breathe | % 10
  cis'1-- | % 11
  d'1-- \breathe | % 12
  d'1--\< | % 13
  g'1-- \breathe | % 14
  d'1-- | % 15
  cis'1--\! \breathe | % 16
  \break
  \mark \default d'4-.\mp r4 f'4-. r4 | % 17
  cis'4-. r4 e'4-. r4 | % 18
  d'4-. r4 f'4-. r4 | % 19
  c'4-. r4 g'4-. r4 | % 20
  f'4-.\< r4 c'4-. r4 | % 21
  g'4-. r4 d'4-. r4 | % 22
  g'4-. r4 d'4-. r4 | % 23
  cis'4-.\! r4 e'4-. r4 | % 24
  \break
  \mark \default cis'1--\p | % 25
  bes1-- \breathe | % 26
  d'1-- | % 27
  cis'1-- \breathe | % 28
  d'1--\> | % 29
  g'1-- \breathe | % 30
  cis'1--^\markup { \italic "rit." } | % 31
  d'1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 23" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 23" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses eighth notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key d \major \tempo "Moderato" 4 = 66 \mark \default d'2.--\p | % 1
  b2.-- | % 2
  g'2.-- \breathe | % 3
  cis'2.-- | % 4
  d'2.-- | % 5
  b2.-- \breathe | % 6
  g'2.-- | % 7
  cis'2.-- | % 8
  \break
  \mark \default d'4--\mp fis'4-- fis'4-- \breathe | % 9
  b4-- fis'4-- fis'4-- | % 10
  g'4-- b4-- d'4-- | % 11
  cis'4-- e'4-- e'4-- \breathe | % 12
  d'4--\< fis'4-- fis'4-- | % 13
  d'4-- fis'4-- fis'4-- | % 14
  g'4-- b4-- d'4-- \breathe | % 15
  cis'4--\! e'4-- e'4-- | % 16
  \break
  \mark \default d'4--\mf fis'4-- fis'4-- | % 17
  b4-- fis'4-- fis'4-- \breathe | % 18
  g'4-- b4-- d'4-- | % 19
  cis'4-- e'4-- e'4-- | % 20
  d'4--\< fis'4-- fis'4-- \breathe | % 21
  d'4-- fis'4-- fis'4-- | % 22
  g'4-- b4-- d'4-- | % 23
  cis'4--\! e'4-- e'4-- \breathe | % 24
  \break
  \mark \default d'4--\f fis'4-- fis'4-- | % 25
  b4-- fis'4-- fis'4-- | % 26
  g'4-- b4-- d'4-- \breathe | % 27
  cis'4-- e'4-- e'4-- | % 28
  d'4--\> fis'4-- fis'4-- | % 29
  d'4-- fis'4-- fis'4-- \breathe | % 30
  cis'4--^\markup { \italic "rit." } cis'4-- e'4-- | % 31
  fis'4--\!\mp fis'4-- fis'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 24" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key e \minor \tempo "Andante" 4 = 72 \mark \default e'1--\p | % 1
  g'1-- \breathe | % 2
  g'1-- | % 3
  c'1-- \breathe | % 4
  c'1-- | % 5
  b1-- \breathe | % 6
  dis'1-- | % 7
  e'1-- \breathe | % 8
  \break
  \mark \default c'4-.\mp r4 g'4-. r4 | % 9
  d'4-. r4 fis'4-. r4 | % 10
  b4-. r4 fis'4-. r4 | % 11
  e'4-. r4 b4-. r4 | % 12
  c'4-.\< r4 e'4-. r4 | % 13
  b4-. r4 fis'4-. r4 | % 14
  e'4-. r4 b4-. r4 | % 15
  b4-.\! r4 fis'4-. r4 | % 16
  \break
  \mark \default c'4--\f e'4-- g'4-- d'4-- | % 17
  b4-- fis'4-- fis'4-- c'4-- \breathe | % 18
  e'4-- g'4-- b4-- fis'4-- | % 19
  b4-- fis'4-- fis'4-- c'4-- \breathe | % 20
  g'4--\< g'4-- b4-- g'4-- | % 21
  d'4-- fis'4-- fis'4-- e'4-- \breathe | % 22
  c'4-- c'4-- e'4-- d'4-- | % 23
  dis'4--\! fis'4-- fis'4-- e'4-- \breathe | % 24
  \break
  \mark \default g'1\mf | % 25
  c'1 \breathe | % 26
  b1 | % 27
  e'1 \breathe | % 28
  c'2\> c'2 | % 29
  d'2 d'2 \breathe | % 30
  dis'2.^\markup { \italic "rit." } dis'4 | % 31
  e'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 25" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 25" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses eighth notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key fis \minor \tempo "Allegro" 4 = 84 \mark \default fis'1--\mp | % 1
  fis'1-- | % 2
  d'1-- \breathe | % 3
  cis'1-- | % 4
  fis'1-- | % 5
  d'1-- \breathe | % 6
  b1-- | % 7
  eis'1-- | % 8
  \break
  \mark \default fis'4-. r4 cis'4-. r4 | % 9
  fis'4-. r4 fis'4-. r4 | % 10
  d'4-. r4 fis'4-. r4 | % 11
  cis'4-. r4 eis'4-. r4 | % 12
  fis'4-.\< r4 cis'4-. r4 | % 13
  d'4-. r4 fis'4-. r4 | % 14
  b4-. r4 fis'4-. r4 | % 15
  eis'4-.\! r4 eis'4-. r4 | % 16
  \break
  \mark \default fis'4--\mf cis'4-- cis'4-- fis'4-- | % 17
  fis'4-- fis'4-- fis'4-- fis'4-- | % 18
  d'4-- d'4-- fis'4-- e'4-- \breathe | % 19
  cis'4-- eis'4-- eis'4-- d'4-- | % 20
  fis'4--\< cis'4-- cis'4-- fis'4-- | % 21
  d'4-- fis'4-- fis'4-- e'4-- \breathe | % 22
  b4-- d'4-- fis'4-- cis'4-- | % 23
  eis'4--\! eis'4-- eis'4-- fis'4-- | % 24
  \break
  \mark \default fis'2--\f \breathe cis'2-- | % 25
  fis'2-- fis'2-- | % 26
  d'2-- fis'2-- \breathe | % 27
  cis'2-- eis'2-- | % 28
  fis'2--\> cis'2-- | % 29
  d'2-- \breathe fis'2-- | % 30
  cis'2--^\markup { \italic "rit." } eis'2-- | % 31
  fis'2--\!\mp cis'2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 26" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \major \tempo "Tempo di marcia" 4 = 100 \mark \default c'4-.\mf r4 g'4-. r4 | % 1
  d'4-. r4 f'4-. r4 | % 2
  g'4-. r4 d'4-. r4 | % 3
  c'4-. r4 g'4-. r4 | % 4
  c'4-. r4 e'4-. r4 | % 5
  d'4-. r4 f'4-. r4 | % 6
  b4-. r4 d'4-. r4 | % 7
  c'4-. r4 g'4-. r4 | % 8
  \break
  \mark \default c'4-.\f r4 e'4-. r4 | % 9
  d'4-. r4 f'4-. r4 | % 10
  g'4-. r4 d'4-. r4 | % 11
  c'4-. r4 g'4-. r4 | % 12
  c'4-.\< r4 g'4-. r4 | % 13
  f'4-. r4 c'4-. r4 | % 14
  d'4-. r4 f'4-. r4 | % 15
  g'4-.\! r4 d'4-. r4 | % 16
  \break
  \mark \default c'4-. r4 g'4-. r4 | % 17
  g'4-. r4 d'4-. r4 | % 18
  c'4-. r4 g'4-. r4 | % 19
  f'4-. r4 c'4-. r4 | % 20
  f'4-.\< r4 c'4-. r4 | % 21
  c'4-. r4 g'4-. r4 | % 22
  f'4-. r4 f'4-. r4 | % 23
  g'4-.\! r4 d'4-. r4 | % 24
  \break
  \mark \default c'4-.\ff r4 g'4-. r4 | % 25
  c'4-. r4 e'4-. r4 | % 26
  d'4-. r4 f'4-. r4 | % 27
  g'4-. r4 d'4-. r4 | % 28
  c'4-.\> r4 e'4-. r4 | % 29
  d'4-. r4 f'4-. r4 | % 30
  b4-.^\markup { \italic "rit." } r4 d'4-. r4 | % 31
  c'4-.\!\mp r4 g'4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 27" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 27" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  This piece uses eighth notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Allegretto" 4 = 96 \mark \default f'2--\mf c'2-- | % 1
  g'2-- d'2-- | % 2
  c'2-- \breathe g'2-- | % 3
  f'2-- c'2-- | % 4
  d'2-- f'2-- \breathe | % 5
  g'2-- d'2-- | % 6
  e'2-- g'2-- | % 7
  f'2-- \breathe c'2-- | % 8
  \break
  \mark \default d'4-.\mp r4 f'4-. r4 | % 9
  g'4-. r4 d'4-. r4 | % 10
  c'4-. r4 g'4-. r4 | % 11
  f'4-. r4 c'4-. r4 | % 12
  f'4-.\< r4 c'4-. r4 | % 13
  d'4-. r4 f'4-. r4 | % 14
  g'4-. r4 d'4-. r4 | % 15
  c'4-.\! r4 g'4-. r4 | % 16
  \break
  \mark \default f'2--\mf c'2-- | % 17
  c'2-- g'2-- | % 18
  f'2-- \breathe c'2-- | % 19
  bes2-- f'2-- | % 20
  bes2--\< f'2-- \breathe | % 21
  f'2-- c'2-- | % 22
  bes2-- d'2-- | % 23
  c'2--\! \breathe g'2-- | % 24
  \break
  \mark \default f'4--\f c'4-- c'4-- g'4-- | % 25
  d'4-- f'4-- f'4-- e'4-- \breathe | % 26
  g'4-- bes4-- d'4-- g'4-- | % 27
  c'4-- g'4-- g'4-- d'4-- | % 28
  d'4--\> f'4-- f'4-- e'4-- \breathe | % 29
  g'4-- d'4-- d'4-- g'4-- | % 30
  e'4--^\markup { \italic "rit." } e'4-- g'4-- f'4-- | % 31
  f'4--\!\mp c'4-- c'4-- g'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 28" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key b \minor \tempo "Andante" 4 = 66 \mark \default b1--\p | % 1
  cis'1-- \breathe | % 2
  g'1-- | % 3
  fis'1-- \breathe | % 4
  d'1-- | % 5
  e'1-- \breathe | % 6
  g'1-- | % 7
  fis'1-- \breathe | % 8
  \break
  \mark \default b4-.\mp r4 fis'4-. r4 | % 9
  cis'4-. r4 e'4-. r4 | % 10
  g'4-. r4 d'4-. r4 | % 11
  ais4-. r4 cis'4-. r4 | % 12
  b4-.\< r4 fis'4-. r4 | % 13
  e'4-. r4 b4-. r4 | % 14
  g'4-. r4 d'4-. r4 | % 15
  ais4-.\! r4 cis'4-. r4 | % 16
  \break
  \mark \default b4--\mf d'4-- fis'4-- cis'4-- | % 17
  cis'4-- e'4-- e'4-- d'4-- \breathe | % 18
  g'4-- b4-- d'4-- g'4-- | % 19
  ais4-- cis'4-- cis'4-- b4-- \breathe | % 20
  b4--\< d'4-- fis'4-- cis'4-- | % 21
  e'4-- b4-- b4-- fis'4-- \breathe | % 22
  g'4-- b4-- d'4-- g'4-- | % 23
  ais4--\! cis'4-- cis'4-- b4-- \breathe | % 24
  \break
  \mark \default d'2--\f fis'2-- | % 25
  cis'2-- e'2-- \breathe | % 26
  g'2-- d'2-- | % 27
  fis'2-- cis'2-- \breathe | % 28
  b2--\> fis'2-- | % 29
  e'2-- b2-- \breathe | % 30
  fis'2--^\markup { \italic "rit." } cis'2-- | % 31
  b2--\!\mp fis'2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 29" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 29" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses eighth notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key g \major \tempo "Allegretto" 4 = 92 \mark \default g'1--\mp | % 1
  d'1-- | % 2
  e'1-- \breathe | % 3
  e'1-- | % 4
  g'1-- | % 5
  d'1-- \breathe | % 6
  e'1-- | % 7
  c'1-- | % 8
  \break
  \mark \default g'4-. r4 d'4-. r4 | % 9
  d'4-. r4 fis'4-. r4 | % 10
  e'4-. r4 b4-. r4 | % 11
  e'4-. r4 g'4-. r4 | % 12
  g'4-.\< r4 d'4-. r4 | % 13
  d'4-. r4 fis'4-. r4 | % 14
  e'4-. r4 b4-. r4 | % 15
  c'4-.\! r4 g'4-. r4 | % 16
  \break
  \mark \default g'4--\mf b4-- d'4-- g'4-- | % 17
  d'4-- fis'4-- fis'4-- e'4-- | % 18
  e'4-- g'4-- b4-- fis'4-- \breathe | % 19
  e'4-- g'4-- g'4-- fis'4-- | % 20
  g'4--\< b4-- d'4-- g'4-- | % 21
  d'4-- fis'4-- fis'4-- e'4-- \breathe | % 22
  e'4-- g'4-- b4-- fis'4-- | % 23
  c'4--\! g'4-- g'4-- d'4-- | % 24
  \break
  \mark \default g'2--\f \breathe d'2-- | % 25
  d'2-- fis'2-- | % 26
  e'2-- b2-- \breathe | % 27
  e'2-- g'2-- | % 28
  g'2--\> d'2-- | % 29
  c'2-- \breathe g'2-- | % 30
  d'2--^\markup { \italic "rit." } fis'2-- | % 31
  g'2--\!\mp d'2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 30" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \major \tempo "Andante" 4 = 76 \mark \default cis'1--\p | % 1
  e'1-- \breathe | % 2
  e'1-- | % 3
  e'1-- \breathe | % 4
  cis'1-- | % 5
  e'1-- \breathe | % 6
  e'1-- | % 7
  cis'1-- \breathe | % 8
  \break
  \mark \default e'4-.\mp r4 b4-. r4 | % 9
  cis'4-. r4 e'4-. r4 | % 10
  fis'4-. r4 fis'4-. r4 | % 11
  b4-. r4 fis'4-. r4 | % 12
  cis'4-.\< r4 e'4-. r4 | % 13
  d'4-. r4 fis'4-. r4 | % 14
  cis'4-. r4 e'4-. r4 | % 15
  e'4-.\! r4 b4-. r4 | % 16
  \break
  \mark \default cis'4--\f cis'4-- e'4-- d'4-- | % 17
  e'4-- b4-- b4-- fis'4-- \breathe | % 18
  e'4-- b4-- b4-- fis'4-- | % 19
  e'4-- b4-- b4-- fis'4-- \breathe | % 20
  cis'4--\< cis'4-- e'4-- d'4-- | % 21
  fis'4-- cis'4-- cis'4-- fis'4-- \breathe | % 22
  d'4-- d'4-- fis'4-- e'4-- | % 23
  e'4--\! b4-- b4-- fis'4-- \breathe | % 24
  \break
  \mark \default cis'1\mf | % 25
  cis'2 cis'2 \breathe | % 26
  d'1 | % 27
  b2 b2 \breathe | % 28
  d'2\> d'4 d'4 | % 29
  b2 b4 b4 \breathe | % 30
  e'2.^\markup { \italic "rit." } e'4 | % 31
  cis'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 31" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 31" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  This piece uses dotted quarters: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key fis \minor \tempo "Andante" 4 = 98 \mark \default fis'4-.\mf r4 cis'4-. r4 | % 1
  fis'4-. r4 cis'4-. r4 | % 2
  b4-. r4 fis'4-. r4 | % 3
  b4-. r4 fis'4-. r4 | % 4
  eis'4-. r4 eis'4-. r4 | % 5
  fis'4-. r4 cis'4-. r4 | % 6
  eis'4-. r4 eis'4-. r4 | % 7
  fis'4-. r4 cis'4-. r4 | % 8
  \break
  \mark \default cis'2--\mp eis'2-- | % 9
  fis'2-- cis'2-- | % 10
  b2-- \breathe fis'2-- | % 11
  e'2-- b2-- | % 12
  cis'2--\< e'2-- \breathe | % 13
  b2-- fis'2-- | % 14
  fis'2-- cis'2-- | % 15
  cis'2--\! \breathe eis'2-- | % 16
  \break
  \mark \default fis'4--\mf cis'4-- cis'4-- fis'4-- | % 17
  cis'4-- e'4-- e'4-- d'4-- \breathe | % 18
  e'4-- b4-- b4-- fis'4-- | % 19
  cis'4-- e'4-- e'4-- d'4-- | % 20
  b4--\< d'4-- fis'4-- cis'4-- \breathe | % 21
  fis'4-- cis'4-- cis'4-- fis'4-- | % 22
  b4-- d'4-- fis'4-- cis'4-- | % 23
  eis'4--\! eis'4-- eis'4-- fis'4-- \breathe | % 24
  \break
  \mark \default fis'1--\f | % 25
  fis'1-- | % 26
  b1-- \breathe | % 27
  b1-- | % 28
  fis'1--\> | % 29
  e'1-- \breathe | % 30
  eis'1--^\markup { \italic "rit." } | % 31
  fis'1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 32" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \major \tempo "Moderato" 2 = 50 \mark \default c'4\f c'4 c'2 | % 1
  b2 b2 | % 2
  f'4 f'4 f'2 \breathe | % 3
  c'2 c'2 | % 4
  c'2 c'2 | % 5
  g'2 \breathe g'2 | % 6
  g'4 g'4 g'2 | % 7
  e'1 \breathe | % 8
  \break
  \mark \default c'2--\mp e'2-- | % 9
  f'2-- c'2-- | % 10
  d'2-- \breathe f'2-- | % 11
  e'2-- b2-- | % 12
  c'2--\< e'2-- \breathe | % 13
  f'2-- c'2-- | % 14
  c'2-- g'2-- | % 15
  g'2--\! \breathe d'2-- | % 16
  \break
  \mark \default c'4--\f e'4-- g'4-- d'4-- | % 17
  g'4-- d'4-- d'4-- g'4-- | % 18
  c'4-- e'4-- g'4-- d'4-- \breathe | % 19
  g'4-- b4-- b4-- g'4-- | % 20
  f'4--\< c'4-- c'4-- g'4-- | % 21
  c'4-- g'4-- g'4-- d'4-- \breathe | % 22
  d'4-- f'4-- f'4-- e'4-- | % 23
  g'4--\! d'4-- d'4-- g'4-- | % 24
  \break
  \mark \default c'4-.\ff r4 g'4-. r4 | % 25
  c'4-. r4 e'4-. r4 | % 26
  d'4-. r4 f'4-. r4 | % 27
  g'4-. r4 d'4-. r4 | % 28
  c'4-.\> r4 e'4-. r4 | % 29
  d'4-. r4 f'4-. r4 | % 30
  b4-.^\markup { \italic "rit." } r4 d'4-. r4 | % 31
  c'4-.\!\mp r4 g'4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 33" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 33" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses dotted quarters: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Adagio" 4 = 76 \mark \default f'1--\p | % 1
  c'1-- \breathe | % 2
  d'1-- | % 3
  c'1-- \breathe | % 4
  bes1-- | % 5
  f'1-- \breathe | % 6
  bes1-- | % 7
  c'1-- \breathe | % 8
  \break
  \mark \default f'4-.\mp r4 c'4-. r4 | % 9
  c'4-. r4 g'4-. r4 | % 10
  f'4-. r4 f'4-. r4 | % 11
  c'4-. r4 e'4-. r4 | % 12
  d'4-.\< r4 f'4-. r4 | % 13
  f'4-. r4 c'4-. r4 | % 14
  bes4-. r4 f'4-. r4 | % 15
  e'4-.\! r4 g'4-. r4 | % 16
  \break
  \mark \default f'4--\mf c'4-- c'4-- g'4-- | % 17
  c'4-- g'4-- g'4-- d'4-- \breathe | % 18
  f'4-- f'4-- f'4-- g'4-- | % 19
  c'4-- e'4-- e'4-- d'4-- \breathe | % 20
  d'4--\< d'4-- f'4-- e'4-- | % 21
  f'4-- c'4-- c'4-- g'4-- \breathe | % 22
  bes4-- d'4-- f'4-- c'4-- | % 23
  e'4--\! g'4-- g'4-- f'4-- \breathe | % 24
  \break
  \mark \default f'2--\f c'2-- | % 25
  e'2-- g'2-- \breathe | % 26
  d'2-- f'2-- | % 27
  c'2-- e'2-- \breathe | % 28
  bes2--\> f'2-- | % 29
  f'2-- c'2-- \breathe | % 30
  c'2--^\markup { \italic "rit." } g'2-- | % 31
  f'2--\!\mp c'2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 34" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key b \minor \tempo "Moderato waltz" 4 = 132 \mark \default b4--\mp r2 | % 1
  cis'4-- r2 | % 2
  d'4-- r2 | % 3
  b4-- r2 | % 4
  b4-- r2 | % 5
  cis'4-- r2 | % 6
  fis'4-- r2 | % 7
  fis'4-- r2 | % 8
  \break
  \mark \default g'4--\mf r2 | % 9
  b4-- r2 | % 10
  fis'4-- r2 | % 11
  fis'4-- r2 | % 12
  g'4--\< r2 | % 13
  b4-- r2 | % 14
  b4-- r2 | % 15
  cis'4--\! r2 | % 16
  \break
  \mark \default b4--\f r2 | % 17
  cis'4-- r2 | % 18
  b4-- r2 | % 19
  e'4-- r2 | % 20
  d'4--\< r2 | % 21
  d'4-- r2 | % 22
  e'4-- r2 | % 23
  cis'4--\! r2 | % 24
  \break
  \mark \default fis'2.\mf | % 25
  b4 b2 | % 26
  g'2. | % 27
  ais4 ais2 | % 28
  b2.\> \breathe | % 29
  e'2. | % 30
  ais2^\markup { \italic "rit." } ais4 | % 31
  b2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 35" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 35" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted quarters: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \major \tempo "Allegretto" 4 = 96 \mark \default g'1--\mp | % 1
  d'1-- | % 2
  g'1-- \breathe | % 3
  c'1-- | % 4
  b1-- | % 5
  d'1-- \breathe | % 6
  e'1-- | % 7
  c'1-- | % 8
  \break
  \mark \default g'4-. r4 d'4-. r4 | % 9
  d'4-. r4 fis'4-. r4 | % 10
  g'4-. r4 b4-. r4 | % 11
  c'4-. r4 g'4-. r4 | % 12
  b4-.\< r4 d'4-. r4 | % 13
  d'4-. r4 fis'4-. r4 | % 14
  e'4-. r4 b4-. r4 | % 15
  c'4-.\! r4 g'4-. r4 | % 16
  \break
  \mark \default g'4--\mf b4-- d'4-- g'4-- | % 17
  d'4-- fis'4-- fis'4-- e'4-- | % 18
  g'4-- g'4-- b4-- g'4-- \breathe | % 19
  c'4-- g'4-- g'4-- d'4-- | % 20
  b4--\< b4-- d'4-- c'4-- | % 21
  d'4-- fis'4-- fis'4-- e'4-- \breathe | % 22
  e'4-- g'4-- b4-- fis'4-- | % 23
  c'4--\! g'4-- g'4-- d'4-- | % 24
  \break
  \mark \default g'2--\f \breathe d'2-- | % 25
  d'2-- fis'2-- | % 26
  g'2-- b2-- \breathe | % 27
  c'2-- g'2-- | % 28
  g'2--\> d'2-- | % 29
  e'2-- \breathe g'2-- | % 30
  d'2--^\markup { \italic "rit." } fis'2-- | % 31
  g'2--\!\mp d'2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 36" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \major \tempo "Allegretto" 4 = 106 \mark \default cis'2--\mf e'2-- | % 1
  d'2-- fis'2-- | % 2
  b2-- fis'2-- \breathe | % 3
  e'2-- b2-- | % 4
  cis'2-- e'2-- | % 5
  b2-- fis'2-- \breathe | % 6
  e'2-- b2-- | % 7
  cis'2-- e'2-- | % 8
  \break
  \mark \default cis'4-.\mp r4 e'4-. r4 | % 9
  d'4-. r4 fis'4-. r4 | % 10
  fis'4-. r4 fis'4-. r4 | % 11
  cis'4-. r4 e'4-. r4 | % 12
  cis'4-.\< r4 e'4-. r4 | % 13
  d'4-. r4 fis'4-. r4 | % 14
  b4-. r4 fis'4-. r4 | % 15
  e'4-.\! r4 b4-. r4 | % 16
  \break
  \mark \default cis'2--\mf e'2-- | % 17
  b2-- fis'2-- | % 18
  e'2-- b2-- \breathe | % 19
  cis'2-- e'2-- | % 20
  e'2--\< b2-- | % 21
  cis'2-- e'2-- \breathe | % 22
  b2-- fis'2-- | % 23
  e'2--\! b2-- | % 24
  \break
  \mark \default b4--\f d'4-- fis'4-- cis'4-- \breathe | % 25
  e'4-- b4-- b4-- fis'4-- | % 26
  cis'4-- cis'4-- e'4-- d'4-- | % 27
  fis'4-- cis'4-- cis'4-- fis'4-- \breathe | % 28
  d'4--\> fis'4-- fis'4-- e'4-- | % 29
  b4-- fis'4-- fis'4-- cis'4-- | % 30
  e'4--^\markup { \italic "rit." } b4-- b4-- fis'4-- \breathe | % 31
  cis'4--\!\mp e'4-- e'4-- d'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 37" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 37" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  This piece uses dotted quarters: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \minor \tempo "Adagio" 4 = 50 \mark \default c'1--\pp | % 1
  f'1-- \breathe | % 2
  b1-- | % 3
  e'1-- \breathe | % 4
  c'1-- | % 5
  f'1-- \breathe | % 6
  e'1-- | % 7
  c'1-- \breathe | % 8
  \break
  \mark \default c'1--\p | % 9
  c'1-- \breathe | % 10
  d'1-- | % 11
  d'1-- \breathe | % 12
  c'1--\< | % 13
  d'1-- \breathe | % 14
  d'1-- | % 15
  e'1--\! \breathe | % 16
  \break
  \mark \default c'4-.\mp r4 e'4-. r4 | % 17
  f'4-. r4 c'4-. r4 | % 18
  e'4-. r4 b4-. r4 | % 19
  c'4-. r4 e'4-. r4 | % 20
  f'4-.\< r4 c'4-. r4 | % 21
  d'4-. r4 f'4-. r4 | % 22
  d'4-. r4 f'4-. r4 | % 23
  e'4-.\! r4 b4-. r4 | % 24
  \break
  \mark \default c'1--\p | % 25
  f'1-- \breathe | % 26
  d'1-- | % 27
  e'1-- \breathe | % 28
  f'1--\> | % 29
  g'1-- \breathe | % 30
  e'1--^\markup { \italic "rit." } | % 31
  c'1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 38" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key d \minor \tempo "Moderato" 4 = 58 \mark \default d'2.--\p | % 1
  g'2.-- \breathe | % 2
  c'2.-- | % 3
  f'2.-- \breathe | % 4
  bes2.-- | % 5
  g'2.-- \breathe | % 6
  cis'2.-- | % 7
  cis'2.-- \breathe | % 8
  \break
  \mark \default d'4--\mp f'4-- f'4-- | % 9
  g'4-- d'4-- d'4-- \breathe | % 10
  c'4-- e'4-- g'4-- | % 11
  f'4-- c'4-- c'4-- \breathe | % 12
  bes4--\< d'4-- f'4-- | % 13
  g'4-- d'4-- d'4-- \breathe | % 14
  cis'4-- cis'4-- e'4-- | % 15
  cis'4--\! e'4-- e'4-- \breathe | % 16
  \break
  \mark \default d'4--\mf f'4-- f'4-- | % 17
  g'4-- d'4-- d'4-- \breathe | % 18
  c'4-- e'4-- g'4-- | % 19
  f'4-- c'4-- c'4-- \breathe | % 20
  bes4--\< d'4-- f'4-- | % 21
  g'4-- d'4-- d'4-- \breathe | % 22
  cis'4-- cis'4-- e'4-- | % 23
  cis'4--\! e'4-- e'4-- \breathe | % 24
  \break
  \mark \default d'4--\f f'4-- f'4-- | % 25
  g'4-- d'4-- d'4-- \breathe | % 26
  c'4-- e'4-- g'4-- | % 27
  f'4-- c'4-- c'4-- \breathe | % 28
  bes4--\> d'4-- f'4-- | % 29
  g'4-- d'4-- d'4-- \breathe | % 30
  cis'4--^\markup { \italic "rit." } cis'4-- e'4-- | % 31
  f'4--\!\mp f'4-- f'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 39" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 39" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted quarters: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \major \tempo "Moderato" 4 = 94 \mark \default d'1--\mp | % 1
  cis'1-- | % 2
  g'1-- \breathe | % 3
  cis'1-- | % 4
  d'1-- | % 5
  cis'1-- \breathe | % 6
  g'1-- | % 7
  cis'1-- | % 8
  \break
  \mark \default d'4-. r4 fis'4-. r4 | % 9
  cis'4-. r4 e'4-. r4 | % 10
  g'4-. r4 d'4-. r4 | % 11
  cis'4-. r4 e'4-. r4 | % 12
  d'4-.\< r4 fis'4-. r4 | % 13
  cis'4-. r4 e'4-. r4 | % 14
  g'4-. r4 d'4-. r4 | % 15
  cis'4-.\! r4 e'4-. r4 | % 16
  \break
  \mark \default d'4--\mf fis'4-- fis'4-- e'4-- | % 17
  cis'4-- e'4-- e'4-- d'4-- | % 18
  g'4-- b4-- d'4-- g'4-- \breathe | % 19
  cis'4-- e'4-- e'4-- d'4-- | % 20
  d'4--\< fis'4-- fis'4-- e'4-- | % 21
  cis'4-- e'4-- e'4-- d'4-- \breathe | % 22
  g'4-- b4-- d'4-- g'4-- | % 23
  cis'4--\! e'4-- e'4-- d'4-- | % 24
  \break
  \mark \default d'2--\f \breathe fis'2-- | % 25
  cis'2-- e'2-- | % 26
  g'2-- d'2-- \breathe | % 27
  cis'2-- e'2-- | % 28
  d'2--\> fis'2-- | % 29
  g'2-- \breathe d'2-- | % 30
  cis'2--^\markup { \italic "rit." } e'2-- | % 31
  fis'2--\!\mp fis'2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 40" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key e \minor \tempo "Adagio" 4 = 64 \mark \default e'1--\p | % 1
  dis'1-- \breathe | % 2
  e'1-- | % 3
  c'1-- \breathe | % 4
  e'1-- | % 5
  b1-- \breathe | % 6
  b1-- | % 7
  e'1-- \breathe | % 8
  \break
  \mark \default c'4-.\mp r4 g'4-. r4 | % 9
  c'4-. r4 e'4-. r4 | % 10
  b4-. r4 fis'4-. r4 | % 11
  e'4-. r4 b4-. r4 | % 12
  c'4-.\< r4 g'4-. r4 | % 13
  c'4-. r4 e'4-. r4 | % 14
  e'4-. r4 b4-. r4 | % 15
  b4-.\! r4 fis'4-. r4 | % 16
  \break
  \mark \default e'4--\f g'4-- b4-- fis'4-- | % 17
  b4-- fis'4-- fis'4-- c'4-- \breathe | % 18
  g'4-- g'4-- b4-- g'4-- | % 19
  d'4-- fis'4-- fis'4-- e'4-- \breathe | % 20
  b4--\< b4-- d'4-- c'4-- | % 21
  c'4-- g'4-- g'4-- d'4-- \breathe | % 22
  c'4-- c'4-- e'4-- d'4-- | % 23
  b4--\! fis'4-- fis'4-- c'4-- \breathe | % 24
  \break
  \mark \default e'2\mf e'2 | % 25
  e'2 e'2 \breathe | % 26
  b2 b2 | % 27
  b2 b2 \breathe | % 28
  c'4\> c'4 c'4 c'4 | % 29
  c'4 c'4 c'4 c'4 \breathe | % 30
  b2.^\markup { \italic "rit." } b4 | % 31
  e'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 41" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 41" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar.  This piece uses syncopation: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \major \tempo "Moderato" 2 = 50 \mark \default g'2\f g'4 g'4 | % 1
  g'2 g'2 | % 2
  d'2 \breathe d'4 d'4 | % 3
  d'2 d'2 | % 4
  g'4 g'4 g'4 g'4 | % 5
  g'2 \breathe g'2 | % 6
  fis'2 fis'4 fis'4 | % 7
  g'1 \breathe | % 8
  \break
  \key d \major \mark \default cis'2--\mp e'2-- | % 9
  d'2-- fis'2-- | % 10
  g'2-- \breathe d'2-- | % 11
  g'2-- d'2-- | % 12
  d'2--\< fis'2-- \breathe | % 13
  g'2-- d'2-- | % 14
  g'2-- d'2-- | % 15
  d'2--\! \breathe fis'2-- | % 16
  \break
  \key g \major \mark \default g'4--\f b4-- d'4-- g'4-- | % 17
  g'4-- d'4-- d'4-- g'4-- | % 18
  d'4-- fis'4-- fis'4-- e'4-- \breathe | % 19
  d'4-- fis'4-- fis'4-- e'4-- | % 20
  d'4--\< fis'4-- fis'4-- e'4-- | % 21
  d'4-- fis'4-- fis'4-- e'4-- \breathe | % 22
  g'4-- g'4-- b4-- g'4-- | % 23
  d'4--\! fis'4-- fis'4-- e'4-- | % 24
  \break
  \mark \default g'4-.\ff r4 d'4-. r4 | % 25
  g'4-. r4 b4-. r4 | % 26
  c'4-. r4 e'4-. r4 | % 27
  d'4-. r4 fis'4-. r4 | % 28
  g'4-.\> r4 b4-. r4 | % 29
  c'4-. r4 e'4-. r4 | % 30
  fis'4-.^\markup { \italic "rit." } r4 fis'4-. r4 | % 31
  g'4-.\!\mp r4 d'4-. r4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 42" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \major \tempo "Andante" 4 = 62 \mark \default cis'1--\p | % 1
  b1-- \breathe | % 2
  e'1-- | % 3
  cis'1-- \breathe | % 4
  fis'1-- | % 5
  b1-- \breathe | % 6
  e'1-- | % 7
  cis'1-- \breathe | % 8
  \break
  \mark \default fis'4-.\mp r4 cis'4-. r4 | % 9
  cis'4-. r4 e'4-. r4 | % 10
  cis'4-. r4 e'4-. r4 | % 11
  d'4-. r4 fis'4-. r4 | % 12
  cis'4-.\< r4 e'4-. r4 | % 13
  b4-. r4 fis'4-. r4 | % 14
  fis'4-. r4 cis'4-. r4 | % 15
  e'4-.\! r4 b4-. r4 | % 16
  \break
  \mark \default cis'4--\f cis'4-- e'4-- d'4-- | % 17
  b4-- fis'4-- fis'4-- cis'4-- \breathe | % 18
  cis'4-- e'4-- e'4-- d'4-- | % 19
  d'4-- fis'4-- fis'4-- e'4-- \breathe | % 20
  cis'4--\< e'4-- e'4-- d'4-- | % 21
  fis'4-- fis'4-- fis'4-- fis'4-- \breathe | % 22
  b4-- d'4-- fis'4-- cis'4-- | % 23
  e'4--\! b4-- b4-- fis'4-- \breathe | % 24
  \break
  \mark \default cis'1\mf | % 25
  fis'2 fis'2 \breathe | % 26
  e'1 | % 27
  b2 b2 \breathe | % 28
  d'2\> d'4 d'4 | % 29
  b2 b4 b4 \breathe | % 30
  e'2.^\markup { \italic "rit." } e'4 | % 31
  cis'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 43" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 43" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses syncopation: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key a \minor \tempo "Andante" 4 = 76 \mark \default c'2.--\p | % 1
  g'2.-- | % 2
  f'2.-- \breathe | % 3
  e'2.-- | % 4
  c'2.-- | % 5
  d'2.-- \breathe | % 6
  f'2.-- | % 7
  e'2.-- | % 8
  \break
  \mark \default c'4--\mp c'4-- e'4-- \breathe | % 9
  g'4-- d'4-- d'4-- | % 10
  f'4-- c'4-- c'4-- | % 11
  e'4-- b4-- b4-- \breathe | % 12
  c'4--\< c'4-- e'4-- | % 13
  f'4-- f'4-- f'4-- | % 14
  f'4-- c'4-- c'4-- \breathe | % 15
  e'4--\! b4-- b4-- | % 16
  \break
  \mark \default c'4--\mf c'4-- e'4-- | % 17
  g'4-- d'4-- d'4-- \breathe | % 18
  f'4-- c'4-- c'4-- | % 19
  e'4-- b4-- b4-- | % 20
  c'4--\< c'4-- e'4-- \breathe | % 21
  f'4-- f'4-- f'4-- | % 22
  f'4-- c'4-- c'4-- | % 23
  e'4--\! b4-- b4-- \breathe | % 24
  \break
  \mark \default c'4--\f c'4-- e'4-- | % 25
  b4-- d'4-- d'4-- | % 26
  f'4-- c'4-- c'4-- \breathe | % 27
  e'4-- b4-- b4-- | % 28
  c'4--\> c'4-- e'4-- | % 29
  d'4-- f'4-- f'4-- \breathe | % 30
  e'4--^\markup { \italic "rit." } b4-- b4-- | % 31
  c'4--\!\mp e'4-- e'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 44" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \minor \tempo "Tempo di marcia" 4 = 112 \mark \default d'4-.\mf r4 f'4-. r4 | % 1
  c'4-. r4 g'4-. r4 | % 2
  cis'4-. r4 e'4-. r4 | % 3
  d'4-. r4 f'4-. r4 | % 4
  d'4-. r4 f'4-. r4 | % 5
  c'4-. r4 g'4-. r4 | % 6
  cis'4-. r4 e'4-. r4 | % 7
  d'4-. r4 f'4-. r4 | % 8
  \break
  \key f \major \mark \default f'4-.\f r4 c'4-. r4 | % 9
  g'4-. r4 d'4-. r4 | % 10
  c'4-. r4 g'4-. r4 | % 11
  f'4-. r4 c'4-. r4 | % 12
  d'4-.\< r4 f'4-. r4 | % 13
  bes4-. r4 f'4-. r4 | % 14
  f'4-. r4 c'4-. r4 | % 15
  f'4-.\! r4 c'4-. r4 | % 16
  \break
  \key d \minor \mark \default d'4-. r4 f'4-. r4 | % 17
  c'4-. r4 g'4-. r4 | % 18
  f'4-. r4 c'4-. r4 | % 19
  g'4-. r4 d'4-. r4 | % 20
  bes4-.\< r4 f'4-. r4 | % 21
  f'4-. r4 c'4-. r4 | % 22
  g'4-. r4 d'4-. r4 | % 23
  cis'4-.\! r4 e'4-. r4 | % 24
  \break
  \mark \default cis'4-.\ff r4 e'4-. r4 | % 25
  d'4-. r4 f'4-. r4 | % 26
  bes4-. r4 f'4-. r4 | % 27
  e'4-. r4 g'4-. r4 | % 28
  bes4-.\> r4 f'4-. r4 | % 29
  g'4-. r4 d'4-. r4 | % 30
  cis'4-.^\markup { \italic "rit." } r4 e'4-. r4 | % 31
  d'4-.\!\mp r4 f'4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 45" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 45" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses syncopation: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key d \major \tempo "Moderato" 4 = 98 \mark \default d'1--\mp | % 1
  cis'1-- | % 2
  b1-- \breathe | % 3
  g'1-- | % 4
  d'1-- | % 5
  cis'1-- \breathe | % 6
  b1-- | % 7
  g'1-- | % 8
  \break
  \mark \default d'4-. r4 fis'4-. r4 | % 9
  cis'4-. r4 e'4-. r4 | % 10
  b4-. r4 fis'4-. r4 | % 11
  g'4-. r4 d'4-. r4 | % 12
  d'4-.\< r4 fis'4-. r4 | % 13
  cis'4-. r4 e'4-. r4 | % 14
  b4-. r4 fis'4-. r4 | % 15
  g'4-.\! r4 d'4-. r4 | % 16
  \break
  \mark \default d'4--\mf fis'4-- fis'4-- e'4-- | % 17
  cis'4-- e'4-- e'4-- d'4-- | % 18
  b4-- d'4-- fis'4-- cis'4-- \breathe | % 19
  g'4-- d'4-- d'4-- g'4-- | % 20
  d'4--\< fis'4-- fis'4-- e'4-- | % 21
  cis'4-- e'4-- e'4-- d'4-- \breathe | % 22
  b4-- d'4-- fis'4-- cis'4-- | % 23
  g'4--\! d'4-- d'4-- g'4-- | % 24
  \break
  \mark \default d'2--\f \breathe fis'2-- | % 25
  cis'2-- e'2-- | % 26
  b2-- fis'2-- \breathe | % 27
  g'2-- d'2-- | % 28
  d'2--\> fis'2-- | % 29
  g'2-- \breathe d'2-- | % 30
  cis'2--^\markup { \italic "rit." } e'2-- | % 31
  fis'2--\!\mp fis'2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 46" opus = "The dotted rhythms bounce: play the short note short and light.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key e \minor \tempo "Allegro" 4. = 68 \mark \default e'4.--\mf b4.-- | % 1
  d'4.-- fis'4.-- | % 2
  g'4.-- d'4.-- | % 3
  c'4.-- e'4.-- \breathe | % 4
  e'4.-- b4.-- | % 5
  d'4.-- fis'4.-- | % 6
  b4.-- fis'4.-- | % 7
  e'4.-- b4.-- \breathe | % 8
  \break
  \mark \default c'4.\mp c'4. | % 9
  d'4. d'4. | % 10
  b4. b4. | % 11
  e'4. e'4. \breathe | % 12
  c'4.\< c'4. | % 13
  c'4. c'4. | % 14
  e'4. e'4. | % 15
  b2.\! \breathe | % 16
  \break
  \mark \default e'4.--\f b4.-- | % 17
  d'4.-- fis'4.-- | % 18
  g'4.-- d'4.-- | % 19
  c'4.-- e'4.-- \breathe | % 20
  b4.--\< fis'4.-- | % 21
  c'4.-- g'4.-- | % 22
  c'4.-- e'4.-- | % 23
  b4.--\! fis'4.-- \breathe | % 24
  \break
  \mark \default b4.--\mf fis'4.-- | % 25
  e'4.-- b4.-- | % 26
  c'4.-- g'4.-- | % 27
  fis'4.-- fis'4.-- \breathe | % 28
  c'4.--\> g'4.-- | % 29
  d'4.-- fis'4.-- | % 30
  b4.--^\markup { \italic "rit." } fis'4.-- | % 31
  e'4.--\!\mp b4.-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 47" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 47" opus = "Play the off-beats lightly so the groove bounces.  This piece uses syncopation: count them carefully before you play. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key fis \minor \tempo \markup { \bold "Swing!" \concat { "(" \note {8} #UP \note {8} #UP " = " \note {4} #UP \raise #1 \tiny "3" \note {8} #UP ")" } } 4 = 102 \mark \default fis'4--\mf cis'4-- cis'4-- fis'4-- | % 1
  e'4-- b4-- e'4-- fis'4-- | % 2
  cis'4-- cis'4-- e'4-- d'4-- \breathe | % 3
  e'4-- b4-- e'4-- fis'4-- | % 4
  fis'4-- cis'4-- cis'4-- fis'4-- | % 5
  cis'4-- eis'4-- cis'4-- d'4-- \breathe | % 6
  eis'4-- eis'4-- eis'4-- fis'4-- | % 7
  fis'4-- cis'4-- fis'4-- cis'4-- | % 8
  \break
  \key a \major \mark \default e'4--\mp b4-- b4-- fis'4-- \breathe | % 9
  cis'4-- e'4-- cis'4-- d'4-- | % 10
  b4-- d'4-- fis'4-- cis'4-- | % 11
  e'4-- b4-- e'4-- fis'4-- \breathe | % 12
  cis'4--\< cis'4-- e'4-- d'4-- | % 13
  d'4-- fis'4-- d'4-- e'4-- | % 14
  cis'4-- cis'4-- e'4-- d'4-- \breathe | % 15
  cis'4--\! e'4-- cis'4-- e'4-- | % 16
  \break
  \key fis \minor \mark \default fis'4--\f cis'4-- cis'4-- fis'4-- | % 17
  e'4-- b4-- e'4-- fis'4-- \breathe | % 18
  cis'4-- cis'4-- e'4-- d'4-- | % 19
  e'4-- b4-- e'4-- fis'4-- | % 20
  e'4--\< b4-- b4-- fis'4-- \breathe | % 21
  b4-- fis'4-- b4-- cis'4-- | % 22
  b4-- d'4-- fis'4-- cis'4-- | % 23
  eis'4--\! eis'4-- eis'4-- eis'4-- \breathe | % 24
  \break
  \mark \default b4--\mf d'4-- fis'4-- cis'4-- | % 25
  b4-- fis'4-- b4-- cis'4-- | % 26
  fis'4-- cis'4-- cis'4-- fis'4-- \breathe | % 27
  cis'4-- eis'4-- cis'4-- d'4-- | % 28
  d'4--\> fis'4-- fis'4-- e'4-- | % 29
  b4-- fis'4-- b4-- cis'4-- \breathe | % 30
  eis'4--^\markup { \italic "rit." } eis'4-- eis'4-- fis'4-- | % 31
  fis'4--\!\mp cis'4-- fis'4-- cis'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 48" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \major \tempo "Adagio" 4 = 62 \mark \default c'1--\p | % 1
  c'1-- \breathe | % 2
  f'1-- | % 3
  g'1-- \breathe | % 4
  c'1-- | % 5
  c'1-- \breathe | % 6
  f'1-- | % 7
  g'1-- \breathe | % 8
  \break
  \mark \default c'4-.\mp r4 g'4-. r4 | % 9
  c'4-. r4 e'4-. r4 | % 10
  f'4-. r4 c'4-. r4 | % 11
  g'4-. r4 d'4-. r4 | % 12
  c'4-.\< r4 g'4-. r4 | % 13
  c'4-. r4 e'4-. r4 | % 14
  f'4-. r4 c'4-. r4 | % 15
  g'4-.\! r4 d'4-. r4 | % 16
  \break
  \mark \default c'4--\mf e'4-- g'4-- d'4-- | % 17
  c'4-- e'4-- e'4-- d'4-- \breathe | % 18
  f'4-- c'4-- c'4-- g'4-- | % 19
  g'4-- d'4-- d'4-- g'4-- \breathe | % 20
  c'4--\< e'4-- g'4-- d'4-- | % 21
  c'4-- e'4-- e'4-- d'4-- \breathe | % 22
  f'4-- c'4-- c'4-- g'4-- | % 23
  g'4--\! d'4-- d'4-- g'4-- \breathe | % 24
  \break
  \mark \default c'2--\f g'2-- | % 25
  c'2-- e'2-- \breathe | % 26
  f'2-- c'2-- | % 27
  g'2-- d'2-- \breathe | % 28
  c'2--\> g'2-- | % 29
  c'2-- e'2-- \breathe | % 30
  g'2--^\markup { \italic "rit." } d'2-- | % 31
  c'2--\!\mp g'2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 49" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 49" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses syncopation: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key f \major \tempo "Allegro" 4 = 100 \mark \default f'1--\mp | % 1
  c'1-- | % 2
  bes1-- \breathe | % 3
  c'1-- | % 4
  f'1-- | % 5
  c'1-- \breathe | % 6
  bes1-- | % 7
  c'1-- | % 8
  \break
  \mark \default f'4-. r4 c'4-. r4 | % 9
  c'4-. r4 g'4-. r4 | % 10
  bes4-. r4 f'4-. r4 | % 11
  c'4-. r4 g'4-. r4 | % 12
  f'4-.\< r4 c'4-. r4 | % 13
  c'4-. r4 g'4-. r4 | % 14
  bes4-. r4 f'4-. r4 | % 15
  c'4-.\! r4 g'4-. r4 | % 16
  \break
  \mark \default f'4--\mf c'4-- c'4-- g'4-- | % 17
  c'4-- g'4-- g'4-- d'4-- | % 18
  bes4-- d'4-- f'4-- c'4-- \breathe | % 19
  c'4-- g'4-- g'4-- d'4-- | % 20
  f'4--\< c'4-- c'4-- g'4-- | % 21
  c'4-- g'4-- g'4-- d'4-- \breathe | % 22
  bes4-- d'4-- f'4-- c'4-- | % 23
  c'4--\! g'4-- g'4-- d'4-- | % 24
  \break
  \mark \default f'2--\f \breathe c'2-- | % 25
  c'2-- g'2-- | % 26
  bes2-- f'2-- \breathe | % 27
  c'2-- g'2-- | % 28
  f'2--\> c'2-- | % 29
  d'2-- \breathe f'2-- | % 30
  c'2--^\markup { \italic "rit." } g'2-- | % 31
  f'2--\!\mp c'2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 50" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key b \minor \tempo "Moderato" 4 = 64 \mark \default b1--\p | % 1
  cis'1-- \breathe | % 2
  fis'1-- | % 3
  b1-- \breathe | % 4
  g'1-- | % 5
  cis'1-- \breathe | % 6
  ais1-- | % 7
  b1-- \breathe | % 8
  \break
  \key d \major \mark \default d'4-.\mp r4 fis'4-. r4 | % 9
  e'4-. r4 b4-. r4 | % 10
  cis'4-. r4 e'4-. r4 | % 11
  d'4-. r4 fis'4-. r4 | % 12
  b4-.\< r4 fis'4-. r4 | % 13
  g'4-. r4 d'4-. r4 | % 14
  g'4-. r4 d'4-. r4 | % 15
  d'4-.\! r4 fis'4-. r4 | % 16
  \break
  \key b \minor \mark \default b4--\f d'4-- fis'4-- cis'4-- | % 17
  cis'4-- e'4-- e'4-- d'4-- \breathe | % 18
  fis'4-- fis'4-- fis'4-- g'4-- | % 19
  e'4-- b4-- b4-- fis'4-- \breathe | % 20
  fis'4--\< ais4-- cis'4-- g'4-- | % 21
  g'4-- d'4-- d'4-- g'4-- \breathe | % 22
  e'4-- g'4-- b4-- fis'4-- | % 23
  ais4--\! cis'4-- cis'4-- b4-- \breathe | % 24
  \break
  \mark \default fis'2.\mf fis'4 | % 25
  b8 b4. b2 \breathe | % 26
  g'2. g'4 | % 27
  cis'8 cis'4. cis'2 \breathe | % 28
  b2.\> b4 | % 29
  e'2. \breathe e'4 | % 30
  ais2.^\markup { \italic "rit." } ais4 | % 31
  b1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 51" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 51" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  This piece uses sixteenth notes: count them carefully before you play. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key d \major \tempo "Jig tempo" 4. = 60 \mark \default d'4.--\mf a'4.-- | % 1
  d'4.-- a'4.-- | % 2
  g'4.-- d'4.-- | % 3
  e'4.-- b4.-- \breathe | % 4
  cis'4.-- e'4.-- | % 5
  d'4.-- a'4.-- | % 6
  cis'4.-- e'4.-- | % 7
  d'4.-- a'4.-- \breathe | % 8
  \break
  \key a \major \mark \default a'4.\mp a'4. | % 9
  a'2. | % 10
  b4. b4. | % 11
  b2. \breathe | % 12
  gis'4.\< gis'4. | % 13
  fis'4. fis'4. | % 14
  d'4. d'4. | % 15
  a'2.\! \breathe | % 16
  \break
  \key d \major \mark \default a'4.--\f e'4.-- | % 17
  d'4.-- a'4.-- | % 18
  a'4.-- e'4.-- | % 19
  fis'4.-- cis'4.-- \breathe | % 20
  e'4.--\< b4.-- | % 21
  e'4.-- b4.-- | % 22
  e'4.-- b4.-- | % 23
  a'4.--\! e'4.-- \breathe | % 24
  \break
  \mark \default g'4.--\mf d'4.-- | % 25
  e'4.-- b4.-- | % 26
  a'4.-- e'4.-- | % 27
  d'4.-- a'4.-- \breathe | % 28
  g'4.--\> d'4.-- | % 29
  e'4.-- b4.-- | % 30
  cis'4.--^\markup { \italic "rit." } e'4.-- | % 31
  d'4.--\!\mp a'4.-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 52" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key e \minor \tempo "Easy swing" 4 = 124 \mark \default e'4--\mf g'4-- b4-- fis'4-- | % 1
  g'4-- d'4-- g'4-- a'4-- | % 2
  d'4-- fis'4-- a'4-- e'4-- | % 3
  a'4-- e'4-- a'4-- a'4-- \breathe | % 4
  e'4-- g'4-- b4-- fis'4-- | % 5
  b4-- fis'4-- b4-- c'4-- | % 6
  b4-- dis'4-- fis'4-- c'4-- | % 7
  e'4-- b4-- e'4-- b4-- \breathe | % 8
  \break
  \mark \default c'4--\mp e'4-- g'4-- d'4-- | % 9
  a'4-- e'4-- a'4-- a'4-- | % 10
  d'4-- fis'4-- a'4-- e'4-- | % 11
  g'4-- d'4-- g'4-- a'4-- \breathe | % 12
  c'4--\< e'4-- g'4-- d'4-- | % 13
  a'4-- e'4-- a'4-- a'4-- | % 14
  a'4-- c'4-- e'4-- a'4-- | % 15
  b4--\! fis'4-- b4-- fis'4-- \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 133 \mark \default e'4--\f g'4-- b4-- fis'4-- | % 17
  b4-- fis'4-- b4-- c'4-- | % 18
  e'4-- g'4-- b4-- fis'4-- | % 19
  d'4-- a'4-- d'4-- e'4-- | % 20
  g'4--\< b4-- d'4-- a'4-- \breathe | % 21
  d'4-- a'4-- d'4-- e'4-- | % 22
  a'4-- c'4-- e'4-- a'4-- | % 23
  b4--\! fis'4-- b4-- fis'4-- | % 24
  \break
  \mark \default e'4--\mf g'4-- b4-- fis'4-- | % 25
  e'4-- g'4-- e'4-- fis'4-- \breathe | % 26
  b4-- dis'4-- fis'4-- c'4-- | % 27
  b4-- fis'4-- b4-- c'4-- | % 28
  c'4--\> e'4-- g'4-- d'4-- | % 29
  d'4-- a'4-- d'4-- e'4-- | % 30
  b4--^\markup { \italic "rit." } dis'4-- fis'4-- c'4-- \breathe | % 31
  e'4--\!\mp b4-- e'4-- b4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 53" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 53" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses sixteenth notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key fis \minor \tempo "Moderato" 4 = 72 \mark \default fis'1--\p | % 1
  b1-- | % 2
  e'1-- \breathe | % 3
  a'1-- | % 4
  d'1-- | % 5
  b1-- \breathe | % 6
  cis'1-- | % 7
  cis'1-- | % 8
  \break
  \mark \default fis'4-.\mp r4 cis'4-. r4 | % 9
  b4-. r4 fis'4-. r4 | % 10
  e'4-. r4 b4-. r4 | % 11
  a'4-. r4 e'4-. r4 | % 12
  d'4-.\< r4 a'4-. r4 | % 13
  b4-. r4 fis'4-. r4 | % 14
  eis'4-. r4 gis'4-. r4 | % 15
  cis'4-.\! r4 gis'4-. r4 | % 16
  \break
  \mark \default fis'4--\mf a'4-- cis'4-- gis'4-- | % 17
  b4-- fis'4-- fis'4-- cis'4-- | % 18
  e'4-- gis'4-- b4-- fis'4-- \breathe | % 19
  a'4-- e'4-- e'4-- a'4-- | % 20
  d'4--\< fis'4-- a'4-- e'4-- | % 21
  b4-- fis'4-- fis'4-- cis'4-- \breathe | % 22
  eis'4-- eis'4-- gis'4-- fis'4-- | % 23
  cis'4--\! gis'4-- gis'4-- d'4-- | % 24
  \break
  \mark \default fis'2--\f \breathe cis'2-- | % 25
  b2-- fis'2-- | % 26
  e'2-- b2-- \breathe | % 27
  a'2-- e'2-- | % 28
  d'2--\> a'2-- | % 29
  d'2-- \breathe fis'2-- | % 30
  cis'2--^\markup { \italic "rit." } gis'2-- | % 31
  fis'2--\!\mp cis'2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 54" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key c \major \tempo "Allegretto" 4 = 86 \mark \default c'4-.\mf r4 | % 1
  a'4-. r4 | % 2
  f'4-. r4 | % 3
  d'4-. r4 | % 4
  g'4-. r4 | % 5
  c'4-. r4 | % 6
  b4-. r4 | % 7
  c'4-. r4 | % 8
  \break
  \key g \major \mark \default g'2--\mp | % 9
  b2-- | % 10
  c'2-- | % 11
  c'2-- | % 12
  g'2--\< | % 13
  e'2-- \breathe | % 14
  c'2-- | % 15
  g'2--\! | % 16
  \break
  \key c \major \tempo "Più mosso" 4 = 92 \mark \default c'4--\mf e'4-- | % 17
  c'4-- g'4-- | % 18
  g'4-- b4-- | % 19
  c'4-- g'4-- \breathe | % 20
  a'4--\< c'4-- | % 21
  f'4-- c'4-- | % 22
  d'4-- f'4-- | % 23
  g'4--\! d'4-- | % 24
  \break
  \mark \default f'2--\f | % 25
  f'2-- \breathe | % 26
  g'2-- | % 27
  c'2-- | % 28
  f'2--\> | % 29
  d'2-- | % 30
  g'2--^\markup { \italic "rit." } | % 31
  c'2--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 55" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 55" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses sixteenth notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Allegro" 4 = 82 \mark \default f'1--\mp | % 1
  d'1-- | % 2
  c'1-- \breathe | % 3
  bes'1-- | % 4
  a'1-- | % 5
  bes'1-- \breathe | % 6
  c'1-- | % 7
  bes'1-- | % 8
  \break
  \mark \default f'4-. r4 c'4-. r4 | % 9
  d'4-. r4 f'4-. r4 | % 10
  c'4-. r4 g'4-. r4 | % 11
  bes'4-. r4 f'4-. r4 | % 12
  a'4-.\< r4 c'4-. r4 | % 13
  bes'4-. r4 f'4-. r4 | % 14
  c'4-. r4 g'4-. r4 | % 15
  bes'4-.\! r4 f'4-. r4 | % 16
  \break
  \mark \default f'4--\mf a'4-- c'4-- g'4-- | % 17
  d'4-- f'4-- f'4-- e'4-- | % 18
  c'4-- e'4-- g'4-- d'4-- \breathe | % 19
  bes'4-- f'4-- f'4-- bes'4-- | % 20
  a'4--\< a'4-- c'4-- bes'4-- | % 21
  bes'4-- f'4-- f'4-- bes'4-- \breathe | % 22
  c'4-- e'4-- g'4-- d'4-- | % 23
  bes'4--\! f'4-- f'4-- bes'4-- | % 24
  \break
  \mark \default f'2--\f c'2-- \breathe | % 25
  d'2-- f'2-- | % 26
  c'2-- g'2-- | % 27
  bes'2-- f'2-- \breathe | % 28
  f'2--\> c'2-- | % 29
  bes'2-- f'2-- | % 30
  c'2--^\markup { \italic "rit." } g'2-- \breathe | % 31
  f'2--\!\mp c'2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 56" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key b \minor \tempo "Moderato" 4 = 60 \mark \default b1--\p | % 1
  e'1-- \breathe | % 2
  e'1-- | % 3
  b1-- \breathe | % 4
  b1-- | % 5
  g'1-- \breathe | % 6
  fis'1-- | % 7
  b1-- \breathe | % 8
  \break
  \mark \default b4-.\mp r4 fis'4-. r4 | % 9
  g'4-. r4 d'4-. r4 | % 10
  g'4-. r4 b4-. r4 | % 11
  fis'4-. r4 cis'4-. r4 | % 12
  b4-.\< r4 fis'4-. r4 | % 13
  g'4-. r4 d'4-. r4 | % 14
  e'4-. r4 b4-. r4 | % 15
  fis'4-.\! r4 cis'4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 64 \mark \default b4--\f d'4-- fis'4-- cis'4-- | % 17
  a'4-- e'4-- e'4-- a'4-- \breathe | % 18
  d'4-- fis'4-- a'4-- e'4-- | % 19
  e'4-- b4-- b4-- fis'4-- \breathe | % 20
  b4--\< d'4-- fis'4-- cis'4-- | % 21
  d'4-- a'4-- a'4-- e'4-- \breathe | % 22
  e'4-- g'4-- b4-- fis'4-- | % 23
  fis'4--\! cis'4-- cis'4-- g'4-- \breathe | % 24
  \break
  \mark \default a'4\mf a'2. | % 25
  b2 b4 b4 \breathe | % 26
  d'4 d'2. | % 27
  a'2 a'4 a'4 \breathe | % 28
  g'4\> g'2. | % 29
  g'4 g'2. \breathe | % 30
  fis'2.^\markup { \italic "rit." } fis'4 | % 31
  b1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 57" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 57" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  This piece uses sixteenth notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key g \major \tempo "March" 4 = 114 \mark \default g'4-.\mf r4 d'4-. r4 | % 1
  d'4-. r4 a'4-. r4 | % 2
  d'4-. r4 a'4-. r4 | % 3
  c'4-. r4 g'4-. r4 | % 4
  g'4-. r4 d'4-. r4 | % 5
  d'4-. r4 a'4-. r4 | % 6
  d'4-. r4 a'4-. r4 | % 7
  b4-. r4 d'4-. r4 | % 8
  \break
  \key d \major \mark \default d'4-.\f r4 a'4-. r4 | % 9
  g'4-. r4 d'4-. r4 | % 10
  e'4-. r4 b4-. r4 | % 11
  fis'4-. r4 cis'4-. r4 | % 12
  b4-.\< r4 fis'4-. r4 | % 13
  g'4-. r4 d'4-. r4 | % 14
  g'4-. r4 d'4-. r4 | % 15
  d'4-.\! r4 a'4-. r4 | % 16
  \break
  \key g \major \mark \default g'4-. r4 d'4-. r4 | % 17
  d'4-. r4 a'4-. r4 | % 18
  g'4-. r4 d'4-. r4 | % 19
  b4-. r4 fis'4-. r4 | % 20
  c'4-.\< r4 g'4-. r4 | % 21
  g'4-. r4 d'4-. r4 | % 22
  a'4-. r4 e'4-. r4 | % 23
  d'4-.\! r4 a'4-. r4 | % 24
  \break
  \mark \default d'4-.\ff r4 a'4-. r4 | % 25
  c'4-. r4 g'4-. r4 | % 26
  g'4-. r4 d'4-. r4 | % 27
  d'4-. r4 a'4-. r4 | % 28
  e'4-.\> r4 b4-. r4 | % 29
  a'4-. r4 e'4-. r4 | % 30
  fis'4-.^\markup { \italic "rit." } r4 a'4-. r4 | % 31
  g'4-.\!\mp r4 d'4-. r4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 58" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key a \major \tempo "Andante" 4 = 62 \mark \default a'2.--\p | % 1
  e'2.-- | % 2
  fis'2.-- \breathe | % 3
  cis'2.-- | % 4
  d'2.-- | % 5
  a'2.-- \breathe | % 6
  d'2.-- | % 7
  e'2.-- | % 8
  \break
  \mark \default a'4--\mp cis'4-- e'4-- \breathe | % 9
  e'4-- b4-- b4-- | % 10
  fis'4-- a'4-- cis'4-- | % 11
  cis'4-- gis'4-- gis'4-- \breathe | % 12
  fis'4--\< fis'4-- a'4-- | % 13
  a'4-- e'4-- e'4-- | % 14
  d'4-- fis'4-- a'4-- \breathe | % 15
  e'4--\! b4-- b4-- | % 16
  \break
  \tempo "Più mosso" 4 = 66 \mark \default a'4--\mf cis'4-- e'4-- | % 17
  e'4-- b4-- b4-- \breathe | % 18
  fis'4-- a'4-- cis'4-- | % 19
  cis'4-- gis'4-- gis'4-- | % 20
  fis'4--\< fis'4-- a'4-- \breathe | % 21
  a'4-- e'4-- e'4-- | % 22
  d'4-- fis'4-- a'4-- | % 23
  e'4--\! b4-- b4-- \breathe | % 24
  \break
  \mark \default a'4--\f cis'4-- e'4-- | % 25
  e'4-- b4-- b4-- | % 26
  fis'4-- a'4-- cis'4-- \breathe | % 27
  cis'4-- gis'4-- gis'4-- | % 28
  fis'4--\> fis'4-- a'4-- | % 29
  a'4-- e'4-- e'4-- \breathe | % 30
  e'4--^\markup { \italic "rit." } gis'4-- b4-- | % 31
  a'4--\!\mp e'4-- e'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 59" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 59" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses sixteenth notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \minor \tempo "Allegretto" 4 = 80 \mark \default a'1--\mp | % 1
  d'1-- | % 2
  g'1-- \breathe | % 3
  e'1-- | % 4
  a'1-- | % 5
  d'1-- \breathe | % 6
  g'1-- | % 7
  e'1-- | % 8
  \break
  \mark \default a'4-. r4 e'4-. r4 | % 9
  d'4-. r4 a'4-. r4 | % 10
  g'4-. r4 d'4-. r4 | % 11
  e'4-. r4 b4-. r4 | % 12
  a'4-.\< r4 e'4-. r4 | % 13
  d'4-. r4 a'4-. r4 | % 14
  g'4-. r4 d'4-. r4 | % 15
  e'4-.\! r4 b4-. r4 | % 16
  \break
  \mark \default a'4--\mf c'4-- e'4-- a'4-- | % 17
  d'4-- a'4-- a'4-- e'4-- | % 18
  g'4-- b4-- d'4-- a'4-- \breathe | % 19
  e'4-- b4-- b4-- f'4-- | % 20
  a'4--\< c'4-- e'4-- a'4-- | % 21
  d'4-- a'4-- a'4-- e'4-- \breathe | % 22
  g'4-- b4-- d'4-- a'4-- | % 23
  e'4--\! b4-- b4-- f'4-- | % 24
  \break
  \mark \default a'2--\f \breathe e'2-- | % 25
  d'2-- a'2-- | % 26
  g'2-- d'2-- \breathe | % 27
  e'2-- b2-- | % 28
  a'2--\> e'2-- | % 29
  d'2-- \breathe a'2-- | % 30
  gis'2--^\markup { \italic "rit." } b2-- | % 31
  a'2--\!\mp e'2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 60" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \minor \tempo "Medium swing" 4 = 106 \mark \default d'4--\mf f'4-- a'4-- e'4-- | % 1
  a'4-- e'4-- a'4-- bes'4-- | % 2
  a'4-- cis'4-- e'4-- bes'4-- | % 3
  bes'4-- f'4-- bes'4-- bes'4-- \breathe | % 4
  d'4-- f'4-- a'4-- e'4-- | % 5
  a'4-- e'4-- a'4-- bes'4-- | % 6
  cis'4-- cis'4-- e'4-- d'4-- | % 7
  d'4-- a'4-- d'4-- a'4-- \breathe | % 8
  \break
  \key f \major \mark \default f'4--\mp a'4-- c'4-- g'4-- | % 9
  g'4-- d'4-- g'4-- a'4-- | % 10
  e'4-- e'4-- g'4-- f'4-- | % 11
  f'4-- c'4-- f'4-- g'4-- \breathe | % 12
  f'4--\< f'4-- a'4-- g'4-- | % 13
  bes'4-- f'4-- bes'4-- bes'4-- | % 14
  bes'4-- d'4-- f'4-- bes'4-- | % 15
  f'4--\! c'4-- f'4-- c'4-- \breathe | % 16
  \break
  \key d \minor \tempo "Più mosso" 4 = 114 \mark \default d'4--\f f'4-- a'4-- e'4-- | % 17
  a'4-- e'4-- a'4-- bes'4-- | % 18
  d'4-- f'4-- a'4-- e'4-- | % 19
  c'4-- g'4-- c'4-- d'4-- \breathe | % 20
  g'4--\< bes'4-- d'4-- a'4-- | % 21
  d'4-- a'4-- d'4-- e'4-- | % 22
  g'4-- bes'4-- d'4-- a'4-- | % 23
  a'4--\! e'4-- a'4-- e'4-- \breathe | % 24
  \break
  \mark \default d'4--\mf f'4-- a'4-- e'4-- | % 25
  d'4-- f'4-- d'4-- e'4-- | % 26
  a'4-- cis'4-- e'4-- bes'4-- | % 27
  a'4-- e'4-- a'4-- bes'4-- \breathe | % 28
  bes'4--\> d'4-- f'4-- bes'4-- | % 29
  c'4-- g'4-- c'4-- d'4-- | % 30
  cis'4--^\markup { \italic "rit." } cis'4-- e'4-- d'4-- | % 31
  d'4--\!\mp a'4-- d'4-- a'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 61" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 61" opus = "The dotted rhythms bounce: play the short note short and light.  This piece uses dotted-eighth and sixteenth rhythms: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key f \major \tempo "Allegro" 4. = 70 \mark \default f'4.--\mf c'4.-- | % 1
  c'4.-- g'4.-- | % 2
  f'4.-- c'4.-- | % 3
  g'4.-- d'4.-- | % 4
  bes'4.-- f'4.-- \breathe | % 5
  c'4.-- g'4.-- | % 6
  e'4.-- g'4.-- | % 7
  f'4.-- c'4.-- | % 8
  \break
  \mark \default f'4.\mp f'4. | % 9
  c'4. c'4. \breathe | % 10
  c'4. c'4. | % 11
  d'4. d'4. | % 12
  bes'4.\< bes'4. | % 13
  c'4. c'4. | % 14
  g'4. g'4. \breathe | % 15
  c'2.\! | % 16
  \break
  \mark \default d'4.--\f a'4.-- | % 17
  c'4.-- g'4.-- | % 18
  f'4.-- c'4.-- | % 19
  g'4.-- d'4.-- \breathe | % 20
  a'4.--\< e'4.-- | % 21
  bes'4.-- f'4.-- | % 22
  g'4.-- d'4.-- | % 23
  c'4.--\! g'4.-- | % 24
  \break
  \mark \default c'4.--\mf g'4.-- \breathe | % 25
  d'4.-- a'4.-- | % 26
  bes'4.-- f'4.-- | % 27
  c'4.-- g'4.-- | % 28
  d'4.--\> a'4.-- | % 29
  g'4.-- d'4.-- \breathe | % 30
  e'4.--^\markup { \italic "rit." } g'4.-- | % 31
  f'4.--\!\mp c'4.-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 62" opus = "Keep the accompaniment short and soft so the tune floats on top.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key a \minor \tempo "Tempo di valse" 4 = 108 \mark \default a'4--\mp r2 | % 1
  c'4-- r2 | % 2
  g'4-- r2 | % 3
  b4-- r2 | % 4
  a'4-- r2 | % 5
  c'4-- r2 | % 6
  gis'4-- r2 | % 7
  e'4-- r2 | % 8
  \break
  \mark \default f'4--\mf r2 | % 9
  e'4-- r2 | % 10
  e'4-- r2 | % 11
  b4-- r2 | % 12
  a'4--\< r2 | % 13
  a'4-- r2 | % 14
  a'4-- r2 | % 15
  b4--\! r2 | % 16
  \break
  \tempo "Più mosso" 4 = 116 \mark \default a'4--\f r2 | % 17
  c'4-- r2 | % 18
  e'4-- r2 | % 19
  e'4-- r2 | % 20
  g'4--\< r2 | % 21
  g'4-- r2 | % 22
  d'4-- r2 | % 23
  b4--\! r2 | % 24
  \break
  \mark \default e'2.\mf | % 25
  e'2. | % 26
  a'2. | % 27
  f'2. | % 28
  d'2.\> \breathe | % 29
  d'2. | % 30
  gis'2^\markup { \italic "rit." } gis'4 | % 31
  a'2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 63" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 63" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses dotted-eighth and sixteenth rhythms: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key g \major \tempo "Adagio" 4 = 60 \mark \default g'2.--\p | % 1
  e'2.-- | % 2
  c'2.-- \breathe | % 3
  d'2.-- | % 4
  g'2.-- | % 5
  e'2.-- \breathe | % 6
  c'2.-- | % 7
  d'2.-- | % 8
  \break
  \mark \default b4--\mp b4-- d'4-- \breathe | % 9
  e'4-- b4-- b4-- | % 10
  c'4-- e'4-- g'4-- | % 11
  d'4-- a'4-- a'4-- \breathe | % 12
  g'4--\< b4-- d'4-- | % 13
  e'4-- b4-- b4-- | % 14
  e'4-- e'4-- g'4-- \breathe | % 15
  d'4--\! a'4-- a'4-- | % 16
  \break
  \mark \default b4--\mf b4-- d'4-- | % 17
  e'4-- b4-- b4-- \breathe | % 18
  c'4-- e'4-- g'4-- | % 19
  d'4-- a'4-- a'4-- | % 20
  g'4--\< b4-- d'4-- \breathe | % 21
  e'4-- b4-- b4-- | % 22
  e'4-- e'4-- g'4-- | % 23
  d'4--\! a'4-- a'4-- \breathe | % 24
  \break
  \mark \default g'4--\f b4-- d'4-- | % 25
  e'4-- b4-- b4-- | % 26
  c'4-- e'4-- g'4-- \breathe | % 27
  d'4-- a'4-- a'4-- | % 28
  b4--\> b4-- d'4-- | % 29
  e'4-- b4-- b4-- \breathe | % 30
  d'4--^\markup { \italic "rit." } fis'4-- a'4-- | % 31
  g'4--\!\mp d'4-- d'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 64" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \major \tempo "Bossa nova" 4 = 104 \mark \default a'4.--\mf e'8-. a'4.-- a'8-. | % 1
  a'4.-- e'8-. a'4-- a'4-- | % 2
  e'4.-- b8-. e'4.-- fis'8-. | % 3
  a'4.-- e'8-. a'4-- a'4-- \breathe | % 4
  e'4.-- b8-. e'4.-- fis'8-. | % 5
  a'4.-- e'8-. a'4-- a'4-- | % 6
  e'4.-- b8-. e'4.-- fis'8-. | % 7
  cis'4.-- e'8-. cis'4-- d'4-- \breathe | % 8
  \break
  \key e \major \mark \default e'4.--\mp b8-. e'4.-- fis'8-. | % 9
  b4.-- dis'8-. b4-- cis'4-- | % 10
  a'4.-- e'8-. a'4.-- a'8-. | % 11
  a'4.-- e'8-. a'4-- a'4-- \breathe | % 12
  e'4.--\< b8-. e'4.-- fis'8-. | % 13
  a'4.-- e'8-. a'4-- a'4-- | % 14
  e'4.-- b8-. e'4.-- fis'8-. | % 15
  e'4.--\! b8-. e'4-- fis'4-- \breathe | % 16
  \break
  \key a \major \tempo "Più mosso" 4 = 112 \mark \default a'4.--\mf e'8-. a'4.-- a'8-. | % 17
  a'4.-- e'8-. a'4-- a'4-- | % 18
  e'4.-- b8-. e'4.-- fis'8-. | % 19
  a'4.-- e'8-. a'4-- a'4-- \breathe | % 20
  b4.--\< fis'8-. b4.-- cis'8-. | % 21
  e'4.-- b8-. e'4-- fis'4-- | % 22
  fis'4.-- cis'8-. fis'4.-- gis'8-. | % 23
  gis'4.--\! b8-. gis'4-- a'4-- \breathe | % 24
  \break
  \mark \default d'4.--\f a'8-. d'4.-- e'8-. | % 25
  d'4.-- fis'8-. d'4-- e'4-- | % 26
  e'4.-- b8-. e'4.-- fis'8-. | % 27
  a'4.-- e'8-. a'4-- a'4-- \breathe | % 28
  d'4.--\> a'8-. d'4.-- e'8-. | % 29
  b4.-- fis'8-. b4-- cis'4-- | % 30
  gis'4.--^\markup { \italic "rit." } b8-. gis'4.-- a'8-. | % 31
  a'4.--\!\mp e'8-. a'4-- a'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 65" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 65" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted-eighth and sixteenth rhythms: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key e \minor \tempo "Allegretto" 4 = 98 \mark \default e'1--\mp | % 1
  fis'1-- | % 2
  e'1-- | % 3
  b1-- \breathe | % 4
  e'1-- | % 5
  fis'1-- | % 6
  e'1-- | % 7
  b1-- \breathe | % 8
  \break
  \mark \default e'4-. r4 b4-. r4 | % 9
  fis'4-. r4 a'4-. r4 | % 10
  e'4-. r4 g'4-. r4 | % 11
  b4-. r4 fis'4-. r4 | % 12
  e'4-.\< r4 b4-. r4 | % 13
  fis'4-. r4 a'4-. r4 | % 14
  e'4-. r4 g'4-. r4 | % 15
  b4-.\! r4 fis'4-. r4 | % 16
  \break
  \mark \default e'4--\mf g'4-- b4-- fis'4-- | % 17
  fis'4-- a'4-- a'4-- g'4-- | % 18
  e'4-- e'4-- g'4-- fis'4-- | % 19
  b4-- fis'4-- fis'4-- c'4-- \breathe | % 20
  e'4--\< g'4-- b4-- fis'4-- | % 21
  fis'4-- a'4-- a'4-- g'4-- | % 22
  e'4-- e'4-- g'4-- fis'4-- | % 23
  b4--\! fis'4-- fis'4-- c'4-- \breathe | % 24
  \break
  \mark \default e'2--\f b2-- | % 25
  fis'2-- a'2-- | % 26
  e'2-- g'2-- | % 27
  b2-- \breathe fis'2-- | % 28
  e'2--\> b2-- | % 29
  a'2-- e'2-- | % 30
  dis'2--^\markup { \italic "rit." } fis'2-- \breathe | % 31
  e'2--\!\mp b2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 66" opus = "Play the off-beats lightly so the groove bounces.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key fis \minor \tempo "Medium swing" 4 = 124 \mark \default fis'4--\mf a'4-- cis'4-- gis'4-- | % 1
  cis'4-- gis'4-- cis'4-- d'4-- | % 2
  fis'4-- a'4-- cis'4-- gis'4-- | % 3
  b4-- fis'4-- b4-- cis'4-- \breathe | % 4
  fis'4-- a'4-- cis'4-- gis'4-- | % 5
  cis'4-- gis'4-- cis'4-- d'4-- | % 6
  cis'4-- eis'4-- gis'4-- d'4-- | % 7
  a'4-- cis'4-- a'4-- cis'4-- \breathe | % 8
  \break
  \mark \default d'4--\mp fis'4-- a'4-- e'4-- | % 9
  e'4-- b4-- e'4-- fis'4-- | % 10
  a'4-- cis'4-- e'4-- a'4-- | % 11
  b4-- fis'4-- b4-- cis'4-- \breathe | % 12
  fis'4--\< a'4-- cis'4-- gis'4-- | % 13
  e'4-- b4-- e'4-- fis'4-- | % 14
  fis'4-- a'4-- cis'4-- gis'4-- | % 15
  cis'4--\! gis'4-- cis'4-- gis'4-- \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 133 \mark \default fis'4--\f a'4-- cis'4-- gis'4-- | % 17
  e'4-- b4-- e'4-- fis'4-- | % 18
  a'4-- cis'4-- e'4-- a'4-- | % 19
  e'4-- b4-- e'4-- fis'4-- | % 20
  a'4--\< cis'4-- e'4-- a'4-- \breathe | % 21
  d'4-- a'4-- d'4-- e'4-- | % 22
  b4-- d'4-- fis'4-- cis'4-- | % 23
  cis'4--\! gis'4-- cis'4-- gis'4-- | % 24
  \break
  \mark \default fis'4--\mf a'4-- cis'4-- gis'4-- | % 25
  d'4-- a'4-- d'4-- e'4-- \breathe | % 26
  cis'4-- cis'4-- e'4-- d'4-- | % 27
  e'4-- b4-- e'4-- fis'4-- | % 28
  d'4--\> fis'4-- a'4-- e'4-- | % 29
  e'4-- b4-- e'4-- fis'4-- | % 30
  eis'4--^\markup { \italic "rit." } eis'4-- gis'4-- fis'4-- \breathe | % 31
  fis'4--\!\mp cis'4-- fis'4-- cis'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 67" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 67" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  This piece uses dotted-eighth and sixteenth rhythms: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key d \major \tempo "Alla marcia" 4 = 100 \mark \default d'8-.\mf r8 a'8-. r8 | % 1
  d'8-. r8 a'8-. r8 | % 2
  cis'8-. r8 e'8-. r8 | % 3
  d'8-. r8 a'8-. r8 | % 4
  b8-. r8 fis'8-. r8 | % 5
  g'8-. r8 d'8-. r8 | % 6
  a'8-. r8 e'8-. r8 | % 7
  fis'8-. r8 a'8-. r8 | % 8
  \break
  \key a \major \mark \default a'8-.\f r8 e'8-. r8 | % 9
  a'8-. r8 e'8-. r8 | % 10
  d'8-. r8 fis'8-. r8 | % 11
  d'8-. r8 a'8-. r8 | % 12
  a'8-.\< r8 e'8-. r8 | % 13
  d'8-. r8 a'8-. r8 | % 14
  d'8-. r8 a'8-. r8 | % 15
  a'8-.\! r8 e'8-. r8 | % 16
  \break
  \key d \major \mark \default d'8-. r8 a'8-. r8 | % 17
  d'8-. r8 a'8-. r8 | % 18
  cis'8-. r8 e'8-. r8 | % 19
  d'8-. r8 a'8-. r8 | % 20
  a'8-.\< r8 e'8-. r8 | % 21
  fis'8-. r8 a'8-. r8 | % 22
  e'8-. r8 b8-. r8 | % 23
  a'8-.\! r8 e'8-. r8 | % 24
  \break
  \mark \default a'8-.\ff r8 e'8-. r8 | % 25
  a'8-. r8 e'8-. r8 | % 26
  d'8-. r8 a'8-. r8 | % 27
  b8-. r8 fis'8-. r8 | % 28
  g'8-.\> r8 d'8-. r8 | % 29
  e'8-. r8 b8-. r8 | % 30
  a'8-.^\markup { \italic "rit." } r8 e'8-. r8 | % 31
  d'8-.\!\mp r8 a'8-. r8 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 68" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key e \major \tempo "Moderato" 4 = 64 \mark \default e'1--\p | % 1
  a'1-- \breathe | % 2
  cis'1-- | % 3
  b1-- \breathe | % 4
  e'1-- | % 5
  a'1-- \breathe | % 6
  fis'1-- | % 7
  b1-- \breathe | % 8
  \break
  \mark \default e'4-.\mp r4 b4-. r4 | % 9
  a'4-. r4 e'4-. r4 | % 10
  e'4-. r4 gis'4-. r4 | % 11
  b4-. r4 fis'4-. r4 | % 12
  e'4-.\< r4 b4-. r4 | % 13
  a'4-. r4 e'4-. r4 | % 14
  fis'4-. r4 cis'4-. r4 | % 15
  b4-.\! r4 fis'4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default e'4--\mf gis'4-- b4-- fis'4-- | % 17
  a'4-- e'4-- e'4-- a'4-- | % 18
  e'4-- e'4-- gis'4-- fis'4-- \breathe | % 19
  b4-- fis'4-- fis'4-- cis'4-- | % 20
  e'4--\< gis'4-- b4-- fis'4-- | % 21
  a'4-- e'4-- e'4-- a'4-- \breathe | % 22
  fis'4-- a'4-- cis'4-- gis'4-- | % 23
  b4--\! fis'4-- fis'4-- cis'4-- | % 24
  \break
  \mark \default e'2--\f \breathe b2-- | % 25
  a'2-- e'2-- | % 26
  cis'2-- gis'2-- \breathe | % 27
  dis'2-- fis'2-- | % 28
  e'2--\> b2-- | % 29
  cis'2-- \breathe e'2-- | % 30
  b2--^\markup { \italic "rit." } fis'2-- | % 31
  e'2--\!\mp b2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 69" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 69" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted-eighth and sixteenth rhythms: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key cis \minor \tempo "Moderato" 4 = 100 \mark \default e'1--\mp | % 1
  fis'1-- | % 2
  b1-- | % 3
  gis'1-- \breathe | % 4
  cis'1-- | % 5
  fis'1-- | % 6
  b1-- | % 7
  gis'1-- \breathe | % 8
  \break
  \mark \default e'4-. r4 gis'4-. r4 | % 9
  fis'4-. r4 cis'4-. r4 | % 10
  b4-. r4 fis'4-. r4 | % 11
  gis'4-. r4 dis'4-. r4 | % 12
  cis'4-.\< r4 gis'4-. r4 | % 13
  fis'4-. r4 cis'4-. r4 | % 14
  b4-. r4 fis'4-. r4 | % 15
  gis'4-.\! r4 dis'4-. r4 | % 16
  \break
  \mark \default e'4--\mf e'4-- gis'4-- fis'4-- | % 17
  fis'4-- cis'4-- cis'4-- gis'4-- | % 18
  b4-- dis'4-- fis'4-- cis'4-- | % 19
  gis'4-- dis'4-- dis'4-- a'4-- \breathe | % 20
  cis'4--\< e'4-- gis'4-- dis'4-- | % 21
  fis'4-- cis'4-- cis'4-- gis'4-- | % 22
  b4-- dis'4-- fis'4-- cis'4-- | % 23
  gis'4--\! dis'4-- dis'4-- a'4-- \breathe | % 24
  \break
  \mark \default e'2--\f gis'2-- | % 25
  fis'2-- cis'2-- | % 26
  b2-- fis'2-- | % 27
  gis'2-- \breathe dis'2-- | % 28
  cis'2--\> gis'2-- | % 29
  fis'2-- cis'2-- | % 30
  gis'2--^\markup { \italic "rit." } dis'2-- \breathe | % 31
  cis'2--\!\mp gis'2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 70" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key c \major \tempo "Moderato waltz" 4 = 116 \mark \default c'4--\mp r2 | % 1
  g'4-- r2 | % 2
  d'4-- r2 | % 3
  a'4-- r2 | % 4
  a'4-- r2 | % 5
  g'4-- r2 | % 6
  b4-- r2 | % 7
  g'4-- r2 | % 8
  \break
  \key g \major \mark \default g'4--\mf r2 | % 9
  b4-- r2 | % 10
  a'4-- r2 | % 11
  a'4-- r2 | % 12
  g'4--\< r2 | % 13
  g'4-- r2 | % 14
  g'4-- r2 | % 15
  d'4--\! r2 | % 16
  \break
  \key c \major \tempo "Più mosso" 4 = 125 \mark \default c'4--\f r2 | % 17
  g'4-- r2 | % 18
  c'4-- r2 | % 19
  b4-- r2 | % 20
  a'4--\< r2 | % 21
  c'4-- r2 | % 22
  d'4-- r2 | % 23
  d'4--\! r2 | % 24
  \break
  \mark \default d'2\mf d'4 | % 25
  d'8 d'4 d'4. | % 26
  a'2 a'4 | % 27
  e'8 e'4 e'4. | % 28
  f'2\> f'4 | % 29
  d'2 \breathe d'4 | % 30
  b2^\markup { \italic "rit." } b4 | % 31
  c'2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 71" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 71" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key e \major \tempo "Rhumba" 4 = 102 \mark \default e'4.--\mf b8-. e'4.-- fis'8-. | % 1
  a'4.-- e'8-. a'4-- a'4-- | % 2
  a'4.-- cis'8-. a'4.-- a'8-. | % 3
  cis'4.-- gis'8-. cis'4-- dis'4-- \breathe | % 4
  gis'4.-- dis'8-. gis'4.-- a'8-. | % 5
  fis'4.-- cis'8-. fis'4-- gis'4-- | % 6
  b4.-- fis'8-. b4.-- cis'8-. | % 7
  e'4.-- b8-. e'4-- fis'4-- \breathe | % 8
  \break
  \mark \default cis'4.--\mp gis'8-. cis'4.-- dis'8-. | % 9
  fis'4.-- cis'8-. fis'4-- gis'4-- | % 10
  b4.-- fis'8-. b4.-- cis'8-. | % 11
  e'4.-- b8-. e'4-- fis'4-- \breathe | % 12
  e'4.--\< b8-. e'4.-- fis'8-. | % 13
  a'4.-- e'8-. a'4-- a'4-- | % 14
  e'4.-- b8-. e'4.-- fis'8-. | % 15
  b4.--\! fis'8-. b4-- cis'4-- \breathe | % 16
  \break
  \mark \default e'4.--\mf b8-. e'4.-- fis'8-. | % 17
  a'4.-- e'8-. a'4-- a'4-- | % 18
  gis'4.-- dis'8-. gis'4.-- a'8-. | % 19
  a'4.-- e'8-. a'4-- a'4-- \breathe | % 20
  b4.--\< fis'8-. b4.-- cis'8-. | % 21
  e'4.-- b8-. e'4-- fis'4-- | % 22
  e'4.-- gis'8-. e'4.-- fis'8-. | % 23
  b4.--\! fis'8-. b4-- cis'4-- \breathe | % 24
  \break
  \mark \default e'4.--\f b8-. e'4.-- fis'8-. | % 25
  e'4.-- b8-. e'4-- fis'4-- | % 26
  fis'4.-- cis'8-. fis'4.-- gis'8-. | % 27
  fis'4.-- cis'8-. fis'4-- gis'4-- \breathe | % 28
  cis'4.--\> gis'8-. cis'4.-- dis'8-. | % 29
  fis'4.-- cis'8-. fis'4-- gis'4-- | % 30
  b4.--^\markup { \italic "rit." } fis'8-. b4.-- cis'8-. | % 31
  e'4.--\!\mp b8-. e'4-- fis'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 72" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key cis \minor \tempo "Driving rock" 4 = 126 \mark \default cis'8->\mf cis'8-. cis'8-. cis'8-. cis'8-> cis'8-. gis'8-. dis'8-. | % 1
  a'8-> a'8-. a'8-. a'8-. a'8-> e'8-. a'8-. a'8-. | % 2
  b8-> b8-. b8-. b8-. b8-> b8-. fis'8-. cis'8-. | % 3
  gis'8-> gis'8-. gis'8-. gis'8-. gis'8-> dis'8-. gis'8-. a'8-. \breathe | % 4
  cis'8-> cis'8-. cis'8-. cis'8-. cis'8-> cis'8-. gis'8-. dis'8-. | % 5
  a'8-> a'8-. a'8-. a'8-. a'8-> e'8-. a'8-. a'8-. | % 6
  gis'8-> gis'8-. gis'8-. gis'8-. gis'8-> gis'8-. dis'8-. a'8-. | % 7
  e'8-> e'8-. e'8-. e'8-. e'8-> gis'8-. e'8-. fis'8-. \breathe | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 126 \mark \default a'4--\mp r2 | % 9
  b4-- r2 | % 10
  b4-- r2 | % 11
  fis'4-- r2 | % 12
  e'4--\< r2 | % 13
  cis'4-- r2 | % 14
  fis'4-- r2 | % 15
  dis'4--\! r2 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 136 \mark \default cis'8->\f cis'8-. cis'8-. cis'8-. cis'8-> cis'8-. gis'8-. dis'8-. | % 17
  a'8-> a'8-. a'8-. a'8-. a'8-> e'8-. a'8-. a'8-. | % 18
  gis'8-> gis'8-. gis'8-. gis'8-. gis'8-> gis'8-. dis'8-. a'8-. | % 19
  cis'8-> cis'8-. cis'8-. cis'8-. cis'8-> gis'8-. cis'8-. dis'8-. | % 20
  b8->\< b8-. b8-. b8-. b8-> b8-. fis'8-. cis'8-. \breathe | % 21
  e'8-> e'8-. e'8-. e'8-. e'8-> b8-. e'8-. fis'8-. | % 22
  fis'8-> fis'8-. fis'8-. fis'8-. fis'8-> fis'8-. cis'8-. gis'8-. | % 23
  gis'8->\! gis'8-. gis'8-. gis'8-. gis'8-> dis'8-. gis'8-. a'8-. | % 24
  \break
  \mark \default cis'8->\ff cis'8-. cis'8-. cis'8-. cis'8-> cis'8-. gis'8-. dis'8-. | % 25
  e'8-> e'8-. e'8-. e'8-. e'8-> b8-. e'8-. fis'8-. \breathe | % 26
  b8-> b8-. b8-. b8-. b8-> b8-. fis'8-. cis'8-. | % 27
  a'8-> a'8-. a'8-. a'8-. a'8-> cis'8-. a'8-. a'8-. | % 28
  a'8->\> a'8-. a'8-. a'8-. a'8-> a'8-. e'8-. a'8-. | % 29
  b8-> b8-. b8-. b8-. b8-> fis'8-. b8-. cis'8-. | % 30
  bis8->^\markup { \italic "rit." } bis8-. bis8-. bis8-. bis8-> bis8-. dis'8-. cis'8-. \breathe | % 31
  cis'8->\!\mp cis'8-. cis'8-. cis'8-. cis'8-> gis'8-. cis'8-. dis'8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 73" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 73" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \major \tempo "Andante" 4 = 62 \mark \default g'1--\p | % 1
  d'1-- \breathe | % 2
  e'1-- | % 3
  b1-- \breathe | % 4
  c'1-- | % 5
  g'1-- \breathe | % 6
  c'1-- | % 7
  d'1-- \breathe | % 8
  \break
  \mark \default g'4-.\mp r4 d'4-. r4 | % 9
  fis'4-. r4 a'4-. r4 | % 10
  e'4-. r4 b4-. r4 | % 11
  b4-. r4 fis'4-. r4 | % 12
  c'4-.\< r4 g'4-. r4 | % 13
  b4-. r4 d'4-. r4 | % 14
  c'4-. r4 g'4-. r4 | % 15
  d'4-.\! r4 a'4-. r4 | % 16
  \break
  \mark \default g'4--\mf b4-- d'4-- a'4-- | % 17
  fis'4-- a'4-- a'4-- g'4-- \breathe | % 18
  e'4-- g'4-- b4-- fis'4-- | % 19
  b4-- fis'4-- fis'4-- c'4-- \breathe | % 20
  c'4--\< e'4-- g'4-- d'4-- | % 21
  b4-- d'4-- d'4-- c'4-- \breathe | % 22
  c'4-- e'4-- g'4-- d'4-- | % 23
  d'4--\! a'4-- a'4-- e'4-- \breathe | % 24
  \break
  \mark \default g'2--\f d'2-- | % 25
  fis'2-- a'2-- \breathe | % 26
  e'2-- b2-- | % 27
  b2-- fis'2-- \breathe | % 28
  c'2--\> g'2-- | % 29
  g'2-- d'2-- \breathe | % 30
  d'2--^\markup { \italic "rit." } a'2-- | % 31
  g'2--\!\mp d'2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 74" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \major \tempo "Tempo di marcia" 4 = 112 \mark \default a'4-.\mf r4 e'4-. r4 | % 1
  a'4-. r4 e'4-. r4 | % 2
  d'4-. r4 a'4-. r4 | % 3
  d'4-. r4 fis'4-. r4 | % 4
  e'4-. r4 b4-. r4 | % 5
  a'4-. r4 e'4-. r4 | % 6
  e'4-. r4 b4-. r4 | % 7
  cis'4-. r4 e'4-. r4 | % 8
  \break
  \key e \major \mark \default e'4-.\f r4 b4-. r4 | % 9
  b4-. r4 dis'4-. r4 | % 10
  a'4-. r4 e'4-. r4 | % 11
  a'4-. r4 e'4-. r4 | % 12
  e'4-.\< r4 b4-. r4 | % 13
  a'4-. r4 e'4-. r4 | % 14
  a'4-. r4 e'4-. r4 | % 15
  e'4-.\! r4 b4-. r4 | % 16
  \break
  \key a \major \tempo "Più mosso" 4 = 120 \mark \default a'4-. r4 e'4-. r4 | % 17
  a'4-. r4 e'4-. r4 | % 18
  cis'4-. r4 gis'4-. r4 | % 19
  cis'4-. r4 gis'4-. r4 | % 20
  b4-.\< r4 fis'4-. r4 | % 21
  e'4-. r4 b4-. r4 | % 22
  b4-. r4 fis'4-. r4 | % 23
  e'4-.\! r4 b4-. r4 | % 24
  \break
  \mark \default a'4-.\ff r4 e'4-. r4 | % 25
  a'4-. r4 e'4-. r4 | % 26
  d'4-. r4 a'4-. r4 | % 27
  b4-. r4 fis'4-. r4 | % 28
  d'4-.\> r4 a'4-. r4 | % 29
  b4-. r4 fis'4-. r4 | % 30
  gis'4-.^\markup { \italic "rit." } r4 b4-. r4 | % 31
  a'4-.\!\mp r4 e'4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 75" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 75" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key e \minor \tempo "Moderato" 4 = 88 \mark \default e'1--\mp | % 1
  a'1-- | % 2
  d'1-- \breathe | % 3
  dis'1-- | % 4
  e'1-- | % 5
  a'1-- \breathe | % 6
  d'1-- | % 7
  b1-- | % 8
  \break
  \mark \default e'4-. r4 b4-. r4 | % 9
  a'4-. r4 e'4-. r4 | % 10
  d'4-. r4 a'4-. r4 | % 11
  dis'4-. r4 fis'4-. r4 | % 12
  e'4-.\< r4 b4-. r4 | % 13
  a'4-. r4 e'4-. r4 | % 14
  d'4-. r4 a'4-. r4 | % 15
  b4-.\! r4 fis'4-. r4 | % 16
  \break
  \mark \default e'4--\mf g'4-- b4-- fis'4-- | % 17
  a'4-- e'4-- e'4-- a'4-- | % 18
  d'4-- fis'4-- a'4-- e'4-- \breathe | % 19
  dis'4-- fis'4-- fis'4-- e'4-- | % 20
  e'4--\< g'4-- b4-- fis'4-- | % 21
  a'4-- e'4-- e'4-- a'4-- \breathe | % 22
  d'4-- fis'4-- a'4-- e'4-- | % 23
  b4--\! fis'4-- fis'4-- c'4-- | % 24
  \break
  \mark \default e'2--\f b2-- \breathe | % 25
  a'2-- e'2-- | % 26
  fis'2-- a'2-- | % 27
  b2-- fis'2-- \breathe | % 28
  e'2--\> b2-- | % 29
  a'2-- e'2-- | % 30
  b2--^\markup { \italic "rit." } fis'2-- \breathe | % 31
  e'2--\!\mp b2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 76" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key fis \minor \tempo "Moderato waltz" 4 = 116 \mark \default fis'4--\mp r2 | % 1
  gis'4-- r2 | % 2
  d'4-- r2 | % 3
  cis'4-- r2 | % 4
  fis'4-- r2 | % 5
  gis'4-- r2 | % 6
  cis'4-- r2 | % 7
  cis'4-- r2 | % 8
  \break
  \mark \default cis'4--\mf r2 | % 9
  cis'4-- r2 | % 10
  b4-- r2 | % 11
  gis'4-- r2 | % 12
  fis'4--\< r2 | % 13
  a'4-- r2 | % 14
  b4-- r2 | % 15
  gis'4--\! r2 | % 16
  \break
  \tempo "Più mosso" 4 = 125 \mark \default fis'4--\f r2 | % 17
  b4-- r2 | % 18
  a'4-- r2 | % 19
  fis'4-- r2 | % 20
  cis'4--\< r2 | % 21
  a'4-- r2 | % 22
  b4-- r2 | % 23
  gis'4--\! r2 | % 24
  \break
  \mark \default e'4\mf e'2 | % 25
  fis'2 fis'4 | % 26
  fis'4 fis'2 | % 27
  cis'2 cis'4 | % 28
  d'4\> d'2 | % 29
  b4 b2 \breathe | % 30
  eis'2^\markup { \italic "rit." } eis'4 | % 31
  fis'2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 77" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 77" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key c \major \tempo "Moderato" 2 = 52 \mark \default c'8\f c'4. c'2 | % 1
  e'2 e'2 | % 2
  f'8 f'4. f'2 | % 3
  f'2 \breathe f'2 | % 4
  c'8 c'4. c'2 | % 5
  g'2 g'2 | % 6
  b8 b4. b2 \breathe | % 7
  c'1 | % 8
  \break
  \key g \major \mark \default g'2--\mp d'2-- | % 9
  c'2-- g'2-- | % 10
  d'2-- \breathe a'2-- | % 11
  d'2-- a'2-- | % 12
  g'2--\< d'2-- | % 13
  c'2-- g'2-- \breathe | % 14
  g'2-- d'2-- | % 15
  g'2--\! d'2-- | % 16
  \break
  \key c \major \mark \default c'4--\f e'4-- g'4-- d'4-- | % 17
  g'4-- d'4-- d'4-- a'4-- \breathe | % 18
  g'4-- b4-- d'4-- a'4-- | % 19
  g'4-- d'4-- d'4-- a'4-- | % 20
  g'4--\< b4-- d'4-- a'4-- | % 21
  d'4-- a'4-- a'4-- e'4-- \breathe | % 22
  d'4-- f'4-- a'4-- e'4-- | % 23
  g'4--\! d'4-- d'4-- a'4-- | % 24
  \break
  \mark \default c'4-.\ff r4 g'4-. r4 | % 25
  c'4-. r4 g'4-. r4 | % 26
  f'4-. r4 a'4-. r4 | % 27
  f'4-. r4 c'4-. r4 | % 28
  f'4-.\> r4 c'4-. r4 | % 29
  d'4-. r4 a'4-. r4 | % 30
  b4-.^\markup { \italic "rit." } r4 d'4-. r4 | % 31
  c'4-.\!\mp r4 g'4-. r4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 78" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key f \major \tempo "Adagio" 4 = 58 \mark \default f'2.--\p | % 1
  bes'2.-- | % 2
  d'2.-- \breathe | % 3
  c'2.-- | % 4
  f'2.-- | % 5
  bes'2.-- \breathe | % 6
  g'2.-- | % 7
  c'2.-- | % 8
  \break
  \mark \default f'4--\mp a'4-- c'4-- \breathe | % 9
  bes'4-- f'4-- f'4-- | % 10
  d'4-- f'4-- a'4-- | % 11
  e'4-- g'4-- g'4-- \breathe | % 12
  f'4--\< a'4-- c'4-- | % 13
  bes'4-- f'4-- f'4-- | % 14
  g'4-- bes'4-- d'4-- \breathe | % 15
  c'4--\! g'4-- g'4-- | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default f'4--\mf a'4-- c'4-- | % 17
  bes'4-- f'4-- f'4-- \breathe | % 18
  d'4-- f'4-- a'4-- | % 19
  e'4-- g'4-- g'4-- | % 20
  f'4--\< a'4-- c'4-- \breathe | % 21
  bes'4-- f'4-- f'4-- | % 22
  g'4-- bes'4-- d'4-- | % 23
  c'4--\! g'4-- g'4-- \breathe | % 24
  \break
  \mark \default f'4--\f a'4-- c'4-- | % 25
  d'4-- f'4-- f'4-- | % 26
  d'4-- f'4-- a'4-- \breathe | % 27
  c'4-- g'4-- g'4-- | % 28
  f'4--\> a'4-- c'4-- | % 29
  d'4-- f'4-- f'4-- \breathe | % 30
  c'4--^\markup { \italic "rit." } e'4-- g'4-- | % 31
  f'4--\!\mp c'4-- c'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 79" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 79" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \minor \tempo "Allegro" 4 = 90 \mark \default a'1--\mp | % 1
  f'1-- | % 2
  f'1-- \breathe | % 3
  e'1-- | % 4
  a'1-- | % 5
  f'1-- \breathe | % 6
  d'1-- | % 7
  e'1-- | % 8
  \break
  \mark \default a'4-. r4 e'4-. r4 | % 9
  f'4-. r4 c'4-. r4 | % 10
  f'4-. r4 a'4-. r4 | % 11
  e'4-. r4 b4-. r4 | % 12
  a'4-.\< r4 e'4-. r4 | % 13
  f'4-. r4 c'4-. r4 | % 14
  d'4-. r4 a'4-. r4 | % 15
  e'4-.\! r4 b4-. r4 | % 16
  \break
  \mark \default a'4--\mf c'4-- e'4-- a'4-- | % 17
  f'4-- c'4-- c'4-- g'4-- | % 18
  f'4-- f'4-- a'4-- g'4-- \breathe | % 19
  e'4-- b4-- b4-- f'4-- | % 20
  a'4--\< c'4-- e'4-- a'4-- | % 21
  f'4-- c'4-- c'4-- g'4-- \breathe | % 22
  d'4-- f'4-- a'4-- e'4-- | % 23
  e'4--\! b4-- b4-- f'4-- | % 24
  \break
  \mark \default a'2--\f e'2-- \breathe | % 25
  f'2-- c'2-- | % 26
  f'2-- a'2-- | % 27
  e'2-- b2-- \breathe | % 28
  a'2--\> e'2-- | % 29
  d'2-- a'2-- | % 30
  e'2--^\markup { \italic "rit." } b2-- \breathe | % 31
  a'2--\!\mp e'2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 80" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key b \minor \tempo "Straight eighths" 4 = 126 \mark \default b8->\mf b8-. b8-. b8-. b8-> b8-. fis'8-. cis'8-. | % 1
  fis'8-> fis'8-. fis'8-. fis'8-. fis'8-> a'8-. fis'8-. g'8-. | % 2
  e'8-> e'8-. e'8-. e'8-. e'8-> e'8-. b8-. fis'8-. | % 3
  e'8-> e'8-. e'8-. e'8-. e'8-> b8-. e'8-. fis'8-. \breathe | % 4
  b8-> b8-. b8-. b8-. b8-> b8-. fis'8-. cis'8-. | % 5
  fis'8-> fis'8-. fis'8-. fis'8-. fis'8-> cis'8-. fis'8-. g'8-. | % 6
  fis'8-> fis'8-. fis'8-. fis'8-. fis'8-> fis'8-. cis'8-. g'8-. | % 7
  b8-> b8-. b8-. b8-. b8-> fis'8-. b8-. cis'8-. \breathe | % 8
  \break
  \key d \major \mark \default a'8->\mp a'8-. a'8-. a'8-. a'8-> a'8-. e'8-. a'8-. | % 9
  d'8-> d'8-. d'8-. d'8-. d'8-> a'8-. d'8-. e'8-. | % 10
  e'8-> e'8-. e'8-. e'8-. e'8-> e'8-. b8-. fis'8-. | % 11
  a'8-> a'8-. a'8-. a'8-. a'8-> e'8-. a'8-. a'8-. \breathe | % 12
  d'8->\< d'8-. d'8-. d'8-. d'8-> d'8-. a'8-. e'8-. | % 13
  b8-> b8-. b8-. b8-. b8-> fis'8-. b8-. cis'8-. | % 14
  g'8-> g'8-. g'8-. g'8-. g'8-> g'8-. d'8-. a'8-. | % 15
  d'8->\! d'8-. d'8-. d'8-. d'8-> a'8-. d'8-. e'8-. \breathe | % 16
  \break
  \key b \minor \tempo "Più mosso" 4 = 136 \mark \default b8->\f b8-. b8-. b8-. b8-> b8-. fis'8-. cis'8-. | % 17
  a'8-> a'8-. a'8-. a'8-. a'8-> e'8-. a'8-. a'8-. | % 18
  d'8-> d'8-. d'8-. d'8-. d'8-> d'8-. a'8-. e'8-. | % 19
  a'8-> a'8-. a'8-. a'8-. a'8-> e'8-. a'8-. a'8-. | % 20
  a'8->\< a'8-. a'8-. a'8-. a'8-> a'8-. e'8-. a'8-. \breathe | % 21
  e'8-> e'8-. e'8-. e'8-. e'8-> b8-. e'8-. fis'8-. | % 22
  e'8-> e'8-. e'8-. e'8-. e'8-> e'8-. b8-. fis'8-. | % 23
  fis'8->\! fis'8-. fis'8-. fis'8-. fis'8-> cis'8-. fis'8-. g'8-. | % 24
  \break
  \mark \default e'8->\ff e'8-. e'8-. e'8-. e'8-> e'8-. b8-. fis'8-. | % 25
  e'8-> e'8-. e'8-. e'8-. e'8-> b8-. e'8-. fis'8-. \breathe | % 26
  b8-> b8-. b8-. b8-. b8-> b8-. fis'8-. cis'8-. | % 27
  fis'8-> fis'8-. fis'8-. fis'8-. fis'8-> cis'8-. fis'8-. g'8-. | % 28
  g'8->\> g'8-. g'8-. g'8-. g'8-> g'8-. d'8-. a'8-. | % 29
  g'8-> g'8-. g'8-. g'8-. g'8-> b8-. g'8-. a'8-. | % 30
  fis'8->^\markup { \italic "rit." } fis'8-. fis'8-. fis'8-. fis'8-> fis'8-. cis'8-. g'8-. \breathe | % 31
  b8->\!\mp b8-. b8-. b8-. b8-> fis'8-. b8-. cis'8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 81" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 81" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key a \minor \tempo "March" 4 = 108 \mark \default a'4-.\mf r4 e'4-. r4 | % 1
  a'4-. r4 e'4-. r4 | % 2
  f'4-. r4 a'4-. r4 | % 3
  g'4-. r4 d'4-. r4 | % 4
  e'4-. r4 g'4-. r4 | % 5
  a'4-. r4 e'4-. r4 | % 6
  gis'4-. r4 b4-. r4 | % 7
  a'4-. r4 e'4-. r4 | % 8
  \break
  \key c \major \mark \default c'4-.\f r4 g'4-. r4 | % 9
  c'4-. r4 g'4-. r4 | % 10
  b4-. r4 d'4-. r4 | % 11
  d'4-. r4 a'4-. r4 | % 12
  e'4-.\< r4 b4-. r4 | % 13
  a'4-. r4 c'4-. r4 | % 14
  f'4-. r4 c'4-. r4 | % 15
  c'4-.\! r4 g'4-. r4 | % 16
  \break
  \key a \minor \mark \default c'4-. r4 g'4-. r4 | % 17
  c'4-. r4 e'4-. r4 | % 18
  e'4-. r4 b4-. r4 | % 19
  a'4-. r4 e'4-. r4 | % 20
  f'4-.\< r4 c'4-. r4 | % 21
  d'4-. r4 a'4-. r4 | % 22
  d'4-. r4 a'4-. r4 | % 23
  e'4-.\! r4 b4-. r4 | % 24
  \break
  \mark \default a'4-.\ff r4 e'4-. r4 | % 25
  c'4-. r4 g'4-. r4 | % 26
  g'4-. r4 d'4-. r4 | % 27
  f'4-. r4 c'4-. r4 | % 28
  d'4-.\> r4 a'4-. r4 | % 29
  g'4-. r4 d'4-. r4 | % 30
  gis'4-.^\markup { \italic "rit." } r4 b4-. r4 | % 31
  a'4-.\!\mp r4 e'4-. r4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 82" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key b \minor \tempo "Allegro moderato" 4 = 100 \mark \default b2--\mf fis'2-- | % 1
  fis'2-- cis'2-- | % 2
  g'2-- d'2-- | % 3
  e'2-- \breathe b2-- | % 4
  d'2-- fis'2-- | % 5
  fis'2-- cis'2-- | % 6
  fis'2-- cis'2-- \breathe | % 7
  b2-- fis'2-- | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 100 \mark \default fis'4--\mp r2 | % 9
  fis'4-- r2 | % 10
  e'4-- r2 | % 11
  cis'4-- r2 | % 12
  b4--\< r2 | % 13
  d'4-- r2 | % 14
  e'4-- r2 | % 15
  cis'4--\! r2 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 108 \mark \default b2--\mf fis'2-- | % 17
  a'2-- e'2-- | % 18
  fis'2-- a'2-- | % 19
  a'2-- \breathe e'2-- | % 20
  b2--\< fis'2-- | % 21
  g'2-- d'2-- | % 22
  e'2-- b2-- \breathe | % 23
  fis'2--\! cis'2-- | % 24
  \break
  \mark \default b4--\f d'4-- fis'4-- cis'4-- | % 25
  b4-- fis'4-- fis'4-- cis'4-- | % 26
  e'4-- g'4-- b4-- fis'4-- \breathe | % 27
  g'4-- b4-- b4-- a'4-- | % 28
  g'4--\> b4-- d'4-- a'4-- | % 29
  g'4-- b4-- b4-- a'4-- | % 30
  fis'4--^\markup { \italic "rit." } ais'4-- cis'4-- g'4-- \breathe | % 31
  b4--\!\mp fis'4-- fis'4-- cis'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 83" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 83" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key d \major \tempo "Moderato" 4 = 60 \mark \default d'2.--\p | % 1
  g'2.-- | % 2
  b2.-- \breathe | % 3
  a'2.-- | % 4
  d'2.-- | % 5
  g'2.-- \breathe | % 6
  e'2.-- | % 7
  a'2.-- | % 8
  \break
  \mark \default d'4--\mp fis'4-- a'4-- \breathe | % 9
  g'4-- d'4-- d'4-- | % 10
  b4-- d'4-- fis'4-- | % 11
  a'4-- e'4-- e'4-- \breathe | % 12
  d'4--\< fis'4-- a'4-- | % 13
  b4-- d'4-- d'4-- | % 14
  e'4-- g'4-- b4-- \breathe | % 15
  a'4--\! e'4-- e'4-- | % 16
  \break
  \mark \default d'4--\mf fis'4-- a'4-- | % 17
  g'4-- d'4-- d'4-- \breathe | % 18
  b4-- d'4-- fis'4-- | % 19
  a'4-- e'4-- e'4-- | % 20
  d'4--\< fis'4-- a'4-- \breathe | % 21
  b4-- d'4-- d'4-- | % 22
  e'4-- g'4-- b4-- | % 23
  a'4--\! e'4-- e'4-- \breathe | % 24
  \break
  \mark \default d'4--\f fis'4-- a'4-- | % 25
  g'4-- d'4-- d'4-- | % 26
  b4-- d'4-- fis'4-- \breathe | % 27
  a'4-- e'4-- e'4-- | % 28
  d'4--\> fis'4-- a'4-- | % 29
  g'4-- d'4-- d'4-- \breathe | % 30
  cis'4--^\markup { \italic "rit." } cis'4-- e'4-- | % 31
  d'4--\!\mp a'4-- a'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 84" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key b \major \tempo "Maestoso" 2 = 52 \mark \default b2.\f b4 | % 1
  b4 b4 b2 | % 2
  b2. b4 | % 3
  fis'4 fis'4 fis'2 \breathe | % 4
  b2. b4 | % 5
  b4 b4 b2 | % 6
  fis'2. fis'4 | % 7
  b1 \breathe | % 8
  \break
  \key fis \major \mark \default fis'2--\mp cis'2-- | % 9
  dis'2-- ais'2-- | % 10
  gis'2-- dis'2-- | % 11
  cis'2-- \breathe gis'2-- | % 12
  fis'2--\< cis'2-- | % 13
  b2-- fis'2-- | % 14
  b2-- fis'2-- \breathe | % 15
  fis'2--\! cis'2-- | % 16
  \break
  \key b \major \tempo "Più mosso" 2 = 56 \mark \default b4--\f dis'4-- fis'4-- cis'4-- | % 17
  b4-- fis'4-- fis'4-- cis'4-- | % 18
  b4-- dis'4-- fis'4-- cis'4-- \breathe | % 19
  fis'4-- cis'4-- cis'4-- gis'4-- | % 20
  fis'4--\< ais'4-- cis'4-- gis'4-- | % 21
  fis'4-- cis'4-- cis'4-- gis'4-- | % 22
  gis'4-- b4-- dis'4-- ais'4-- \breathe | % 23
  ais'4--\! cis'4-- cis'4-- ais'4-- | % 24
  \break
  \mark \default cis'4-.\ff r4 gis'4-. r4 | % 25
  cis'4-. r4 gis'4-. r4 | % 26
  gis'4-. r4 dis'4-. r4 | % 27
  dis'4-. r4 ais'4-. r4 | % 28
  e'4-.\> r4 b4-. r4 | % 29
  cis'4-. r4 gis'4-. r4 | % 30
  fis'4-.^\markup { \italic "rit." } r4 cis'4-. r4 | % 31
  b4-.\!\mp r4 fis'4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 85" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 85" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key cis \minor \tempo "Allegro" 4 = 92 \mark \default cis'1--\mp | % 1
  b1-- | % 2
  a'1-- \breathe | % 3
  gis'1-- | % 4
  cis'1-- | % 5
  b1-- \breathe | % 6
  a'1-- | % 7
  gis'1-- | % 8
  \break
  \mark \default cis'4-. r4 gis'4-. r4 | % 9
  b4-. r4 fis'4-. r4 | % 10
  a'4-. r4 e'4-. r4 | % 11
  gis'4-. r4 dis'4-. r4 | % 12
  cis'4-.\< r4 gis'4-. r4 | % 13
  b4-. r4 fis'4-. r4 | % 14
  a'4-. r4 e'4-. r4 | % 15
  gis'4-.\! r4 dis'4-. r4 | % 16
  \break
  \mark \default cis'4--\mf e'4-- gis'4-- dis'4-- | % 17
  b4-- fis'4-- fis'4-- cis'4-- | % 18
  a'4-- cis'4-- e'4-- a'4-- \breathe | % 19
  gis'4-- dis'4-- dis'4-- a'4-- | % 20
  cis'4--\< e'4-- gis'4-- dis'4-- | % 21
  b4-- fis'4-- fis'4-- cis'4-- \breathe | % 22
  a'4-- cis'4-- e'4-- a'4-- | % 23
  gis'4--\! dis'4-- dis'4-- a'4-- | % 24
  \break
  \mark \default cis'2--\f gis'2-- \breathe | % 25
  b2-- fis'2-- | % 26
  a'2-- e'2-- | % 27
  gis'2-- dis'2-- \breathe | % 28
  cis'2--\> gis'2-- | % 29
  fis'2-- cis'2-- | % 30
  gis'2--^\markup { \italic "rit." } dis'2-- \breathe | % 31
  cis'2--\!\mp gis'2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 86" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \major \tempo "Rhumba" 4 = 114 \mark \default g'4.--\mf d'8-. g'4.-- a'8-. | % 1
  g'4.-- d'8-. g'4-- a'4-- | % 2
  d'4.-- a'8-. d'4.-- e'8-. | % 3
  d'4.-- a'8-. d'4-- e'4-- \breathe | % 4
  g'4.-- d'8-. g'4.-- a'8-. | % 5
  g'4.-- d'8-. g'4-- a'4-- | % 6
  fis'4.-- a'8-. fis'4.-- g'8-. | % 7
  g'4.-- d'8-. g'4-- a'4-- \breathe | % 8
  \break
  \mark \default g'4.--\mp d'8-. g'4.-- a'8-. | % 9
  b4.-- fis'8-. b4-- c'4-- | % 10
  c'4.-- g'8-. c'4.-- d'8-. | % 11
  a'4.-- e'8-. a'4-- a'4-- \breathe | % 12
  d'4.--\< a'8-. d'4.-- e'8-. | % 13
  g'4.-- b8-. g'4-- a'4-- | % 14
  a'4.-- e'8-. a'4.-- a'8-. | % 15
  d'4.--\! a'8-. d'4-- e'4-- \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 123 \mark \default g'4.--\mf d'8-. g'4.-- a'8-. | % 17
  g'4.-- d'8-. g'4-- a'4-- | % 18
  d'4.-- a'8-. d'4.-- e'8-. | % 19
  fis'4.-- a'8-. fis'4-- g'4-- \breathe | % 20
  g'4.--\< d'8-. g'4.-- a'8-. | % 21
  g'4.-- b8-. g'4-- a'4-- | % 22
  a'4.-- e'8-. a'4.-- a'8-. | % 23
  d'4.--\! a'8-. d'4-- e'4-- \breathe | % 24
  \break
  \mark \default c'4.--\f g'8-. c'4.-- d'8-. | % 25
  a'4.-- e'8-. a'4-- a'4-- | % 26
  d'4.-- a'8-. d'4.-- e'8-. | % 27
  g'4.-- d'8-. g'4-- a'4-- \breathe | % 28
  c'4.--\> g'8-. c'4.-- d'8-. | % 29
  a'4.-- e'8-. a'4-- a'4-- | % 30
  fis'4.--^\markup { \italic "rit." } a'8-. fis'4.-- g'8-. | % 31
  g'4.--\!\mp d'8-. g'4-- a'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 87" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 87" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \major \tempo "Driving rock" 4 = 112 \mark \default a'8->\mf a'8-. a'8-. a'8-. a'8-> a'8-. e'8-. a'8-. | % 1
  d'8-> d'8-. d'8-. d'8-. d'8-> a'8-. d'8-. e'8-. | % 2
  b8-> b8-. b8-. b8-. b8-> b8-. fis'8-. cis'8-. | % 3
  e'8-> e'8-. e'8-. e'8-. e'8-> b8-. e'8-. fis'8-. \breathe | % 4
  a'8-> a'8-. a'8-. a'8-. a'8-> a'8-. e'8-. a'8-. | % 5
  b8-> b8-. b8-. b8-. b8-> fis'8-. b8-. cis'8-. | % 6
  gis'8-> gis'8-. gis'8-. gis'8-. gis'8-> gis'8-. b8-. a'8-. | % 7
  a'8-> a'8-. a'8-. a'8-. a'8-> e'8-. a'8-. a'8-. \breathe | % 8
  \break
  \key e \major \mark \default b8->\mp b8-. b8-. b8-. b8-> b8-. fis'8-. cis'8-. | % 9
  a'8-> a'8-. a'8-. a'8-. a'8-> e'8-. a'8-. a'8-. | % 10
  a'8-> a'8-. a'8-. a'8-. a'8-> a'8-. e'8-. a'8-. | % 11
  e'8-> e'8-. e'8-. e'8-. e'8-> b8-. e'8-. fis'8-. \breathe | % 12
  e'8->\< e'8-. e'8-. e'8-. e'8-> e'8-. b8-. fis'8-. | % 13
  a'8-> a'8-. a'8-. a'8-. a'8-> e'8-. a'8-. a'8-. | % 14
  a'8-> a'8-. a'8-. a'8-. a'8-> a'8-. e'8-. a'8-. | % 15
  e'8->\! e'8-. e'8-. e'8-. e'8-> b8-. e'8-. fis'8-. \breathe | % 16
  \break
  \key a \major \mark \default a'8->\f a'8-. a'8-. a'8-. a'8-> a'8-. e'8-. a'8-. | % 17
  d'8-> d'8-. d'8-. d'8-. d'8-> a'8-. d'8-. e'8-. | % 18
  cis'8-> cis'8-. cis'8-. cis'8-. cis'8-> cis'8-. gis'8-. d'8-. | % 19
  fis'8-> fis'8-. fis'8-. fis'8-. fis'8-> cis'8-. fis'8-. gis'8-. \breathe | % 20
  d'8->\< d'8-. d'8-. d'8-. d'8-> d'8-. a'8-. e'8-. | % 21
  e'8-> e'8-. e'8-. e'8-. e'8-> b8-. e'8-. fis'8-. | % 22
  b8-> b8-. b8-. b8-. b8-> b8-. fis'8-. cis'8-. | % 23
  e'8->\! e'8-. e'8-. e'8-. e'8-> b8-. e'8-. fis'8-. \breathe | % 24
  \break
  \mark \default e'8->\ff e'8-. e'8-. e'8-. e'8-> e'8-. b8-. fis'8-. | % 25
  a'8-> a'8-. a'8-. a'8-. a'8-> e'8-. a'8-. a'8-. | % 26
  d'8-> d'8-. d'8-. d'8-. d'8-> d'8-. a'8-. e'8-. | % 27
  d'8-> d'8-. d'8-. d'8-. d'8-> fis'8-. d'8-. e'8-. \breathe | % 28
  d'8->\> d'8-. d'8-. d'8-. d'8-> d'8-. a'8-. e'8-. | % 29
  b8-> b8-. b8-. b8-. b8-> fis'8-. b8-. cis'8-. | % 30
  gis'8->^\markup { \italic "rit." } gis'8-. gis'8-. gis'8-. gis'8-> gis'8-. b8-. a'8-. | % 31
  a'8->\!\mp a'8-. a'8-. a'8-. a'8-> e'8-. a'8-. a'8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 88" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key e \minor \tempo "Andante" 4 = 66 \mark \default e'1--\p | % 1
  a'1-- | % 2
  fis'1-- \breathe | % 3
  g'1-- | % 4
  c'1-- | % 5
  a'1-- \breathe | % 6
  b1-- | % 7
  b1-- | % 8
  \break
  \mark \default e'4-.\mp r4 b4-. r4 | % 9
  a'4-. r4 e'4-. r4 | % 10
  fis'4-. r4 a'4-. r4 | % 11
  g'4-. r4 d'4-. r4 | % 12
  c'4-.\< r4 g'4-. r4 | % 13
  a'4-. r4 e'4-. r4 | % 14
  b4-. r4 fis'4-. r4 | % 15
  b4-.\! r4 fis'4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default e'4--\mf g'4-- b4-- fis'4-- | % 17
  a'4-- e'4-- e'4-- a'4-- | % 18
  fis'4-- fis'4-- a'4-- g'4-- \breathe | % 19
  g'4-- d'4-- d'4-- a'4-- | % 20
  c'4--\< e'4-- g'4-- d'4-- | % 21
  a'4-- e'4-- e'4-- a'4-- \breathe | % 22
  b4-- dis'4-- fis'4-- c'4-- | % 23
  b4--\! fis'4-- fis'4-- c'4-- | % 24
  \break
  \mark \default e'2--\f \breathe b2-- | % 25
  a'2-- e'2-- | % 26
  d'2-- a'2-- \breathe | % 27
  g'2-- d'2-- | % 28
  c'2--\> g'2-- | % 29
  a'2-- \breathe e'2-- | % 30
  b2--^\markup { \italic "rit." } fis'2-- | % 31
  e'2--\!\mp b2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 89" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 89" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key gis \minor \tempo "Allegretto" 4 = 86 \mark \default gis'1--\mp | % 1
  e'1-- | % 2
  e'1-- \breathe | % 3
  dis'1-- | % 4
  gis'1-- | % 5
  e'1-- \breathe | % 6
  cis'1-- | % 7
  dis'1-- | % 8
  \break
  \mark \default gis'4-. r4 dis'4-. r4 | % 9
  e'4-. r4 b4-. r4 | % 10
  e'4-. r4 gis'4-. r4 | % 11
  dis'4-. r4 ais'4-. r4 | % 12
  gis'4-.\< r4 dis'4-. r4 | % 13
  e'4-. r4 b4-. r4 | % 14
  cis'4-. r4 gis'4-. r4 | % 15
  dis'4-.\! r4 ais'4-. r4 | % 16
  \break
  \mark \default gis'4--\mf b4-- dis'4-- ais'4-- | % 17
  e'4-- b4-- b4-- fis'4-- | % 18
  e'4-- e'4-- gis'4-- fis'4-- \breathe | % 19
  dis'4-- ais'4-- ais'4-- e'4-- | % 20
  gis'4--\< b4-- dis'4-- ais'4-- | % 21
  e'4-- b4-- b4-- fis'4-- \breathe | % 22
  cis'4-- e'4-- gis'4-- dis'4-- | % 23
  dis'4--\! ais'4-- ais'4-- e'4-- | % 24
  \break
  \mark \default gis'2--\f dis'2-- \breathe | % 25
  e'2-- b2-- | % 26
  e'2-- gis'2-- | % 27
  dis'2-- ais'2-- \breathe | % 28
  b2--\> dis'2-- | % 29
  e'2-- gis'2-- | % 30
  dis'2--^\markup { \italic "rit." } ais'2-- \breathe | % 31
  gis'2--\!\mp dis'2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 90" opus = "Short notes, bright sound: do not let the tempo drag.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \major \tempo "Allegretto" 4 = 106 \mark \default c'2--\mf g'2-- | % 1
  f'2-- c'2-- | % 2
  d'2-- a'2-- | % 3
  g'2-- \breathe d'2-- | % 4
  c'2-- g'2-- | % 5
  d'2-- a'2-- | % 6
  g'2-- d'2-- \breathe | % 7
  c'2-- g'2-- | % 8
  \break
  \key g \major \mark \default d'4-.\mp r4 a'4-. r4 | % 9
  c'4-. r4 g'4-. r4 | % 10
  c'4-. r4 g'4-. r4 | % 11
  g'4-. r4 d'4-. r4 | % 12
  g'4-.\< r4 d'4-. r4 | % 13
  c'4-. r4 g'4-. r4 | % 14
  c'4-. r4 g'4-. r4 | % 15
  g'4-.\! r4 d'4-. r4 | % 16
  \break
  \key c \major \tempo "Più mosso" 4 = 114 \mark \default c'2--\mf g'2-- | % 17
  f'2-- c'2-- | % 18
  e'2-- b2-- | % 19
  a'2-- e'2-- \breathe | % 20
  f'2--\< c'2-- | % 21
  g'2-- d'2-- | % 22
  d'2-- a'2-- | % 23
  g'2--\! d'2-- \breathe | % 24
  \break
  \mark \default g'4--\f b4-- d'4-- a'4-- | % 25
  c'4-- g'4-- g'4-- d'4-- | % 26
  f'4-- a'4-- c'4-- g'4-- | % 27
  f'4-- a'4-- a'4-- g'4-- \breathe | % 28
  f'4--\> a'4-- c'4-- g'4-- | % 29
  d'4-- a'4-- a'4-- e'4-- | % 30
  g'4--^\markup { \italic "rit." } b4-- d'4-- a'4-- | % 31
  c'4--\!\mp g'4-- g'4-- d'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 91" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 91" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key cis \minor \tempo "Alla marcia" 4 = 106 \mark \default cis'8-.\mf r8 gis'8-. r8 | % 1
  cis'8-. r8 gis'8-. r8 | % 2
  a'8-. r8 e'8-. r8 | % 3
  fis'8-. r8 cis'8-. r8 | % 4
  gis'8-. r8 dis'8-. r8 | % 5
  cis'8-. r8 gis'8-. r8 | % 6
  bis8-. r8 dis'8-. r8 | % 7
  cis'8-. r8 gis'8-. r8 | % 8
  \break
  \key e \major \mark \default b8-.\f r8 fis'8-. r8 | % 9
  e'8-. r8 b8-. r8 | % 10
  a'8-. r8 e'8-. r8 | % 11
  a'8-. r8 e'8-. r8 | % 12
  e'8-.\< r8 b8-. r8 | % 13
  a'8-. r8 e'8-. r8 | % 14
  e'8-. r8 b8-. r8 | % 15
  e'8-.\! r8 b8-. r8 | % 16
  \break
  \key cis \minor \mark \default cis'8-. r8 gis'8-. r8 | % 17
  e'8-. r8 b8-. r8 | % 18
  b8-. r8 fis'8-. r8 | % 19
  e'8-. r8 b8-. r8 | % 20
  a'8-.\< r8 cis'8-. r8 | % 21
  cis'8-. r8 gis'8-. r8 | % 22
  fis'8-. r8 cis'8-. r8 | % 23
  gis'8-.\! r8 dis'8-. r8 | % 24
  \break
  \mark \default fis'8-.\ff r8 cis'8-. r8 | % 25
  a'8-. r8 cis'8-. r8 | % 26
  gis'8-. r8 dis'8-. r8 | % 27
  cis'8-. r8 gis'8-. r8 | % 28
  a'8-.\> r8 e'8-. r8 | % 29
  a'8-. r8 cis'8-. r8 | % 30
  gis'8-.^\markup { \italic "rit." } r8 dis'8-. r8 | % 31
  cis'8-.\!\mp r8 gis'8-. r8 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 92" opus = "Short notes, bright sound: do not let the tempo drag.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key fis \minor \tempo "Vivace" 4 = 110 \mark \default fis'2--\mf cis'2-- | % 1
  cis'2-- gis'2-- | % 2
  d'2-- a'2-- | % 3
  b2-- \breathe fis'2-- | % 4
  fis'2-- cis'2-- | % 5
  cis'2-- gis'2-- | % 6
  eis'2-- gis'2-- \breathe | % 7
  fis'2-- cis'2-- | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 110 \mark \default cis'4--\mp r2 | % 9
  cis'4-- r2 | % 10
  b4-- r2 | % 11
  b4-- r2 | % 12
  a'4--\< r2 | % 13
  a'4-- r2 | % 14
  b4-- r2 | % 15
  gis'4--\! r2 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 118 \mark \default fis'2--\mf cis'2-- | % 17
  cis'2-- e'2-- | % 18
  e'2-- b2-- | % 19
  cis'2-- gis'2-- \breathe | % 20
  fis'2--\< cis'2-- | % 21
  d'2-- a'2-- | % 22
  b2-- fis'2-- | % 23
  cis'2--\! gis'2-- \breathe | % 24
  \break
  \mark \default b4--\f d'4-- fis'4-- cis'4-- | % 25
  b4-- fis'4-- fis'4-- cis'4-- | % 26
  fis'4-- a'4-- cis'4-- gis'4-- | % 27
  cis'4-- gis'4-- gis'4-- d'4-- \breathe | % 28
  d'4--\> fis'4-- a'4-- e'4-- | % 29
  b4-- fis'4-- fis'4-- cis'4-- | % 30
  cis'4--^\markup { \italic "rit." } eis'4-- gis'4-- d'4-- | % 31
  a'4--\!\mp cis'4-- cis'4-- a'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 93" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 93" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \major \tempo "Adagio" 4 = 62 \mark \default d'1--\p | % 1
  g'1-- \breathe | % 2
  b1-- | % 3
  a'1-- \breathe | % 4
  d'1-- | % 5
  g'1-- \breathe | % 6
  e'1-- | % 7
  a'1-- \breathe | % 8
  \break
  \mark \default d'4-.\mp r4 a'4-. r4 | % 9
  b4-. r4 d'4-. r4 | % 10
  b4-. r4 fis'4-. r4 | % 11
  a'4-. r4 e'4-. r4 | % 12
  d'4-.\< r4 a'4-. r4 | % 13
  g'4-. r4 d'4-. r4 | % 14
  g'4-. r4 b4-. r4 | % 15
  a'4-.\! r4 e'4-. r4 | % 16
  \break
  \mark \default d'4--\mf fis'4-- a'4-- e'4-- | % 17
  b4-- d'4-- d'4-- cis'4-- \breathe | % 18
  b4-- d'4-- fis'4-- cis'4-- | % 19
  a'4-- e'4-- e'4-- a'4-- \breathe | % 20
  d'4--\< fis'4-- a'4-- e'4-- | % 21
  g'4-- d'4-- d'4-- a'4-- \breathe | % 22
  g'4-- g'4-- b4-- a'4-- | % 23
  a'4--\! e'4-- e'4-- a'4-- \breathe | % 24
  \break
  \mark \default d'2--\f a'2-- | % 25
  g'2-- d'2-- \breathe | % 26
  b2-- fis'2-- | % 27
  a'2-- e'2-- \breathe | % 28
  d'2--\> a'2-- | % 29
  b2-- d'2-- \breathe | % 30
  a'2--^\markup { \italic "rit." } e'2-- | % 31
  d'2--\!\mp a'2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 94" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key b \major \tempo "Allegro maestoso" 2 = 50 \mark \default b2.\f b4 | % 1
  fis'2 fis'2 | % 2
  gis'2. gis'4 | % 3
  gis'2 \breathe gis'2 | % 4
  b2. b4 | % 5
  fis'2 fis'2 | % 6
  fis'2. \breathe fis'4 | % 7
  b1 | % 8
  \break
  \key fis \major \mark \default cis'2--\mp gis'2-- | % 9
  fis'2-- cis'2-- \breathe | % 10
  b2-- fis'2-- | % 11
  b2-- dis'2-- | % 12
  cis'2--\< gis'2-- | % 13
  fis'2-- \breathe ais'2-- | % 14
  b2-- fis'2-- | % 15
  fis'2--\! cis'2-- | % 16
  \break
  \key b \major \tempo "Più mosso" 2 = 54 \mark \default b4--\f dis'4-- fis'4-- cis'4-- \breathe | % 17
  fis'4-- cis'4-- cis'4-- gis'4-- | % 18
  fis'4-- ais'4-- cis'4-- gis'4-- | % 19
  fis'4-- cis'4-- cis'4-- gis'4-- | % 20
  b4--\< dis'4-- fis'4-- cis'4-- \breathe | % 21
  b4-- dis'4-- dis'4-- cis'4-- | % 22
  cis'4-- e'4-- gis'4-- dis'4-- | % 23
  fis'4--\! cis'4-- cis'4-- gis'4-- | % 24
  \break
  \mark \default e'4-.\ff r4 b4-. r4 | % 25
  e'4-. r4 b4-. r4 | % 26
  dis'4-. r4 fis'4-. r4 | % 27
  dis'4-. r4 ais'4-. r4 | % 28
  e'4-.\> r4 b4-. r4 | % 29
  cis'4-. r4 gis'4-. r4 | % 30
  fis'4-.^\markup { \italic "rit." } r4 cis'4-. r4 | % 31
  b4-.\!\mp r4 fis'4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 95" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 95" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key cis \minor \tempo "Allegretto" 4 = 84 \mark \default cis'1--\mp | % 1
  a'1-- | % 2
  a'1-- \breathe | % 3
  gis'1-- | % 4
  cis'1-- | % 5
  a'1-- \breathe | % 6
  fis'1-- | % 7
  gis'1-- | % 8
  \break
  \mark \default cis'4-. r4 gis'4-. r4 | % 9
  a'4-. r4 e'4-. r4 | % 10
  a'4-. r4 cis'4-. r4 | % 11
  gis'4-. r4 dis'4-. r4 | % 12
  cis'4-.\< r4 gis'4-. r4 | % 13
  a'4-. r4 e'4-. r4 | % 14
  fis'4-. r4 cis'4-. r4 | % 15
  gis'4-.\! r4 dis'4-. r4 | % 16
  \break
  \mark \default cis'4--\mf e'4-- gis'4-- dis'4-- | % 17
  a'4-- e'4-- e'4-- a'4-- | % 18
  a'4-- a'4-- cis'4-- a'4-- \breathe | % 19
  gis'4-- dis'4-- dis'4-- a'4-- | % 20
  cis'4--\< e'4-- gis'4-- dis'4-- | % 21
  a'4-- e'4-- e'4-- a'4-- \breathe | % 22
  fis'4-- a'4-- cis'4-- gis'4-- | % 23
  gis'4--\! dis'4-- dis'4-- a'4-- | % 24
  \break
  \mark \default cis'2--\f gis'2-- \breathe | % 25
  a'2-- e'2-- | % 26
  fis'2-- cis'2-- | % 27
  bis2-- dis'2-- \breathe | % 28
  cis'2--\> gis'2-- | % 29
  fis'2-- cis'2-- | % 30
  bis2--^\markup { \italic "rit." } dis'2-- \breathe | % 31
  cis'2--\!\mp gis'2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 96" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key fis \minor \tempo "Andante" 4 = 70 \mark \default fis'1--\p | % 1
  d'1-- | % 2
  fis'1-- \breathe | % 3
  fis'1-- | % 4
  b1-- | % 5
  fis'1-- \breathe | % 6
  eis'1-- | % 7
  fis'1-- | % 8
  \break
  \mark \default d'4-.\mp r4 a'4-. r4 | % 9
  b4-. r4 fis'4-. r4 | % 10
  e'4-. r4 b4-. r4 | % 11
  a'4-. r4 e'4-. r4 | % 12
  b4-.\< r4 fis'4-. r4 | % 13
  eis'4-. r4 gis'4-. r4 | % 14
  fis'4-. r4 cis'4-. r4 | % 15
  cis'4-.\! r4 gis'4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 75 \mark \default fis'4--\f a'4-- cis'4-- gis'4-- | % 17
  d'4-- a'4-- a'4-- e'4-- | % 18
  fis'4-- a'4-- cis'4-- gis'4-- \breathe | % 19
  fis'4-- cis'4-- cis'4-- gis'4-- | % 20
  b4--\< d'4-- fis'4-- cis'4-- | % 21
  b4-- fis'4-- fis'4-- cis'4-- \breathe | % 22
  b4-- d'4-- fis'4-- cis'4-- | % 23
  cis'4--\! gis'4-- gis'4-- d'4-- | % 24
  \break
  \mark \default cis'2.\mf \breathe cis'4 | % 25
  cis'4 cis'4 cis'2 | % 26
  fis'2. fis'4 | % 27
  d'4 d'4 d'2 \breathe | % 28
  b2.\> b4 | % 29
  b2. b4 | % 30
  cis'2.^\markup { \italic "rit." } \breathe cis'4 | % 31
  a'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 97" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 97" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \major \tempo "Bossa nova" 4 = 108 \mark \default d'4.--\mf a'8-. d'4.-- e'8-. | % 1
  d'4.-- a'8-. d'4-- e'4-- | % 2
  d'4.-- a'8-. d'4.-- e'8-. | % 3
  a'4.-- e'8-. a'4-- a'4-- \breathe | % 4
  d'4.-- a'8-. d'4.-- e'8-. | % 5
  d'4.-- a'8-. d'4-- e'4-- | % 6
  cis'4.-- e'8-. cis'4.-- d'8-. | % 7
  d'4.-- a'8-. d'4-- e'4-- \breathe | % 8
  \break
  \key a \major \mark \default a'4.--\mp e'8-. a'4.-- a'8-. | % 9
  fis'4.-- cis'8-. fis'4-- gis'4-- | % 10
  b4.-- fis'8-. b4.-- cis'8-. | % 11
  e'4.-- b8-. e'4-- fis'4-- \breathe | % 12
  a'4.--\< e'8-. a'4.-- a'8-. | % 13
  b4.-- fis'8-. b4-- cis'4-- | % 14
  d'4.-- a'8-. d'4.-- e'8-. | % 15
  a'4.--\! e'8-. a'4-- a'4-- \breathe | % 16
  \break
  \key d \major \mark \default d'4.--\mf a'8-. d'4.-- e'8-. | % 17
  d'4.-- a'8-. d'4-- e'4-- | % 18
  d'4.-- a'8-. d'4.-- e'8-. | % 19
  d'4.-- a'8-. d'4-- e'4-- \breathe | % 20
  a'4.--\< cis'8-. a'4.-- a'8-. | % 21
  a'4.-- cis'8-. a'4-- a'4-- | % 22
  e'4.-- b8-. e'4.-- fis'8-. | % 23
  a'4.--\! e'8-. a'4-- a'4-- \breathe | % 24
  \break
  \mark \default d'4.--\f a'8-. d'4.-- e'8-. | % 25
  g'4.-- d'8-. g'4-- a'4-- | % 26
  e'4.-- b8-. e'4.-- fis'8-. | % 27
  a'4.-- e'8-. a'4-- a'4-- \breathe | % 28
  b4.--\> fis'8-. b4.-- cis'8-. | % 29
  e'4.-- b8-. e'4-- fis'4-- | % 30
  cis'4.--^\markup { \italic "rit." } e'8-. cis'4.-- d'8-. | % 31
  d'4.--\!\mp a'8-. d'4-- e'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 98" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key b \major \tempo "Moderato" 4 = 60 \mark \default b2.--\p | % 1
  fis'2.-- | % 2
  gis'2.-- \breathe | % 3
  dis'2.-- | % 4
  e'2.-- | % 5
  b2.-- \breathe | % 6
  e'2.-- | % 7
  fis'2.-- | % 8
  \break
  \mark \default b4--\mp dis'4-- fis'4-- \breathe | % 9
  fis'4-- cis'4-- cis'4-- | % 10
  gis'4-- b4-- dis'4-- | % 11
  dis'4-- ais'4-- ais'4-- \breathe | % 12
  gis'4--\< gis'4-- b4-- | % 13
  b4-- fis'4-- fis'4-- | % 14
  e'4-- gis'4-- b4-- \breathe | % 15
  fis'4--\! cis'4-- cis'4-- | % 16
  \break
  \tempo "Più mosso" 4 = 64 \mark \default b4--\mf dis'4-- fis'4-- | % 17
  fis'4-- cis'4-- cis'4-- \breathe | % 18
  gis'4-- b4-- dis'4-- | % 19
  dis'4-- ais'4-- ais'4-- | % 20
  gis'4--\< gis'4-- b4-- \breathe | % 21
  b4-- fis'4-- fis'4-- | % 22
  e'4-- gis'4-- b4-- | % 23
  fis'4--\! cis'4-- cis'4-- \breathe | % 24
  \break
  \mark \default b4--\f dis'4-- fis'4-- | % 25
  fis'4-- cis'4-- cis'4-- | % 26
  gis'4-- b4-- dis'4-- \breathe | % 27
  fis'4-- ais'4-- ais'4-- | % 28
  e'4--\> gis'4-- b4-- | % 29
  b4-- fis'4-- fis'4-- \breathe | % 30
  fis'4--^\markup { \italic "rit." } ais'4-- cis'4-- | % 31
  b4--\!\mp fis'4-- fis'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 99" instrument = \markup { Baritone Saxophone — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 99" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key cis \minor \tempo "Moderato" 4 = 88 \mark \default cis'1--\mp | % 1
  a'1-- | % 2
  fis'1-- \breathe | % 3
  gis'1-- | % 4
  cis'1-- | % 5
  a'1-- \breathe | % 6
  fis'1-- | % 7
  gis'1-- | % 8
  \break
  \mark \default cis'4-. r4 gis'4-. r4 | % 9
  a'4-. r4 e'4-. r4 | % 10
  fis'4-. r4 cis'4-. r4 | % 11
  gis'4-. r4 dis'4-. r4 | % 12
  cis'4-.\< r4 gis'4-. r4 | % 13
  a'4-. r4 e'4-. r4 | % 14
  fis'4-. r4 cis'4-. r4 | % 15
  gis'4-.\! r4 dis'4-. r4 | % 16
  \break
  \mark \default cis'4--\mf e'4-- gis'4-- dis'4-- | % 17
  a'4-- e'4-- e'4-- a'4-- | % 18
  fis'4-- a'4-- cis'4-- gis'4-- \breathe | % 19
  gis'4-- dis'4-- dis'4-- a'4-- | % 20
  cis'4--\< e'4-- gis'4-- dis'4-- | % 21
  a'4-- e'4-- e'4-- a'4-- \breathe | % 22
  fis'4-- a'4-- cis'4-- gis'4-- | % 23
  gis'4--\! dis'4-- dis'4-- a'4-- | % 24
  \break
  \mark \default cis'2--\f gis'2-- \breathe | % 25
  a'2-- e'2-- | % 26
  a'2-- cis'2-- | % 27
  gis'2-- dis'2-- \breathe | % 28
  cis'2--\> gis'2-- | % 29
  fis'2-- cis'2-- | % 30
  gis'2--^\markup { \italic "rit." } dis'2-- \breathe | % 31
  cis'2--\!\mp gis'2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 100" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key fis \minor \tempo "Alla marcia" 4 = 116 \mark \default fis'8-.\mf r8 cis'8-. r8 | % 1
  fis'8-. r8 cis'8-. r8 | % 2
  b8-. r8 fis'8-. r8 | % 3
  b8-. r8 fis'8-. r8 | % 4
  fis'8-. r8 cis'8-. r8 | % 5
  fis'8-. r8 cis'8-. r8 | % 6
  eis'8-. r8 gis'8-. r8 | % 7
  fis'8-. r8 cis'8-. r8 | % 8
  \break
  \key a \major \mark \default e'8-.\f r8 b8-. r8 | % 9
  a'8-. r8 e'8-. r8 | % 10
  d'8-. r8 a'8-. r8 | % 11
  d'8-. r8 a'8-. r8 | % 12
  a'8-.\< r8 e'8-. r8 | % 13
  d'8-. r8 a'8-. r8 | % 14
  d'8-. r8 a'8-. r8 | % 15
  a'8-.\! r8 e'8-. r8 | % 16
  \break
  \key fis \minor \tempo "Più mosso" 4 = 125 \mark \default fis'8-. r8 cis'8-. r8 | % 17
  fis'8-. r8 cis'8-. r8 | % 18
  cis'8-. r8 e'8-. r8 | % 19
  a'8-. r8 e'8-. r8 | % 20
  e'8-.\< r8 b8-. r8 | % 21
  e'8-. r8 b8-. r8 | % 22
  b8-. r8 fis'8-. r8 | % 23
  cis'8-.\! r8 gis'8-. r8 | % 24
  \break
  \mark \default e'8-.\ff r8 b8-. r8 | % 25
  e'8-. r8 b8-. r8 | % 26
  a'8-. r8 e'8-. r8 | % 27
  fis'8-. r8 cis'8-. r8 | % 28
  d'8-.\> r8 a'8-. r8 | % 29
  gis'8-. r8 b8-. r8 | % 30
  cis'8-.^\markup { \italic "rit." } r8 gis'8-. r8 | % 31
  fis'8-.\!\mp r8 cis'8-. r8 | % 32
 \bar "|." } }
 } }

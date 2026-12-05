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

\bookpart { \header { title = "No. 1" instrument = \markup { Baritone Saxophone — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Sing every long note with a warm, connected sound, and let the tune pass from the woodwinds to the brass like a conversation." } \new Staff { \clef treble \compressMMRests \time 4/4 \key g \major \tempo "Andante" 4 = 66 \mark \default g'1--\p | % 1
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
 \bar "|." }
 }
\score { \header { piece = "No. 2" opus = "A short bass theme repeats four times and every time another layer joins. Keep your own line steady and in balance, and hear the bass underneath everything." } \new Staff { \clef treble \compressMMRests \time 4/4 \key c \major \tempo "Adagio" 4 = 58 \mark \default c'1--\p | % 1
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
 \bar "|." }
 } }

\bookpart { \header { title = "No. 3" instrument = \markup { Baritone Saxophone — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 3" opus = "The same tune enters again four bars later, so you are always playing a different bar from your neighbours. Count your entrance and listen across the band." } \new Staff { \clef treble \compressMMRests \time 4/4 \key d \major \tempo "Moderato" 4 = 84 \mark \default d'1--\mp | % 1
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
 \bar "|." }
 }
\score { \header { piece = "No. 4" opus = "Play the quarter notes short and crisp, with a strong beat 1 in every bar, and keep the tempo steady: the drums set the pace." } \new Staff { \clef treble \compressMMRests \time 2/2 \key g \major \tempo "March" 2 = 54 \mark \default g'4-.\mf r4 d'4-. r4 | % 1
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
 \bar "|." }
 } }

\bookpart { \header { title = "No. 5" instrument = \markup { Baritone Saxophone — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 5" opus = "Listen for the bass theme coming round again under a different tune each time, and match the length of your notes to the players around you." } \new Staff { \clef treble \compressMMRests \time 4/4 \key d \major \tempo "Andante" 4 = 76 \mark \default d'1--\p | % 1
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
 \bar "|." }
 }
\score { \header { piece = "No. 6" opus = "Keep it light and bouncy: short notes, a steady pulse, and the off-beat notes in the accompaniment placed exactly between the beats." } \new Staff { \clef treble \compressMMRests \time 4/4 \key c \major \tempo "Allegretto" 4 = 104 \mark \default c'2--\mf g'2-- | % 1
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
 \bar "|." }
 } }

\bookpart { \header { title = "No. 7" instrument = \markup { Baritone Saxophone — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 7" opus = "Play very softly and smoothly, as if rocking a baby: no accents, just long, even, gentle sounds that blend into one." } \new Staff { \clef treble \compressMMRests \time 4/4 \key d \major \tempo "Lento" 4 = 54 \mark \default d'1--\pp | % 1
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
 \bar "|." }
 }
\score { \header { piece = "No. 8" opus = "Open with a big, proud brass sound, answer softly in the woodwinds, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef treble \compressMMRests \time 2/2 \key c \major \tempo "Maestoso" 2 = 50 \mark \default c'4\f c'4 c'2 | % 1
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
 \bar "|." }
 } }

\bookpart { \header { title = "No. 9" instrument = \markup { Baritone Saxophone — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 9" opus = "This round moves fast, so keep your notes short and your count exact. Know which bar of the tune you are on, and do not rush your entrance." } \new Staff { \clef treble \compressMMRests \time 2/2 \key g \major \tempo "Allegro" 2 = 58 \mark \default g'1--\mf | % 1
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
 \bar "|." }
 }
\score { \header { piece = "No. 10" opus = "Build from a steady walking bass to the big ending: watch how the tune keeps coming back in a new setting and save your loudest playing for the last phrase." } \new Staff { \clef treble \compressMMRests \time 4/4 \key d \major \tempo "Moderato" 4 = 92 \mark \default d'4--\mf fis'4-- fis'4-- e'4-- | % 1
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
 \bar "|." }
 } }

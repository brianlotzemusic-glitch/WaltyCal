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

\bookpart { \header { title = "No. 1" instrument = \markup { Clarinet in B\flat 1 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Sing every long note with a warm, connected sound, and let the tune pass from the woodwinds to the brass like a conversation." } \new Staff { \clef treble \compressMMRests \time 4/4 \key c \major \tempo "Andante" 4 = 66 \mark \default g'4\p f'4 e'2-- | % 1
  f'2-- a'4 g'4 \breathe | % 2
  f'4 e'4 d'2-- | % 3
  e'2-- g'4 f'4 \breathe | % 4
  g'2-- e'2-- | % 5
  f'2-- a'4 g'4 \breathe | % 6
  g'4 b'4 d''2-- | % 7
  c''1-- | % 8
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
  \mark \default g'4\f f'4 e'2-- | % 17
  f'2-- a'4 g'4 \breathe | % 18
  b'4 a'4 g'2-- | % 19
  a'2-- c''4 b'4 \breathe | % 20
  c''4\< b'4 a'2-- | % 21
  b'2-- d''4 c''4 \breathe | % 22
  a'4 g'4 f'2-- | % 23
  g'1--\! \breathe | % 24
  \break
  \mark \default e''2\mf e''2 | % 25
  e''1 \breathe | % 26
  d''2 d''2 | % 27
  d''1 \breathe | % 28
  e''4\> e''4 e''2 | % 29
  d''4 d''4 d''2 \breathe | % 30
  d''2^\markup { \italic "rit." } d''2 | % 31
  e''1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 2" opus = "A short bass theme repeats four times and every time another layer joins. Keep your own line steady and in balance, and hear the bass underneath everything." } \new Staff { \clef treble \compressMMRests \time 4/4 \key f \major \tempo "Adagio" 4 = 58 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default f''1\mp | % 9
  e''2 \breathe d''4 f''4 | % 10
  f''1 \breathe | % 11
  e''2 g''2 | % 12
  f''1\< \breathe | % 13
  f''2 d''2 | % 14
  d''2 \breathe d''2 | % 15
  e''1\! \breathe | % 16
  \break
  \mark \default f''1\mf | % 17
  e''2 \breathe d''4 f''4 | % 18
  f''1 \breathe | % 19
  e''2 g''2 | % 20
  f''1\< \breathe | % 21
  f''2 d''2 | % 22
  d''2 \breathe d''2 | % 23
  e''1\! \breathe | % 24
  \break
  \mark \default a'4--\f a'2-- a'4-- | % 25
  g'4-- g'2-- \breathe g'4-- | % 26
  a'4-- a'2-- a'4-- | % 27
  a'4-- a'2-- \breathe a'4-- | % 28
  f'4--\> f'2-- f'4-- | % 29
  f'4-- f'2-- \breathe f'4-- | % 30
  g'4--^\markup { \italic "rit." } g'2-- g'4-- | % 31
  a'4--\!\mp a'2-- \breathe a'4-- | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 3" instrument = \markup { Clarinet in B\flat 1 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 3" opus = "The same tune enters again four bars later, so you are always playing a different bar from your neighbours. Count your entrance and listen across the band." } \new Staff { \clef treble \compressMMRests \time 4/4 \key g \major \tempo "Moderato" 4 = 84 \mark \default g'1\mp | % 1
  g'1 | % 2
  g'2 \breathe a'4 fis'4 | % 3
  fis'2 a'2 | % 4
  g'1 \breathe | % 5
  g'1 | % 6
  g'4 a'4 g'4 a'4 | % 7
  a'1 \breathe | % 8
  \break
  \mark \default g'1 | % 9
  g'1 | % 10
  g'2 \breathe a'4 fis'4 | % 11
  fis'2 a'2 | % 12
  g'1\< \breathe | % 13
  g'1 | % 14
  g'4 a'4 g'4 a'4 | % 15
  a'1\! | % 16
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
  \mark \default d'4--\f d'2-- d'4-- | % 25
  e'4-- e'2-- e'4-- | % 26
  e'4-- e'2-- \breathe e'4-- | % 27
  a'4-- a'2-- a'4-- | % 28
  g'4--\> g'2-- g'4-- \breathe | % 29
  e'4-- e'2-- e'4-- | % 30
  d'4--^\markup { \italic "rit." } d'2-- d'4-- | % 31
  d'4--\!\mp d'2-- \breathe d'4-- | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 4" opus = "Play the quarter notes short and crisp, with a strong beat 1 in every bar, and keep the tempo steady: the drums set the pace." } \new Staff { \clef treble \compressMMRests \time 2/2 \key c \major \tempo "March" 2 = 54 \mark \default e'4-.\mf f'4-. g'2 | % 1
  g'4-. f'4-. e'2 | % 2
  g'4-. a'4-. b'2 \breathe | % 3
  b'4-. a'4-. g'2 | % 4
  e'2 g'2 | % 5
  g'4-. f'4-. e'2 \breathe | % 6
  g'4-. b'4-. d''2 | % 7
  c''1 | % 8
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
  \mark \default e'4-.\f f'4-. g'2 | % 17
  g'4-. f'4-. e'2 | % 18
  g'4-. a'4-. b'2 \breathe | % 19
  b'4-. a'4-. g'2 | % 20
  a'4-.\< b'4-. c''2 | % 21
  c''4-. b'4-. a'2 \breathe | % 22
  a'4-. g'4-. f'2 | % 23
  g'1\! | % 24
  \break
  \mark \default r4 e''4-.\ff r4 e''4-. | % 25
  r4 e''4-. r4 e''4-. | % 26
  r4 f''4-. r4 f''4-. | % 27
  r4 f''4-. r4 f''4-. | % 28
  r4 f''4-.\> r4 f''4-. | % 29
  r4 d''4-. r4 d''4-. | % 30
  r4 d''4-.^\markup { \italic "rit." } r4 d''4-. | % 31
  r4 e''4-.\!\mp r4 e''4-. | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 5" instrument = \markup { Clarinet in B\flat 1 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 5" opus = "Listen for the bass theme coming round again under a different tune each time, and match the length of your notes to the players around you." } \new Staff { \clef treble \compressMMRests \time 4/4 \key g \major \tempo "Andante" 4 = 76 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g'2\mp e'2 | % 9
  fis'2 g'2 \breathe | % 10
  g'1 | % 11
  fis'2 a'2 \breathe | % 12
  g'1\< | % 13
  g'1 \breathe | % 14
  g'1 | % 15
  a'1\! \breathe | % 16
  \break
  \mark \default g'2\f e'2 | % 17
  fis'2 g'2 \breathe | % 18
  g'1 | % 19
  fis'2 a'2 \breathe | % 20
  g'1\< | % 21
  g'1 \breathe | % 22
  g'1 | % 23
  a'1\! \breathe | % 24
  \break
  \mark \default g'4--\mf g'2-- g'4-- | % 25
  a'4-- a'2-- a'4-- \breathe | % 26
  g'4-- g'2-- g'4-- | % 27
  fis'4-- fis'2-- fis'4-- \breathe | % 28
  e'4--\> e'2-- e'4-- | % 29
  d'4-- d'2-- d'4-- \breathe | % 30
  d'4--^\markup { \italic "rit." } d'2-- d'4-- | % 31
  d'4--\!\mp d'2-- d'4-- | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 6" opus = "Keep it light and bouncy: short notes, a steady pulse, and the off-beat notes in the accompaniment placed exactly between the beats." } \new Staff { \clef treble \compressMMRests \time 4/4 \key f \major \tempo "Allegretto" 4 = 104 \mark \default a'4-.\mf c''4-. a'2 | % 1
  f'4-. f'4-. a'2 | % 2
  g'4-. bes'4-. g'2 \breathe | % 3
  e'4-. e'4-. g'2 | % 4
  a'2 a'2 | % 5
  f'4-. f'4-. a'2 \breathe | % 6
  c''4-. bes'4-. g'2 | % 7
  f'1 | % 8
  \break
  \mark \default a'4-.\mp f'4-. a'2 \breathe | % 9
  c''4-. c''4-. a'2 | % 10
  g'4-. e'4-. g'2 | % 11
  bes'4-. bes'4-. g'2 \breathe | % 12
  a'4-.\< c''4-. a'2 | % 13
  bes'4-. d''4-. bes'2 | % 14
  a'4-. bes'4-. bes'2 \breathe | % 15
  c''1\! | % 16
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
  \mark \default a'2\f c''2 | % 25
  a'1 | % 26
  g'2 bes'2 \breathe | % 27
  g'1 | % 28
  d''4-.\> d''4-. c''2 | % 29
  bes'4-. a'4-. g'2 \breathe | % 30
  c''2^\markup { \italic "rit." } g'2 | % 31
  f'1\!\mp | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 7" instrument = \markup { Clarinet in B\flat 1 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 7" opus = "Play very softly and smoothly, as if rocking a baby: no accents, just long, even, gentle sounds that blend into one." } \new Staff { \clef treble \compressMMRests \time 4/4 \key g \major \tempo "Lento" 4 = 54 \mark \default b'2--\pp g'4 a'4 | % 1
  b'1-- \breathe | % 2
  d''2-- b'4 c''4 | % 3
  d''1-- \breathe | % 4
  b'4 b'4 g'4 a'4 | % 5
  b'1-- \breathe | % 6
  d''2-- c''4 a'4 | % 7
  g'1-- | % 8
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
  \mark \default b'2--\mp g'4 a'4 | % 17
  b'1-- \breathe | % 18
  d''2-- b'4 c''4 | % 19
  d''1-- \breathe | % 20
  e''2--\< c''4 d''4 | % 21
  e''1-- \breathe | % 22
  e'2-- a'4 c''4 | % 23
  d''1--\! \breathe | % 24
  \break
  \mark \default d''2--\p d''2-- | % 25
  e''2-- \breathe e''2-- | % 26
  e''2-- e''2-- \breathe | % 27
  d''2-- d''2-- | % 28
  e''2--\> \breathe e''2-- | % 29
  e''2-- e''2-- \breathe | % 30
  d''2--^\markup { \italic "rit." } d''2-- | % 31
  d''2--\!\mp \breathe d''2-- | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 8" opus = "Open with a big, proud brass sound, answer softly in the woodwinds, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef treble \compressMMRests \time 2/2 \key f \major \tempo "Maestoso" 2 = 50 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default a'4->\mp g'4 f'2 | % 9
  a'1-> | % 10
  g'4-> f'4 e'2 \breathe | % 11
  g'1-> | % 12
  a'4->\< bes'4 c''2 | % 13
  bes'4-> c''4 d''2 \breathe | % 14
  d''4-> c''4 bes'2 | % 15
  c''1->\! | % 16
  \break
  \mark \default a'4->\f bes'4 c''2 \breathe | % 17
  a'1-> | % 18
  c''4-> d''4 e''2 | % 19
  c''1-> \breathe | % 20
  d''4->\< e''4 f''2 | % 21
  d''1-> | % 22
  d''4-> c''4 bes'2 \breathe | % 23
  c''1->\! | % 24
  \break
  \mark \default r4 a'4-.\ff r4 a'4-. | % 25
  r4 a'4-. r4 a'4-. | % 26
  r4 g'4-. r4 g'4-. | % 27
  r4 f'4-. r4 f'4-. | % 28
  r4 f'4-.\> r4 f'4-. | % 29
  r4 g'4-. r4 g'4-. | % 30
  r4 g'4-.^\markup { \italic "rit." } r4 g'4-. | % 31
  r4 a'4-.\!\mp r4 a'4-. | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 9" instrument = \markup { Clarinet in B\flat 1 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 9" opus = "This round moves fast, so keep your notes short and your count exact. Know which bar of the tune you are on, and do not rush your entrance." } \new Staff { \clef treble \compressMMRests \time 2/2 \key c \major \tempo "Allegro" 2 = 58 \mark \default g'4\mf f'4 g'2 | % 1
  g'2 f'2 | % 2
  f'2 e'4 f'4 \breathe | % 3
  g'2 a'2 | % 4
  g'1 | % 5
  g'1 \breathe | % 6
  a'2 g'2 | % 7
  g'1 | % 8
  \break
  \mark \default g'4 f'4 g'2 \breathe | % 9
  g'2 f'2 | % 10
  f'2 e'4 f'4 | % 11
  g'2 a'2 \breathe | % 12
  g'1\< | % 13
  g'1 | % 14
  a'2 g'2 \breathe | % 15
  g'1\! | % 16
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
  \mark \default e''4--\ff e''2-- e''4-- | % 25
  d''4-- d''2-- d''4-- | % 26
  f''4-- f''2-- f''4-- \breathe | % 27
  d''4-- d''2-- d''4-- | % 28
  e''4--\> e''2-- e''4-- | % 29
  f''4-- f''2-- f''4-- \breathe | % 30
  d''4--^\markup { \italic "rit." } d''2-- d''4-- | % 31
  e''4--\!\mp e''2-- e''4-- | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 10" opus = "Build from a steady walking bass to the big ending: watch how the tune keeps coming back in a new setting and save your loudest playing for the last phrase." } \new Staff { \clef treble \compressMMRests \time 4/4 \key g \major \tempo "Moderato" 4 = 92 \mark \default g'4->\mf fis'4 g'2 | % 1
  b'1-> | % 2
  fis'4-> e'4 fis'2 \breathe | % 3
  a'1-> | % 4
  g'2-> g'2 | % 5
  b'1-> \breathe | % 6
  d''4-> c''4 a'2 | % 7
  g'1-> | % 8
  \break
  \mark \default g'4->\mp a'4 g'2 \breathe | % 9
  e'1-> | % 10
  fis'4-> g'4 fis'2 | % 11
  d'1-> \breathe | % 12
  g'4->\< fis'4 g'2 | % 13
  a'4-> g'4 a'2 | % 14
  b'4-> c''4 c''2 \breathe | % 15
  a'1->\! | % 16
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
  \mark \default d''2\ff d''2 | % 25
  e''1 | % 26
  d''2 \breathe d''2 | % 27
  d''1 | % 28
  e''4\> e''4 e''2 \breathe | % 29
  e''4 e''4 e''2 | % 30
  d''2^\markup { \italic "rit." } d''2 | % 31
  d''1\!\mp | % 32
 \bar "|." }
 } }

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

\bookpart { \header { title = "No. 1" instrument = \markup { Flute 1 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Sing every long note with a warm, connected sound, and let the tune pass from the woodwinds to the brass like a conversation." } \new Staff { \clef treble \compressMMRests \time 4/4 \key bes \major \tempo "Andante" 4 = 66 \mark \default f'4\p ees'4 d'2-- | % 1
  ees'2-- g'4 f'4 \breathe | % 2
  ees'4 d'4 c'2-- | % 3
  d'2-- f'4 ees'4 \breathe | % 4
  f'2-- d'2-- | % 5
  ees'2-- g'4 f'4 \breathe | % 6
  f'4 a'4 c''2-- | % 7
  bes'1-- | % 8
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
  \mark \default f'4\f ees'4 d'2-- | % 17
  ees'2-- g'4 f'4 \breathe | % 18
  a'4 g'4 f'2-- | % 19
  g'2-- bes'4 a'4 \breathe | % 20
  bes'4\< a'4 g'2-- | % 21
  a'2-- c''4 bes'4 \breathe | % 22
  g'4 f'4 ees'2-- | % 23
  f'1--\! \breathe | % 24
  \break
  \mark \default d''2\mf d''2 | % 25
  d''1 \breathe | % 26
  c''2 c''2 | % 27
  c''1 \breathe | % 28
  d''4\> d''4 d''2 | % 29
  c''4 c''4 c''2 \breathe | % 30
  c''2^\markup { \italic "rit." } c''2 | % 31
  d''1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 2" opus = "A short bass theme repeats four times and every time another layer joins. Keep your own line steady and in balance, and hear the bass underneath everything." } \new Staff { \clef treble \compressMMRests \time 4/4 \key ees \major \tempo "Adagio" 4 = 58 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default ees''1\mp | % 9
  d''2 \breathe c''4 ees''4 | % 10
  ees''1 \breathe | % 11
  d''2 f''2 | % 12
  ees''1\< \breathe | % 13
  ees''2 c''2 | % 14
  c''2 \breathe c''2 | % 15
  d''1\! \breathe | % 16
  \break
  \mark \default ees''1\mf | % 17
  d''2 \breathe c''4 ees''4 | % 18
  ees''1 \breathe | % 19
  d''2 f''2 | % 20
  ees''1\< \breathe | % 21
  ees''2 c''2 | % 22
  c''2 \breathe c''2 | % 23
  d''1\! \breathe | % 24
  \break
  \mark \default g''4--\f g''2-- g''4-- | % 25
  f''4-- f''2-- \breathe f''4-- | % 26
  g''4-- g''2-- g''4-- | % 27
  g''4-- g''2-- \breathe g''4-- | % 28
  ees''4--\> ees''2-- ees''4-- | % 29
  ees''4-- ees''2-- \breathe ees''4-- | % 30
  f''4--^\markup { \italic "rit." } f''2-- f''4-- | % 31
  g''4--\!\mp g''2-- \breathe g''4-- | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 3" instrument = \markup { Flute 1 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 3" opus = "The same tune enters again four bars later, so you are always playing a different bar from your neighbours. Count your entrance and listen across the band." } \new Staff { \clef treble \compressMMRests \time 4/4 \key f \major \tempo "Moderato" 4 = 84 \mark \default f''1\mp | % 1
  f''1 | % 2
  f''2 \breathe g''4 e''4 | % 3
  e''2 g''2 | % 4
  f''1 \breathe | % 5
  f''1 | % 6
  f''4 g''4 f''4 g''4 | % 7
  g''1 \breathe | % 8
  \break
  \mark \default f''1 | % 9
  f''1 | % 10
  f''2 \breathe g''4 e''4 | % 11
  e''2 g''2 | % 12
  f''1\< \breathe | % 13
  f''1 | % 14
  f''4 g''4 f''4 g''4 | % 15
  g''1\! | % 16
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
  \mark \default c''4--\f c''2-- c''4-- | % 25
  d''4-- d''2-- d''4-- | % 26
  d''4-- d''2-- \breathe d''4-- | % 27
  g''4-- g''2-- g''4-- | % 28
  f''4--\> f''2-- f''4-- \breathe | % 29
  d''4-- d''2-- d''4-- | % 30
  c''4--^\markup { \italic "rit." } c''2-- c''4-- | % 31
  c''4--\!\mp c''2-- \breathe c''4-- | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 4" opus = "Play the quarter notes short and crisp, with a strong beat 1 in every bar, and keep the tempo steady: the drums set the pace." } \new Staff { \clef treble \compressMMRests \time 2/2 \key bes \major \tempo "March" 2 = 54 \mark \default d'4-.\mf ees'4-. f'2 | % 1
  f'4-. ees'4-. d'2 | % 2
  f'4-. g'4-. a'2 \breathe | % 3
  a'4-. g'4-. f'2 | % 4
  d'2 f'2 | % 5
  f'4-. ees'4-. d'2 \breathe | % 6
  f'4-. a'4-. c''2 | % 7
  bes'1 | % 8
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
  \mark \default d'4-.\f ees'4-. f'2 | % 17
  f'4-. ees'4-. d'2 | % 18
  f'4-. g'4-. a'2 \breathe | % 19
  a'4-. g'4-. f'2 | % 20
  g'4-.\< a'4-. bes'2 | % 21
  bes'4-. a'4-. g'2 \breathe | % 22
  g'4-. f'4-. ees'2 | % 23
  f'1\! | % 24
  \break
  \mark \default r4 d''4-.\ff r4 d''4-. | % 25
  r4 d''4-. r4 d''4-. | % 26
  r4 ees''4-. r4 ees''4-. | % 27
  r4 ees''4-. r4 ees''4-. | % 28
  r4 ees''4-.\> r4 ees''4-. | % 29
  r4 c''4-. r4 c''4-. | % 30
  r4 c''4-.^\markup { \italic "rit." } r4 c''4-. | % 31
  r4 d''4-.\!\mp r4 d''4-. | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 5" instrument = \markup { Flute 1 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 5" opus = "Listen for the bass theme coming round again under a different tune each time, and match the length of your notes to the players around you." } \new Staff { \clef treble \compressMMRests \time 4/4 \key f \major \tempo "Andante" 4 = 76 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default f''2\mp d''2 | % 9
  e''2 f''2 \breathe | % 10
  f''1 | % 11
  e''2 g''2 \breathe | % 12
  f''1\< | % 13
  f''1 \breathe | % 14
  f''1 | % 15
  g''1\! \breathe | % 16
  \break
  \mark \default f''2\f d''2 | % 17
  e''2 f''2 \breathe | % 18
  f''1 | % 19
  e''2 g''2 \breathe | % 20
  f''1\< | % 21
  f''1 \breathe | % 22
  f''1 | % 23
  g''1\! \breathe | % 24
  \break
  \mark \default f''4--\mf f''2-- f''4-- | % 25
  g''4-- g''2-- g''4-- \breathe | % 26
  f''4-- f''2-- f''4-- | % 27
  e''4-- e''2-- e''4-- \breathe | % 28
  d''4--\> d''2-- d''4-- | % 29
  c''4-- c''2-- c''4-- \breathe | % 30
  c''4--^\markup { \italic "rit." } c''2-- c''4-- | % 31
  c''4--\!\mp c''2-- c''4-- | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 6" opus = "Keep it light and bouncy: short notes, a steady pulse, and the off-beat notes in the accompaniment placed exactly between the beats." } \new Staff { \clef treble \compressMMRests \time 4/4 \key ees \major \tempo "Allegretto" 4 = 104 \mark \default g'4-.\mf bes'4-. g'2 | % 1
  ees'4-. ees'4-. g'2 | % 2
  f'4-. aes'4-. f'2 \breathe | % 3
  d'4-. d'4-. f'2 | % 4
  g'2 g'2 | % 5
  ees'4-. ees'4-. g'2 \breathe | % 6
  bes'4-. aes'4-. f'2 | % 7
  ees'1 | % 8
  \break
  \mark \default g'4-.\mp ees'4-. g'2 \breathe | % 9
  bes'4-. bes'4-. g'2 | % 10
  f'4-. d'4-. f'2 | % 11
  aes'4-. aes'4-. f'2 \breathe | % 12
  g'4-.\< bes'4-. g'2 | % 13
  aes'4-. c''4-. aes'2 | % 14
  g'4-. aes'4-. aes'2 \breathe | % 15
  bes'1\! | % 16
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
  \mark \default g'2\f bes'2 | % 25
  g'1 | % 26
  f'2 aes'2 \breathe | % 27
  f'1 | % 28
  c''4-.\> c''4-. bes'2 | % 29
  aes'4-. g'4-. f'2 \breathe | % 30
  bes'2^\markup { \italic "rit." } f'2 | % 31
  ees'1\!\mp | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 7" instrument = \markup { Flute 1 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 7" opus = "Play very softly and smoothly, as if rocking a baby: no accents, just long, even, gentle sounds that blend into one." } \new Staff { \clef treble \compressMMRests \time 4/4 \key f \major \tempo "Lento" 4 = 54 \mark \default a'2--\pp f'4 g'4 | % 1
  a'1-- \breathe | % 2
  c''2-- a'4 bes'4 | % 3
  c''1-- \breathe | % 4
  a'4 a'4 f'4 g'4 | % 5
  a'1-- \breathe | % 6
  c''2-- bes'4 g'4 | % 7
  f'1-- | % 8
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
  \mark \default a'2--\mp f'4 g'4 | % 17
  a'1-- \breathe | % 18
  c''2-- a'4 bes'4 | % 19
  c''1-- \breathe | % 20
  d''2--\< bes'4 c''4 | % 21
  d''1-- \breathe | % 22
  d'2-- g'4 bes'4 | % 23
  c''1--\! \breathe | % 24
  \break
  \mark \default c''2--\p c''2-- | % 25
  d''2-- \breathe d''2-- | % 26
  d''2-- d''2-- \breathe | % 27
  c''2-- c''2-- | % 28
  d''2--\> \breathe d''2-- | % 29
  d''2-- d''2-- \breathe | % 30
  c''2--^\markup { \italic "rit." } c''2-- | % 31
  c''2--\!\mp \breathe c''2-- | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 8" opus = "Open with a big, proud brass sound, answer softly in the woodwinds, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef treble \compressMMRests \time 2/2 \key ees \major \tempo "Maestoso" 2 = 50 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default g'4->\mp f'4 ees'2 | % 9
  g'1-> | % 10
  f'4-> ees'4 d'2 \breathe | % 11
  f'1-> | % 12
  g'4->\< aes'4 bes'2 | % 13
  aes'4-> bes'4 c''2 \breathe | % 14
  c''4-> bes'4 aes'2 | % 15
  bes'1->\! | % 16
  \break
  \mark \default g'4->\f aes'4 bes'2 \breathe | % 17
  g'1-> | % 18
  bes'4-> c''4 d''2 | % 19
  bes'1-> \breathe | % 20
  c''4->\< d''4 ees''2 | % 21
  c''1-> | % 22
  c''4-> bes'4 aes'2 \breathe | % 23
  bes'1->\! | % 24
  \break
  \mark \default r4 g''4-.\ff r4 g''4-. | % 25
  r4 g''4-. r4 g''4-. | % 26
  r4 f''4-. r4 f''4-. | % 27
  r4 ees''4-. r4 ees''4-. | % 28
  r4 ees''4-.\> r4 ees''4-. | % 29
  r4 f''4-. r4 f''4-. | % 30
  r4 f''4-.^\markup { \italic "rit." } r4 f''4-. | % 31
  r4 g''4-.\!\mp r4 g''4-. | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 9" instrument = \markup { Flute 1 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 9" opus = "This round moves fast, so keep your notes short and your count exact. Know which bar of the tune you are on, and do not rush your entrance." } \new Staff { \clef treble \compressMMRests \time 2/2 \key bes \major \tempo "Allegro" 2 = 58 \mark \default f''4\mf ees''4 f''2 | % 1
  f''2 ees''2 | % 2
  ees''2 d''4 ees''4 \breathe | % 3
  f''2 g''2 | % 4
  f''1 | % 5
  f''1 \breathe | % 6
  g''2 f''2 | % 7
  f''1 | % 8
  \break
  \mark \default f''4 ees''4 f''2 \breathe | % 9
  f''2 ees''2 | % 10
  ees''2 d''4 ees''4 | % 11
  f''2 g''2 \breathe | % 12
  f''1\< | % 13
  f''1 | % 14
  g''2 f''2 \breathe | % 15
  f''1\! | % 16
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
  \mark \default d''4--\ff d''2-- d''4-- | % 25
  c''4-- c''2-- c''4-- | % 26
  ees''4-- ees''2-- ees''4-- \breathe | % 27
  c''4-- c''2-- c''4-- | % 28
  d''4--\> d''2-- d''4-- | % 29
  ees''4-- ees''2-- ees''4-- \breathe | % 30
  c''4--^\markup { \italic "rit." } c''2-- c''4-- | % 31
  d''4--\!\mp d''2-- d''4-- | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 10" opus = "Build from a steady walking bass to the big ending: watch how the tune keeps coming back in a new setting and save your loudest playing for the last phrase." } \new Staff { \clef treble \compressMMRests \time 4/4 \key f \major \tempo "Moderato" 4 = 92 \mark \default f'4->\mf e'4 f'2 | % 1
  a'1-> | % 2
  e'4-> d'4 e'2 \breathe | % 3
  g'1-> | % 4
  f'2-> f'2 | % 5
  a'1-> \breathe | % 6
  c''4-> bes'4 g'2 | % 7
  f'1-> | % 8
  \break
  \mark \default f'4->\mp g'4 f'2 \breathe | % 9
  d'1-> | % 10
  e'4-> f'4 e'2 | % 11
  c'1-> \breathe | % 12
  f'4->\< e'4 f'2 | % 13
  g'4-> f'4 g'2 | % 14
  a'4-> bes'4 bes'2 \breathe | % 15
  g'1->\! | % 16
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
  \mark \default c''2\ff c''2 | % 25
  d''1 | % 26
  c''2 \breathe c''2 | % 27
  c''1 | % 28
  d''4\> d''4 d''2 \breathe | % 29
  d''4 d''4 d''2 | % 30
  c''2^\markup { \italic "rit." } c''2 | % 31
  c''1\!\mp | % 32
 \bar "|." }
 } }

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

\bookpart {  \header { title = "No. 1" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Sing every long note with a warm, connected sound, and let the tune pass from the woodwinds to the brass like a conversation." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Andante" 4 = 66 \mark \default f'4\p ees'4 d'2-- | % 1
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
 \bar "|." } }
 }
\score { \header { piece = "No. 2" opus = "A short bass theme repeats four times and every time another layer joins. Keep your own line steady and in balance, and hear the bass underneath everything." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Adagio" 4 = 58 \mark \default R1*4/4 | % 1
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
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 3" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 3" opus = "The same tune enters again four bars later, so you are always playing a different bar from your neighbours. Count your entrance and listen across the band." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Moderato" 4 = 84 \mark \default f''1\mp | % 1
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
 \bar "|." } }
 }
\score { \header { piece = "No. 4" opus = "Play the quarter notes short and crisp, with a strong beat 1 in every bar, and keep the tempo steady: the drums set the pace." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key bes \major \tempo "March" 2 = 54 \mark \default d'4-.\mf ees'4-. f'2 | % 1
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
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 5" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 5" opus = "Listen for the bass theme coming round again under a different tune each time, and match the length of your notes to the players around you." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Andante" 4 = 76 \mark \default R1*4/4 | % 1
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
 \bar "|." } }
 }
\score { \header { piece = "No. 6" opus = "Keep it light and bouncy: short notes, a steady pulse, and the off-beat notes in the accompaniment placed exactly between the beats." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Allegretto" 4 = 104 \mark \default g'4-.\mf bes'4-. g'2 | % 1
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
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 7" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 7" opus = "Play very softly and smoothly, as if rocking a baby: no accents, just long, even, gentle sounds that blend into one." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Lento" 4 = 54 \mark \default a'2--\pp f'4 g'4 | % 1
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
 \bar "|." } }
 }
\score { \header { piece = "No. 8" opus = "Open with a big, proud brass sound, answer softly in the woodwinds, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key ees \major \tempo "Maestoso" 2 = 50 \mark \default R1*2/2 | % 1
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
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 9" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 9" opus = "This round moves fast, so keep your notes short and your count exact. Know which bar of the tune you are on, and do not rush your entrance." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key bes \major \tempo "Allegro" 2 = 58 \mark \default f''4\mf ees''4 f''2 | % 1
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
 \bar "|." } }
 }
\score { \header { piece = "No. 10" opus = "Build from a steady walking bass to the big ending: watch how the tune keeps coming back in a new setting and save your loudest playing for the last phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Moderato" 4 = 92 \mark \default f'4->\mf e'4 f'2 | % 1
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
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 11" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 11" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  This piece uses dotted half notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \minor \tempo "Moderato" 4 = 64 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 ees''4-.\mp r4 ees''4-. | % 9
  r4 ees''4-. r4 ees''4-. | % 10
  r4 d''4-. r4 d''4-. | % 11
  r4 d''4-. r4 d''4-. | % 12
  r4 ees''4-.\< r4 ees''4-. | % 13
  r4 ees''4-. r4 ees''4-. | % 14
  r4 f''4-. r4 f''4-. | % 15
  r4 d''4-.\! r4 d''4-. | % 16
  \break
  \mark \default g'2--\f b'4 g'4 | % 17
  b'4 c''4 b'4 g'4 \breathe | % 18
  b'2-- d''4 b'4 | % 19
  d''4 ees''4 d''4 b'4 \breathe | % 20
  c'2--\< ees'4 c'4 | % 21
  ees'4 f'4 ees'4 c'4 \breathe | % 22
  aes'2-- g'4 f'4 | % 23
  g'1--\! \breathe | % 24
  \break
  \mark \default ees''1\mf | % 25
  ees''2 ees''2 \breathe | % 26
  c''1 | % 27
  c''2 c''2 \breathe | % 28
  c''2\> c''4 c''4 | % 29
  c''2 c''4 c''4 \breathe | % 30
  d''2.^\markup { \italic "rit." } d''4 | % 31
  ees''1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 12" opus = "Feel one big beat to the bar: a light first beat, then two soft ones." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key ees \major \tempo "Waltz" 4 = 116 \mark \default g''4\mp f''4 ees''8 d''8 | % 1
  f''4 g''2 | % 2
  aes''4 g''4 f''8 ees''8 | % 3
  g''4 aes''2 \breathe | % 4
  g''2 ees''8 d''8 | % 5
  f''4 g''2 | % 6
  bes''4 aes''4 g''8 f''8 | % 7
  ees''2. \breathe | % 8
  \break
  \mark \default g'4\mf aes'4 bes'8 c''8 | % 9
  aes'4 g'2 | % 10
  f'4 g'4 aes'8 bes'8 | % 11
  g'4 f'2 \breathe | % 12
  g'4\< f'4 ees'8 d'8 | % 13
  aes'4 g'4 f'8 ees'8 | % 14
  c''4 bes'4 bes'8 aes'8 | % 15
  bes'2.\! | % 16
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
  \mark \default f'4 ees'4 d'8 c'8 | % 25
  ees'4 f'2 | % 26
  g'4 f'4 ees'8 d'8 | % 27
  f'4 g'2 \breathe | % 28
  c''4\> c''4 bes'8 bes'8 | % 29
  aes'4 g'4 g'8 f'8 | % 30
  bes'2^\markup { \italic "rit." } f'4 | % 31
  ees'2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 13" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 13" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses dotted half notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \minor \tempo "Andante" 4 = 74 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default c'1\mp | % 9
  c'4 c'4 c'4 c'4 \breathe | % 10
  c'2 d'2 | % 11
  d'2 d'4 ees'4 \breathe | % 12
  ees'1\< | % 13
  ees'2 d'4 c'4 \breathe | % 14
  c'4 ees'4 g'4 bes'4 | % 15
  b'2\! d''2 \breathe | % 16
  \break
  \mark \default c'1\mf | % 17
  c'4 c'4 c'4 c'4 \breathe | % 18
  c'2 d'2 | % 19
  d'2 d'4 ees'4 \breathe | % 20
  ees'1\< | % 21
  ees'2 d'4 c'4 \breathe | % 22
  c'4 ees'4 g'4 bes'4 | % 23
  b'2\! d''2 \breathe | % 24
  \break
  \mark \default ees''4--\f ees''2-- ees''4-- | % 25
  ees''4-- ees''2-- ees''4-- \breathe | % 26
  f''4-- f''2-- f''4-- | % 27
  d''4-- d''2-- d''4-- \breathe | % 28
  ees''4--\> ees''2-- ees''4-- | % 29
  ees''4-- ees''2-- ees''4-- \breathe | % 30
  g''4--^\markup { \italic "rit." } g''2-- g''4-- | % 31
  g''4--\!\mp g''2-- g''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 14" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Vivace" 4 = 108 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g'4-.\mp aes'4-. bes'4-. g'4-. | % 9
  ees'2 ees'4-. g'4-. | % 10
  f'4-. g'4-. aes'4-. f'4-. \breathe | % 11
  d'2 d'4-. f'4-. | % 12
  g'4-.\< f'4-. ees'4-. g'4-. | % 13
  aes'4-. g'4-. f'4-. aes'4-. \breathe | % 14
  c''4-. bes'4-. bes'4-. aes'4-. | % 15
  bes'1\! | % 16
  \break
  \mark \default g'4-.\mf f'4-. ees'4-. g'4-. \breathe | % 17
  bes'2 bes'4-. g'4-. | % 18
  bes'4-. aes'4-. g'4-. bes'4-. | % 19
  d''2 d''4-. bes'4-. \breathe | % 20
  c''4-.\< bes'4-. aes'4-. c''4-. | % 21
  ees''2 ees''4-. c''4-. | % 22
  c''4-. bes'4-. bes'4-. aes'4-. \breathe | % 23
  bes'1\! | % 24
  \break
  \mark \default g''1--\f | % 25
  g''1-- \breathe | % 26
  f''1-- | % 27
  f''1-- | % 28
  g''1--\> \breathe | % 29
  f''1-- | % 30
  f''1--^\markup { \italic "rit." } | % 31
  ees''1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 15" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 15" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted half notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \minor \tempo "Moderato" 4 = 82 \mark \default g'2\mp f'4-. aes'4-. | % 1
  aes'8-. bes'8-. d''8-. ees''8-. d''2 | % 2
  c''2. \breathe bes'4-. | % 3
  b'2. aes'4-. | % 4
  g'4-. aes'4-. bes'2 \breathe | % 5
  aes'2 c''2 | % 6
  c''4-. ees''8-. c''8-. aes'4-. g'4-. | % 7
  g'4-. aes'8-. c''8-. aes'4-. g'4-. \breathe | % 8
  \break
  \mark \default g'2 f'4-. aes'4-. | % 9
  aes'8-. bes'8-. d''8-. ees''8-. d''2 | % 10
  c''2. \breathe bes'4-. | % 11
  b'2. aes'4-. | % 12
  g'4-.\< aes'4-. bes'2 \breathe | % 13
  aes'2 c''2 | % 14
  c''4-. ees''8-. c''8-. aes'4-. g'4-. | % 15
  g'4-.\! aes'8-. c''8-. aes'4-. g'4-. | % 16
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
  \mark \default ees''4--\f ees''2-- ees''4-- | % 25
  ees''4-- ees''2-- ees''4-- | % 26
  f''4-- f''2-- \breathe f''4-- | % 27
  d''4-- d''2-- d''4-- | % 28
  c''4--\> c''2-- c''4-- \breathe | % 29
  c''4-- c''2-- c''4-- | % 30
  g''4--^\markup { \italic "rit." } g''2-- g''4-- | % 31
  g''4--\!\mp g''2-- \breathe g''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 16" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Andante" 4 = 92 \mark \default bes'2\mf bes'2 | % 1
  c''4 d''4 ees''4 d''8 bes'8 | % 2
  aes'2 \breathe aes'2 | % 3
  bes'4 c''4 d''4 c''8 aes'8 | % 4
  bes'4 bes'4 bes'2 \breathe | % 5
  c''4 d''4 ees''4 d''8 bes'8 | % 6
  bes'2 f'2 | % 7
  ees'1 | % 8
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
  \mark \default bes'2 bes'2 | % 17
  c''4 d''4 ees''4 d''8 bes'8 | % 18
  d'2 \breathe d'2 | % 19
  ees'4 f'4 g'4 f'8 d'8 | % 20
  f'2\< f'2 \breathe | % 21
  g'4 aes'4 bes'4 aes'8 f'8 | % 22
  c''2 aes'2 | % 23
  bes'1\! \breathe | % 24
  \break
  \mark \default ees''2--\f ees''2-- | % 25
  ees''2-- ees''2-- | % 26
  c''2-- \breathe c''2-- | % 27
  c''2-- c''2-- | % 28
  c''2--\> c''2-- \breathe | % 29
  c''2-- c''2-- | % 30
  d''2--^\markup { \italic "rit." } d''2-- | % 31
  ees''2--\!\mp \breathe ees''2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 17" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 17" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  This piece uses dotted half notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \minor \tempo "Moderato" 4 = 66 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 ees''4-.\mp r4 ees''4-. | % 9
  r4 f''4-. r4 f''4-. | % 10
  r4 d''4-. r4 d''4-. | % 11
  r4 d''4-. r4 d''4-. | % 12
  r4 c''4-.\< r4 c''4-. | % 13
  r4 c''4-. r4 c''4-. | % 14
  r4 c''4-. r4 c''4-. | % 15
  r4 g''4-.\! r4 g''4-. | % 16
  \break
  \mark \default ees'2--\f g'2-- | % 17
  g'4 bes'4 g'2-- \breathe | % 18
  g'2-- bes'2-- | % 19
  bes'4 d''4 bes'2-- \breathe | % 20
  aes'2--\< c''2-- | % 21
  c''4 ees''4 c''2-- \breathe | % 22
  aes'2-- f'2-- | % 23
  g'1--\! \breathe | % 24
  \break
  \mark \default ees''1\mf | % 25
  ees''1 \breathe | % 26
  f''1 | % 27
  f''1 \breathe | % 28
  ees''2\> ees''2 | % 29
  d''2 d''2 \breathe | % 30
  d''2.^\markup { \italic "rit." } d''4 | % 31
  ees''1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 18" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key ees \major \tempo "Adagio" 4 = 64 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default ees''4\mp d''4 c''4 | % 9
  c''4 d''4 ees''4 | % 10
  ees''2. \breathe | % 11
  d''4 ees''4 g''4 | % 12
  g''4\< g''2 | % 13
  g''2. \breathe | % 14
  ees''4 f''4 d''4 | % 15
  d''4\! c''4 c''4 | % 16
  \break
  \mark \default ees''4\mf d''4 c''4 \breathe | % 17
  c''4 d''4 ees''4 | % 18
  ees''2. | % 19
  d''4 ees''4 g''4 \breathe | % 20
  g''4\< g''2 | % 21
  g''2. | % 22
  ees''4 f''4 d''4 \breathe | % 23
  d''4\! c''4 c''4 | % 24
  \break
  \mark \default ees''2.--\f | % 25
  c''2.-- \breathe | % 26
  c''2.-- | % 27
  f''2.-- | % 28
  ees''2.--\> \breathe | % 29
  ees''2.-- | % 30
  d''2.--^\markup { \italic "rit." } | % 31
  ees''2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 19" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 19" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted half notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \minor \tempo "Allegro" 4 = 80 \mark \default g'2.\mp f'4-. | % 1
  f'4-. g'4-. f'4-. g'4-. \breathe | % 2
  f'4-. g'4-. bes'4-. g'4-. | % 3
  g'2. f'4-. \breathe | % 4
  g'2 bes'2 | % 5
  c''8-. bes'8-. aes'8-. g'8-. bes'2 \breathe | % 6
  bes'2. d''4-. | % 7
  d''2 c''8-. ees''8-. d''4-. \breathe | % 8
  \break
  \mark \default g'2. f'4-. | % 9
  f'4-. g'4-. f'4-. g'4-. \breathe | % 10
  f'4-. g'4-. bes'4-. g'4-. | % 11
  g'2. f'4-. \breathe | % 12
  g'2\< bes'2 | % 13
  c''8-. bes'8-. aes'8-. g'8-. bes'2 \breathe | % 14
  bes'2. d''4-. | % 15
  d''2\! c''8-. ees''8-. d''4-. | % 16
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
  c''4-- c''2-- c''4-- \breathe | % 26
  d''4-- d''2-- d''4-- | % 27
  d''4-- d''2-- d''4-- \breathe | % 28
  c''4--\> c''2-- c''4-- | % 29
  c''4-- c''2-- c''4-- \breathe | % 30
  g''4--^\markup { \italic "rit." } g''2-- g''4-- | % 31
  g''4--\!\mp g''2-- g''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 20" opus = "Short notes, bright sound: do not let the tempo drag." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Vivace" 4 = 98 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g'2\mp g'2 | % 9
  aes'4-. f'4-. g'4-. g'4-. | % 10
  f'2 \breathe f'2 | % 11
  g'4-. ees'4-. f'4-. f'4-. | % 12
  g'2\< g'2 \breathe | % 13
  aes'2 aes'2 | % 14
  c''2 aes'2 | % 15
  bes'1\! \breathe | % 16
  \break
  \mark \default g'2\mf g'2 | % 17
  f'4-. aes'4-. g'4-. g'4-. | % 18
  bes'2 \breathe bes'2 | % 19
  aes'4-. c''4-. bes'4-. bes'4-. | % 20
  d''2\< d''2 \breathe | % 21
  c''4-. ees''4-. d''4-. d''4-. | % 22
  c''2 aes'2 | % 23
  bes'1\! \breathe | % 24
  \break
  \mark \default ees''1--\f | % 25
  c''1-- | % 26
  c''1-- \breathe | % 27
  d''1-- | % 28
  g''1--\> | % 29
  f''1-- \breathe | % 30
  f''1--^\markup { \italic "rit." } | % 31
  g''1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 21" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 21" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  This piece uses eighth notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \minor \tempo "Allegretto" 4 = 108 \mark \default g'2.\mf aes'4-. | % 1
  bes'2 g'2 | % 2
  f'2. \breathe g'4-. | % 3
  aes'2 f'2 | % 4
  g'2. aes'4-. | % 5
  b'2 \breathe g'2 | % 6
  g'2. d'4-. | % 7
  c''1 | % 8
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
  \mark \default g'2. aes'4-. | % 17
  bes'2 g'2 | % 18
  bes'2. \breathe c''4-. | % 19
  d''2 b'2 | % 20
  c''2.\< d''4-. | % 21
  ees''2 \breathe c''2 | % 22
  aes'2. f'4-. | % 23
  g'1\! | % 24
  \break
  \mark \default f''1--\f \breathe | % 25
  f''1-- | % 26
  g''1-- | % 27
  g''1-- \breathe | % 28
  ees''1--\> | % 29
  f''1-- | % 30
  d''1--^\markup { \italic "rit." } \breathe | % 31
  ees''1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 22" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \minor \tempo "Adagio" 4 = 50 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default des''2--\p des''2-- | % 9
  des''2-- \breathe des''2-- | % 10
  c''2-- c''2-- \breathe | % 11
  c''2-- c''2-- | % 12
  des''2--\< \breathe des''2-- | % 13
  des''2-- des''2-- \breathe | % 14
  c''2-- c''2-- | % 15
  c''2--\! \breathe c''2-- | % 16
  \break
  \mark \default aes'2.--\mp \breathe g'4 | % 17
  e'2-- g'2-- \breathe | % 18
  c''2.-- bes'4 | % 19
  g'2-- \breathe bes'2-- | % 20
  ees''2.--\< \breathe des''4 | % 21
  bes'2-- des''2-- \breathe | % 22
  des'2.-- bes'4 | % 23
  c''1--\! \breathe | % 24
  \break
  \mark \default c''2--\p c''2-- | % 25
  des''2-- \breathe des''2-- | % 26
  c''2-- c''2-- \breathe | % 27
  c''2-- c''2-- | % 28
  des''2--\> \breathe des''2-- | % 29
  des''2-- des''2-- \breathe | % 30
  c''2--^\markup { \italic "rit." } c''2-- | % 31
  c''2--\!\mp \breathe c''2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 23" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 23" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses eighth notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key f \major \tempo "Moderato" 4 = 66 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default c''2.\mp | % 9
  d''2. | % 10
  d''2 \breathe c''4 | % 11
  c''4 e''2 | % 12
  f''2\< d''4 \breathe | % 13
  d''2. | % 14
  d''2 c''4 | % 15
  c''4\! d''2 \breathe | % 16
  \break
  \mark \default c''2.\mf | % 17
  d''2. | % 18
  d''2 \breathe c''4 | % 19
  c''4 e''2 | % 20
  f''2\< d''4 \breathe | % 21
  d''2. | % 22
  d''2 c''4 | % 23
  c''4\! d''2 \breathe | % 24
  \break
  \mark \default f''2.--\f | % 25
  f''2.-- | % 26
  d''2.-- \breathe | % 27
  c''2.-- | % 28
  f''2.--\> | % 29
  f''2.-- \breathe | % 30
  g''2.--^\markup { \italic "rit." } | % 31
  f''2.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 24" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \minor \tempo "Andante" 4 = 72 \mark \default g''2--\p ees''2-- | % 1
  f''4 ees''4 d''2-- \breathe | % 2
  f''2-- d''2-- | % 3
  ees''4 d''4 c''2-- \breathe | % 4
  g''4 g''4 ees''2-- | % 5
  fis''4 ees''4 d''2-- \breathe | % 6
  d''2-- a''2-- | % 7
  g''1-- \breathe | % 8
  \break
  \mark \default g'2--\mp bes'2-- | % 9
  a'4 bes'4 c''2-- \breathe | % 10
  fis'2-- a'2-- | % 11
  g'4 a'4 bes'2-- \breathe | % 12
  g'2--\< ees'2-- | % 13
  a'2-- fis'2-- \breathe | % 14
  bes'2-- c''2-- | % 15
  a'1--\! | % 16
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
  \mark \default d''1\mf | % 25
  c''1 \breathe | % 26
  d''1 | % 27
  d''1 \breathe | % 28
  g''2\> g''2 | % 29
  f''2 f''2 \breathe | % 30
  d''2.^\markup { \italic "rit." } d''4 | % 31
  d''1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 25" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 25" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses eighth notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key a \minor \tempo "Allegro" 4 = 84 \mark \default a'8-.\mp g'8-. f'4-. f'2 | % 1
  f'2 a'2 | % 2
  a'4-. b'4-. g'8-. f'8-. f'4-. \breathe | % 3
  gis'2 a'4-. c''4-. | % 4
  c''4-. a'4-. c''8-. b'8-. d''4-. | % 5
  c''4-. d''4-. b'4-. c''8-. d''8-. \breathe | % 6
  d''2 e''8-. c''8-. d''4-. | % 7
  e''2 d''2 | % 8
  \break
  \mark \default a'8-. g'8-. f'4-. f'2 \breathe | % 9
  f'2 a'2 | % 10
  a'4-. b'4-. g'8-. f'8-. f'4-. | % 11
  gis'2 \breathe a'4-. c''4-. | % 12
  c''4-.\< a'4-. c''8-. b'8-. d''4-. | % 13
  c''4-. d''4-. b'4-. c''8-. d''8-. \breathe | % 14
  d''2 e''8-. c''8-. d''4-. | % 15
  e''2\! d''2 | % 16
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
  \mark \default c''4--\f c''2-- c''4-- | % 25
  c''4-- c''2-- c''4-- | % 26
  d''4-- d''2-- \breathe d''4-- | % 27
  e''4-- e''2-- e''4-- | % 28
  e''4--\> e''2-- e''4-- \breathe | % 29
  d''4-- d''2-- d''4-- | % 30
  e''4--^\markup { \italic "rit." } e''2-- e''4-- | % 31
  e''4--\!\mp e''2-- \breathe e''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 26" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Tempo di marcia" 4 = 100 \mark \default g''8-.\mf aes''8-. bes''8-. aes''8-. g''2 | % 1
  f''2. g''4-. | % 2
  f''8-. g''8-. aes''8-. g''8-. f''2 \breathe | % 3
  ees''2. f''4-. | % 4
  g''8-. aes''8-. bes''8-. aes''8-. g''4-. g''4-. | % 5
  f''2. \breathe g''4-. | % 6
  bes''8-. aes''8-. g''8-. g''8-. f''2 | % 7
  ees''1 | % 8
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
  \mark \default r4 ees''4-.\f r4 ees''4-. | % 17
  r4 d''4-. r4 d''4-. | % 18
  r4 ees''4-. r4 ees''4-. | % 19
  r4 c''4-. r4 c''4-. | % 20
  r4 c''4-.\< r4 c''4-. | % 21
  r4 ees''4-. r4 ees''4-. | % 22
  r4 c''4-. r4 c''4-. | % 23
  r4 d''4-.\! r4 d''4-. | % 24
  \break
  \mark \default g'4-.\ff aes'4-. bes'4-. aes'4-. | % 25
  g'1 | % 26
  f'4-. g'4-. aes'4-. g'4-. \breathe | % 27
  f'1 | % 28
  c''8-.\> c''8-. bes'8-. bes'8-. bes'2 | % 29
  aes'8-. g'8-. g'8-. g'8-. f'2 \breathe | % 30
  bes'2.^\markup { \italic "rit." } f'4-. | % 31
  ees'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 27" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 27" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  This piece uses eighth notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key aes \major \tempo "Allegretto" 4 = 96 \mark \default c''8-.\mf des''8-. ees''8-. des''8-. c''2 | % 1
  bes'2. c''4-. | % 2
  bes'8-. c''8-. des''8-. c''8-. bes'2 \breathe | % 3
  aes'2. bes'4-. | % 4
  c''8-. des''8-. ees''8-. des''8-. c''4-. c''4-. | % 5
  bes'2. \breathe c''4-. | % 6
  ees'8-. f'8-. g'8-. aes'8-. bes'2 | % 7
  aes'1 | % 8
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
  \mark \default c''8-. des''8-. ees''8-. des''8-. c''2 | % 17
  bes'2. c''4-. | % 18
  ees'8-. f'8-. g'8-. f'8-. ees'2 \breathe | % 19
  des'2. ees'4-. | % 20
  f'8-.\< g'8-. aes'8-. g'8-. f'2 | % 21
  ees'2. \breathe f'4-. | % 22
  f'8-. f'8-. ees'8-. des'8-. des'2 | % 23
  ees'1\! | % 24
  \break
  \mark \default c''1--\f \breathe | % 25
  c''1-- | % 26
  des''1-- | % 27
  g''1-- \breathe | % 28
  f''1--\> | % 29
  f''1-- | % 30
  ees''1--^\markup { \italic "rit." } \breathe | % 31
  ees''1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 28" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \minor \tempo "Andante" 4 = 66 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default d''2\mp f''2 | % 9
  g''1 \breathe | % 10
  f''1 | % 11
  e''2 g''4 a''4 \breathe | % 12
  a''4\< g''4 a''4 f''4 | % 13
  g''2 e''4 f''4 \breathe | % 14
  f''1 | % 15
  e''4\! cis''4 cis''4 cis''4 \breathe | % 16
  \break
  \mark \default d''2\mf f''2 | % 17
  g''1 \breathe | % 18
  f''1 | % 19
  e''2 g''4 a''4 \breathe | % 20
  a''4\< g''4 a''4 f''4 | % 21
  g''2 e''4 f''4 \breathe | % 22
  f''1 | % 23
  e''4\! cis''4 cis''4 cis''4 \breathe | % 24
  \break
  \mark \default d''4--\f d''2-- d''4-- | % 25
  c''4-- c''2-- \breathe c''4-- | % 26
  d''4-- d''2-- d''4-- | % 27
  e''4-- e''2-- \breathe e''4-- | % 28
  f''4--\> f''2-- f''4-- | % 29
  g''4-- g''2-- \breathe g''4-- | % 30
  e''4--^\markup { \italic "rit." } e''2-- e''4-- | % 31
  f''4--\!\mp f''2-- \breathe f''4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 29" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 29" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses eighth notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key bes \major \tempo "Allegretto" 4 = 92 \mark \default f'2\mp a'2 | % 1
  a'4-. c''4-. d''2 | % 2
  d''2 \breathe c''8-. d''8-. bes'4-. | % 3
  bes'2 a'8-. bes'8-. bes'4-. | % 4
  bes'4-. a'2. \breathe | % 5
  a'2 bes'2 | % 6
  bes'4-. d''4-. c''4-. a'8-. g'8-. | % 7
  g'2 \breathe f'4-. g'4-. | % 8
  \break
  \mark \default f'2 a'2 | % 9
  a'4-. c''4-. d''2 \breathe | % 10
  d''2 c''8-. d''8-. bes'4-. | % 11
  bes'2 a'8-. bes'8-. bes'4-. | % 12
  bes'4-.\< a'2. \breathe | % 13
  a'2 bes'2 | % 14
  bes'4-. d''4-. c''4-. a'8-. g'8-. | % 15
  g'2\! \breathe f'4-. g'4-. | % 16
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
  \mark \default d''4--\f d''2-- d''4-- | % 25
  f''4-- f''2-- f''4-- | % 26
  d''4-- d''2-- \breathe d''4-- | % 27
  ees''4-- ees''2-- ees''4-- | % 28
  d''4--\> d''2-- d''4-- | % 29
  ees''4-- ees''2-- \breathe ees''4-- | % 30
  c''4--^\markup { \italic "rit." } c''2-- c''4-- | % 31
  d''4--\!\mp d''2-- d''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 30" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \major \tempo "Andante" 4 = 76 \mark \default g'2--\p g'4 a'4 | % 1
  b'2-- g'8 b'8 g'4 \breathe | % 2
  b'2-- b'4 c''4 | % 3
  d''2-- b'8 d''8 b'4 \breathe | % 4
  g'2-- g'2-- | % 5
  b'2-- g'8 b'8 g'4 \breathe | % 6
  g'2-- e'4 d'4 | % 7
  c''1-- \breathe | % 8
  \break
  \mark \default g'2--\mp g'4 f'4 | % 9
  e'2-- g'8 e'8 g'4 \breathe | % 10
  f'2-- f'4 e'4 | % 11
  d'2-- f'8 d'8 f'4 \breathe | % 12
  g'2--\< g'4 a'4 | % 13
  a'2-- a'4 b'4 \breathe | % 14
  e'2-- e'4 f'4 | % 15
  g'1--\! | % 16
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
  \mark \default c''1\mf | % 25
  c''2 c''2 \breathe | % 26
  c''1 | % 27
  d''2 d''2 \breathe | % 28
  c''2\> c''4 c''4 | % 29
  d''2 d''4 d''4 \breathe | % 30
  d''2.^\markup { \italic "rit." } d''4 | % 31
  e''1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 31" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 31" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  This piece uses dotted quarters: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \minor \tempo "Andante" 4 = 98 \mark \default e'8\mf d'8 f'4 e'2 | % 1
  e'2 e'2 | % 2
  d'8 c'8 e'4 d'2 \breathe | % 3
  d'2 d'2 | % 4
  e'8 d'8 f'4 e'4 e'4 | % 5
  e'2 \breathe e'2 | % 6
  e'8 f'8 a'4 b'2 | % 7
  a'1 | % 8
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
  \mark \default e''1-- | % 17
  e''1-- | % 18
  d''1-- \breathe | % 19
  e''1-- | % 20
  f''1--\< | % 21
  c''1-- \breathe | % 22
  d''1-- | % 23
  e''1--\! | % 24
  \break
  \mark \default e'4\f d'4 f'2 \breathe | % 25
  e'1 | % 26
  d'4 c'4 e'2 | % 27
  d'1 \breathe | % 28
  f'8\> f'8 e'4 e'2 | % 29
  d'8 f'8 g'4 b'2 | % 30
  e'2.^\markup { \italic "rit." } \breathe b'4 | % 31
  a'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 32" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Moderato" 2 = 50 \mark \default g'4->\f g'4 g'2 | % 1
  bes'4.-> g'8 f'2 | % 2
  aes'4-> aes'4 aes'2 \breathe | % 3
  c''4.-> aes'8 g'2 | % 4
  g'2-> g'2 | % 5
  bes'4.-> g'8 f'2 \breathe | % 6
  bes'4-> g'4 f'2 | % 7
  ees'1-> | % 8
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
  \mark \default g'4-> g'4 g'2 | % 17
  bes'4.-> g'8 f'2 | % 18
  bes'4-> bes'4 bes'2 \breathe | % 19
  d''4.-> bes'8 aes'2 | % 20
  c''4->\< c''4 c''2 | % 21
  ees''4.-> c''8 bes'2 \breathe | % 22
  c''4-> bes'4 aes'2 | % 23
  bes'1->\! | % 24
  \break
  \mark \default r4 ees''4-.\ff r4 ees''4-. | % 25
  r4 c''4-. r4 c''4-. | % 26
  r4 c''4-. r4 c''4-. | % 27
  r4 d''4-. r4 d''4-. | % 28
  r4 g''4-.\> r4 g''4-. | % 29
  r4 f''4-. r4 f''4-. | % 30
  r4 f''4-.^\markup { \italic "rit." } r4 f''4-. | % 31
  r4 g''4-.\!\mp r4 g''4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 33" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 33" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses dotted quarters: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key aes \major \tempo "Adagio" 4 = 76 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default c''4\mp c''4 c''4 ees''4 | % 9
  ees''4 f''4 aes''4 f''4 \breathe | % 10
  f''1 | % 11
  ees''1 \breathe | % 12
  des''4\< c''4 ees''2 | % 13
  ees''1 \breathe | % 14
  f''2 ees''2 | % 15
  ees''2\! des''4 c''4 \breathe | % 16
  \break
  \mark \default c''4\mf c''4 c''4 ees''4 | % 17
  ees''4 f''4 aes''4 f''4 \breathe | % 18
  f''1 | % 19
  ees''1 \breathe | % 20
  des''4\< c''4 ees''2 | % 21
  ees''1 \breathe | % 22
  f''2 ees''2 | % 23
  ees''2\! des''4 c''4 \breathe | % 24
  \break
  \mark \default ees''4--\f ees''2-- ees''4-- | % 25
  ees''4-- ees''2-- ees''4-- \breathe | % 26
  c''4-- c''2-- c''4-- | % 27
  c''4-- c''2-- c''4-- \breathe | % 28
  f''4--\> f''2-- f''4-- | % 29
  ees''4-- ees''2-- ees''4-- \breathe | % 30
  ees''4--^\markup { \italic "rit." } ees''2-- ees''4-- | % 31
  ees''4--\!\mp ees''2-- ees''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 34" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key d \minor \tempo "Moderato waltz" 4 = 132 \mark \default f'2\mp g'8 f'8 | % 1
  e'4 f'4 e'8 f'8 | % 2
  a'2 bes'8 a'8 | % 3
  g'4 a'4 g'8 a'8 | % 4
  f'2 \breathe g'8 f'8 | % 5
  e'4 f'4 e'8 f'8 | % 6
  a'2 f'8 e'8 | % 7
  d''2. | % 8
  \break
  \mark \default f''2\mf e''8 f''8 | % 9
  g''4 f''4 g''8 f''8 \breathe | % 10
  e''2 d''8 e''8 | % 11
  f''4 e''4 f''8 e''8 | % 12
  f''2\< g''8 f''8 | % 13
  g''2 a''8 g''8 | % 14
  f''2 \breathe f''8 g''8 | % 15
  e''2.\! | % 16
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
  \mark \default e'2 f'8 e'8 | % 25
  d'4 e'4 d'8 e'8 | % 26
  f'2 g'8 f'8 | % 27
  e'4 f'4 e'8 f'8 | % 28
  bes'2\> \breathe a'8 a'8 | % 29
  g'2 f'8 e'8 | % 30
  a'2^\markup { \italic "rit." } e'4 | % 31
  d''2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 35" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 35" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted quarters: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Allegretto" 4 = 96 \mark \default bes'4-.\mp a'4-. bes'4. c''8-. | % 1
  c''4-. bes'4-. d''8-. ees''8-. d''4-. | % 2
  d''4-. ees''4-. d''4-. c''8-. bes'8-. \breathe | % 3
  bes'4-. a'4-. bes'4-. bes'8-. a'8-. | % 4
  bes'4. g'8-. a'2 | % 5
  a'8-. bes'8-. g'4-. a'2 \breathe | % 6
  bes'4-. g'4-. f'4-. f'8-. f'8-. | % 7
  g'4. bes'8-. c''4-. ees''4-. | % 8
  \break
  \mark \default bes'4-. a'4-. bes'4. c''8-. \breathe | % 9
  c''4-. bes'4-. d''8-. ees''8-. d''4-. | % 10
  d''4-. ees''4-. d''4-. c''8-. bes'8-. | % 11
  bes'4-. a'4-. bes'4-. bes'8-. a'8-. \breathe | % 12
  bes'4.\< g'8-. a'2 | % 13
  a'8-. bes'8-. g'4-. a'2 | % 14
  bes'4-. g'4-. f'4-. f'8-. f'8-. \breathe | % 15
  g'4.\! bes'8-. c''4-. ees''4-. | % 16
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
  \mark \default d''4--\f d''2-- d''4-- | % 25
  f''4-- f''2-- f''4-- | % 26
  g''4-- g''2-- \breathe g''4-- | % 27
  g''4-- g''2-- g''4-- | % 28
  f''4--\> f''2-- f''4-- | % 29
  ees''4-- ees''2-- \breathe ees''4-- | % 30
  c''4--^\markup { \italic "rit." } c''2-- c''4-- | % 31
  d''4--\!\mp d''2-- d''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 36" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \major \tempo "Allegretto" 4 = 106 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g''2.\mp g''4-. | % 9
  f''4-. g''4-. f''8-. e''8-. g''4-. | % 10
  f''2. \breathe f''4-. | % 11
  e''4-. f''4-. e''8-. d''8-. f''4-. | % 12
  g''2.\< g''4-. | % 13
  a''2. \breathe a''4-. | % 14
  a''2. f''4-. | % 15
  g''1\! | % 16
  \break
  \mark \default g'2.\mf \breathe g'4-. | % 17
  a'4-. g'4-. a'8-. b'8-. g'4-. | % 18
  b'2. b'4-. | % 19
  c''4-. b'4-. c''8-. d''8-. b'4-. \breathe | % 20
  d''2.\< d''4-. | % 21
  e''4-. d''4-. e''8-. f''8-. d''4-. | % 22
  a'2. \breathe f'4-. | % 23
  g'1\! | % 24
  \break
  \mark \default d''1--\f | % 25
  d''1-- \breathe | % 26
  e''1-- | % 27
  e''1-- | % 28
  f''1--\> \breathe | % 29
  f''1-- | % 30
  d''1--^\markup { \italic "rit." } | % 31
  e''1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 37" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 37" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  This piece uses dotted quarters: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \minor \tempo "Adagio" 4 = 50 \mark \default g'2--\pp ees'4 d'4 | % 1
  ees'1-- \breathe | % 2
  f'2-- d'4 c'4 | % 3
  d'1-- \breathe | % 4
  g'2-- ees'2-- | % 5
  ees'1-- \breathe | % 6
  g'2-- b'4 d''4 | % 7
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
  \mark \default r4 ees''4-.\mp r4 ees''4-. | % 17
  r4 ees''4-. r4 ees''4-. | % 18
  r4 g''4-. r4 g''4-. | % 19
  r4 g''4-. r4 g''4-. | % 20
  r4 ees''4-.\< r4 ees''4-. | % 21
  r4 f''4-. r4 f''4-. | % 22
  r4 f''4-. r4 f''4-. | % 23
  r4 d''4-.\! r4 d''4-. | % 24
  \break
  \mark \default g'1--\p \breathe | % 25
  ees'2-- d'2-- | % 26
  f'1-- \breathe | % 27
  d'2-- c'2-- | % 28
  aes'2--\> \breathe g'4 g'4 | % 29
  f'2-- bes'4 d''4 \breathe | % 30
  g'2.--^\markup { \italic "rit." } d''4 | % 31
  c''1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 38" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key f \minor \tempo "Moderato" 4 = 58 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default c''4\mp des''2 | % 9
  des''2. \breathe | % 10
  ees''2. | % 11
  ees''2 des''4 \breathe | % 12
  des''4\< des''2 | % 13
  des''4 ees''2 \breathe | % 14
  e''2 g''4 | % 15
  g''2\! aes''4 \breathe | % 16
  \break
  \mark \default c''4\mf des''2 | % 17
  des''2. \breathe | % 18
  ees''2. | % 19
  ees''2 des''4 \breathe | % 20
  des''4\< des''2 | % 21
  des''4 ees''2 \breathe | % 22
  e''2 g''4 | % 23
  g''2\! aes''4 \breathe | % 24
  \break
  \mark \default f''2.--\f | % 25
  f''2.-- \breathe | % 26
  ees''2.-- | % 27
  ees''2.-- \breathe | % 28
  des''2.--\> | % 29
  des''2.-- \breathe | % 30
  c''2.--^\markup { \italic "rit." } | % 31
  c''2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 39" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 39" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted quarters: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Moderato" 4 = 94 \mark \default a'4-.\mp f'8-. g'8-. f'4-. g'4-. | % 1
  g'8-. a'8-. g'4-. f'2 | % 2
  f'2. \breathe g'4-. | % 3
  g'2 a'4. c''8-. | % 4
  c''2 a'4. c''8-. | % 5
  c''2 \breathe d''2 | % 6
  d''2 bes'8-. d''8-. e''4-. | % 7
  e''2 d''8-. bes'8-. c''4-. \breathe | % 8
  \break
  \mark \default a'4-. f'8-. g'8-. f'4-. g'4-. | % 9
  g'8-. a'8-. g'4-. f'2 | % 10
  f'2. \breathe g'4-. | % 11
  g'2 a'4. c''8-. | % 12
  c''2\< a'4. c''8-. | % 13
  c''2 \breathe d''2 | % 14
  d''2 bes'8-. d''8-. e''4-. | % 15
  e''2\! d''8-. bes'8-. c''4-. | % 16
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
  c''4-- c''2-- c''4-- | % 26
  d''4-- d''2-- \breathe d''4-- | % 27
  c''4-- c''2-- c''4-- | % 28
  f''4--\> f''2-- f''4-- | % 29
  d''4-- d''2-- \breathe d''4-- | % 30
  c''4--^\markup { \italic "rit." } c''2-- c''4-- | % 31
  c''4--\!\mp c''2-- c''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 40" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key g \minor \tempo "Adagio" 4 = 64 \mark \default bes'4\p c''4 bes'4 bes'4 | % 1
  a'1-- \breathe | % 2
  d''4 ees''4 d''4 d''4 | % 3
  c''1-- \breathe | % 4
  bes'2-- bes'4 bes'4 | % 5
  a'1-- \breathe | % 6
  d''4 c''4 bes'4 a'4 | % 7
  g'1-- \breathe | % 8
  \break
  \mark \default bes'4\mp a'4 bes'4 bes'4 | % 9
  c''1-- \breathe | % 10
  a'4 g'4 a'4 a'4 | % 11
  bes'1-- \breathe | % 12
  bes'4\< c''4 bes'4 bes'4 | % 13
  c''4 d''4 c''4 c''4 \breathe | % 14
  bes'4 bes'4 c''4 c''4 | % 15
  d''1--\! | % 16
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
  \mark \default bes'2--\mf c''2-- | % 25
  bes'2-- bes'2-- \breathe | % 26
  a'2-- bes'2-- | % 27
  a'2-- a'2-- \breathe | % 28
  ees'4\> g'4 bes'4 d''4 | % 29
  c''4 bes'4 bes'4 a'4 \breathe | % 30
  d''2.--^\markup { \italic "rit." } a'4 | % 31
  g'1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 41" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 41" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar.  This piece uses syncopation: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Moderato" 2 = 50 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key f \major \mark \default c'2->\mp e'4 d'4 | % 9
  c'2-> c'2 | % 10
  bes'2-> \breathe d''4 c''4 | % 11
  bes'2-> bes'2 | % 12
  c''2->\< a'4 bes'4 | % 13
  d''2-> \breathe bes'4 c''4 | % 14
  d''2-> c''4 bes'4 | % 15
  c''1->\! \breathe | % 16
  \break
  \key bes \major \mark \default f'2->\f d'4 ees'4 | % 17
  f'2-> f'2 | % 18
  a'2-> \breathe f'4 g'4 | % 19
  a'2-> a'2 | % 20
  c''2->\< a'4 bes'4 | % 21
  c''2-> \breathe c''2 | % 22
  g'2-> f'4 ees'4 | % 23
  f'1->\! | % 24
  \break
  \mark \default r4 d''4-.\ff r4 d''4-. | % 25
  r4 d''4-. r4 d''4-. | % 26
  r4 c''4-. r4 c''4-. | % 27
  r4 c''4-. r4 c''4-. | % 28
  r4 d''4-.\> r4 d''4-. | % 29
  r4 c''4-. r4 c''4-. | % 30
  r4 c''4-.^\markup { \italic "rit." } r4 c''4-. | % 31
  r4 d''4-.\!\mp r4 d''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 42" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \major \tempo "Andante" 4 = 62 \mark \default c''2--\p e''4 d''4 | % 1
  f''8 f''8 c''4 d''2-- \breathe | % 2
  b'2-- d''4 c''4 | % 3
  e''8 e''8 b'4 c''2-- \breathe | % 4
  c''4 c''4 e''4 d''4 | % 5
  f''8 f''8 c''4 d''2-- \breathe | % 6
  g'2-- b'4 d''4 | % 7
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
  \mark \default e''1--\f | % 17
  f''1-- \breathe | % 18
  g''1-- | % 19
  f''1-- \breathe | % 20
  g''1--\< | % 21
  f''1-- \breathe | % 22
  f''1-- | % 23
  g''1--\! \breathe | % 24
  \break
  \mark \default c''1--\mf | % 25
  e''2-- d''2-- \breathe | % 26
  b'1-- | % 27
  d''2-- c''2-- \breathe | % 28
  a'2--\> g'4 g'4 | % 29
  f'2-- b'4 d''4 \breathe | % 30
  g'2.--^\markup { \italic "rit." } d''4 | % 31
  c''1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 43" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 43" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses syncopation: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key c \minor \tempo "Andante" 4 = 76 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default ees''2.\mp | % 9
  f''4 ees''4 c''4 | % 10
  c''2 \breathe c''4 | % 11
  d''2. | % 12
  ees''2\< f''4 | % 13
  f''2 \breathe g''4 | % 14
  aes''2 g''4 | % 15
  g''2.\! | % 16
  \break
  \mark \default ees''2.\mf \breathe | % 17
  f''4 ees''4 c''4 | % 18
  c''2 c''4 | % 19
  d''2. \breathe | % 20
  ees''2\< f''4 | % 21
  f''2 g''4 | % 22
  aes''2 \breathe g''4 | % 23
  g''2.\! | % 24
  \break
  \mark \default g''2.--\f | % 25
  d''2.-- \breathe | % 26
  c''2.-- | % 27
  g''2.-- | % 28
  g''2.--\> \breathe | % 29
  f''2.-- | % 30
  d''2.--^\markup { \italic "rit." } | % 31
  ees''2.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 44" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \minor \tempo "Tempo di marcia" 4 = 112 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key aes \major \mark \default r4 c''4-.\f r4 c''4-. | % 9
  r4 des''4-. r4 des''4-. | % 10
  r4 ees''4-. r4 ees''4-. | % 11
  r4 c''4-. r4 c''4-. | % 12
  r4 c''4-.\< r4 c''4-. | % 13
  r4 f''4-. r4 f''4-. | % 14
  r4 c''4-. r4 c''4-. | % 15
  r4 c''4-.\! r4 c''4-. | % 16
  \break
  \key f \minor \mark \default aes'2. bes'4-. | % 17
  bes'2 g'4. aes'8-. | % 18
  c''2. \breathe des''4-. | % 19
  des''2 bes'4. c''8-. | % 20
  des''2.\< ees''4-. | % 21
  ees''2 c''4. des''8-. \breathe | % 22
  des''2. bes'4-. | % 23
  c''1\! | % 24
  \break
  \mark \default r4 g''4-.\ff r4 g''4-. | % 25
  r4 f''4-. r4 f''4-. | % 26
  r4 f''4-. r4 f''4-. | % 27
  r4 ees''4-. r4 ees''4-. | % 28
  r4 des''4-.\> r4 des''4-. | % 29
  r4 des''4-. r4 des''4-. | % 30
  r4 c''4-.^\markup { \italic "rit." } r4 c''4-. | % 31
  r4 c''4-.\!\mp r4 c''4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 45" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 45" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses syncopation: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key f \major \tempo "Moderato" 4 = 98 \mark \default f'4-.\mp f'4-. f'4. g'8-. | % 1
  g'4-. bes'8-. a'4-. bes'4. | % 2
  a'8-. g'8-. bes'4-. a'2 \breathe | % 3
  bes'8-. c''4-. e''8-. c''2 | % 4
  c''4-. bes'4-. c''2 | % 5
  c''2. \breathe d''4-. | % 6
  d''4-. e''2. | % 7
  d''2 bes'2 | % 8
  \break
  \mark \default f'4-. f'4-. f'4. g'8-. \breathe | % 9
  g'4-. bes'8-. a'4-. bes'4. | % 10
  a'8-. g'8-. bes'4-. a'2 | % 11
  bes'8-. c''4-. e''8-. c''2 \breathe | % 12
  c''4-.\< bes'4-. c''2 | % 13
  c''2. d''4-. | % 14
  d''4-. e''2. \breathe | % 15
  d''2\! bes'2 | % 16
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
  \mark \default c''4--\f c''2-- c''4-- | % 25
  c''4-- c''2-- c''4-- | % 26
  d''4-- d''2-- \breathe d''4-- | % 27
  d''4-- d''2-- d''4-- | % 28
  c''4--\> c''2-- c''4-- | % 29
  d''4-- d''2-- \breathe d''4-- | % 30
  c''4--^\markup { \italic "rit." } c''2-- c''4-- | % 31
  c''4--\!\mp c''2-- c''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 46" opus = "The dotted rhythms bounce: play the short note short and light.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key g \minor \tempo "Allegro" 4. = 68 \mark \default bes'4\mf c''8 bes'4. | % 1
  c''4. a'4. | % 2
  d''4 ees''8 d''4. | % 3
  ees''4. c''4. \breathe | % 4
  bes'4 c''8 bes'4. | % 5
  c''4. a'4. | % 6
  d''4 bes'8 a'4. | % 7
  g'2. \breathe | % 8
  \break
  \mark \default bes'4\mp a'8 bes'4. | % 9
  a'4. c''4. | % 10
  a'4 g'8 a'4. | % 11
  g'4. bes'4. \breathe | % 12
  bes'4\< c''8 bes'4. | % 13
  c''4 d''8 c''4. | % 14
  bes'4 bes'8 c''4. | % 15
  d''2.\! | % 16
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
  \mark \default r8 fis''8-.\mf fis''8-. r8 fis''8-. fis''8-. | % 25
  r8 g''8-. g''8-. r8 g''8-. g''8-. | % 26
  r8 g''8-. g''8-. r8 g''8-. g''8-. | % 27
  r8 f''8-. f''8-. r8 f''8-. f''8-. | % 28
  r8 g''8-.\> g''8-. r8 g''8-. g''8-. | % 29
  r8 f''8-. f''8-. r8 f''8-. f''8-. | % 30
  r8 fis''8-.^\markup { \italic "rit." } fis''8-. r8 fis''8-. fis''8-. | % 31
  r8 g''8-.\!\mp g''8-. r8 g''8-. g''8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 47" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 47" opus = "Play the off-beats lightly so the groove bounces.  This piece uses syncopation: count them carefully before you play. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \minor \tempo \markup { \bold "Swing!" \concat { "(" \note {8} #UP \note {8} #UP " = " \note {4} #UP \raise #1 \tiny "3" \note {8} #UP ")" } } 4 = 102 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key c \major \mark \default g'2.\mp f'4 | % 9
  e'2. g'4 | % 10
  f'2. \breathe e'4 | % 11
  d'2. f'4 | % 12
  g'2.\< a'4 | % 13
  a'2. \breathe b'4 | % 14
  e''2. f''4 | % 15
  g'1\! | % 16
  \break
  \key a \minor \mark \default e'2.\f \breathe f'4 | % 17
  g'2. e'4 | % 18
  g'2. a'4 | % 19
  b'2. \breathe g'4 | % 20
  b'2.\< c''4 | % 21
  d''2. b'4 | % 22
  f'2. \breathe d''4 | % 23
  e'1\! | % 24
  \break
  \mark \default r4 f''4-.\mf r4 f''4-. | % 25
  d''4.-- d''8-. r2 | % 26
  r4 e''4-. r4 e''4-. | % 27
  e''4.-- e''8-. r2 | % 28
  r4 c''4-.\> r4 c''4-. | % 29
  f''4.-- f''8-. r2 | % 30
  r4 e''4-.^\markup { \italic "rit." } r4 e''4-. | % 31
  e''4.--\!\mp e''8-. r2 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 48" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Adagio" 4 = 62 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g''4\mp f''4 ees''2 | % 9
  ees''2 d''4 c''4 \breathe | % 10
  c''2 d''2 | % 11
  d''2 c''2 \breathe | % 12
  ees''4\< c''4 c''2 | % 13
  c''4 d''4 f''4 g''4 \breathe | % 14
  aes''2 g''2 | % 15
  f''1\! \breathe | % 16
  \break
  \mark \default g''4\mf f''4 ees''2 | % 17
  ees''2 d''4 c''4 \breathe | % 18
  c''2 d''2 | % 19
  d''2 c''2 \breathe | % 20
  ees''4\< c''4 c''2 | % 21
  c''4 d''4 f''4 g''4 \breathe | % 22
  aes''2 g''2 | % 23
  f''1\! \breathe | % 24
  \break
  \mark \default ees''4--\f ees''2-- ees''4-- | % 25
  c''4-- c''2-- \breathe c''4-- | % 26
  c''4-- c''2-- c''4-- | % 27
  f''4-- f''2-- \breathe f''4-- | % 28
  ees''4--\> ees''2-- ees''4-- | % 29
  ees''4-- ees''2-- \breathe ees''4-- | % 30
  f''4--^\markup { \italic "rit." } f''2-- f''4-- | % 31
  g''4--\!\mp g''2-- \breathe g''4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 49" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 49" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses syncopation: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key aes \major \tempo "Allegro" 4 = 100 \mark \default aes'4-.\mp f'8-. aes'4-. aes'8-. bes'4-. | % 1
  bes'4-. c''2. | % 2
  des''4-. c''8-. bes'8-. c''4-. bes'4-. \breathe | % 3
  bes'4. des''8-. c''2 | % 4
  c''8-. aes'8-. bes'4-. aes'2 | % 5
  bes'4. c''8-. des''2 \breathe | % 6
  des''8-. c''8-. bes'8-. aes'8-. g'2 | % 7
  g'2 bes'2 | % 8
  \break
  \mark \default aes'4-. f'8-. aes'4-. aes'8-. bes'4-. \breathe | % 9
  bes'4-. c''2. | % 10
  des''4-. c''8-. bes'8-. c''4-. bes'4-. | % 11
  bes'4. des''8-. c''2 \breathe | % 12
  c''8-.\< aes'8-. bes'4-. aes'2 | % 13
  bes'4. c''8-. des''2 | % 14
  des''8-. c''8-. bes'8-. aes'8-. g'2 \breathe | % 15
  g'2\! bes'2 | % 16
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
  \mark \default c''4--\f c''2-- c''4-- | % 25
  ees''4-- ees''2-- ees''4-- | % 26
  f''4-- f''2-- \breathe f''4-- | % 27
  ees''4-- ees''2-- ees''4-- | % 28
  c''4--\> c''2-- c''4-- | % 29
  des''4-- des''2-- \breathe des''4-- | % 30
  ees''4--^\markup { \italic "rit." } ees''2-- ees''4-- | % 31
  c''4--\!\mp c''2-- c''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 50" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \minor \tempo "Moderato" 4 = 64 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key f \major \mark \default r4 f''4-.\mp r4 f''4-. | % 9
  r4 d''4-. r4 d''4-. | % 10
  r4 c''4-. r4 c''4-. | % 11
  r4 c''4-. r4 c''4-. | % 12
  r4 d''4-.\< r4 d''4-. | % 13
  r4 d''4-. r4 d''4-. | % 14
  r4 d''4-. r4 d''4-. | % 15
  r4 f''4-.\! r4 f''4-. | % 16
  \break
  \key d \minor \mark \default f'2.--\f f'4 | % 17
  g'8 e'4 d'8 e'2-- \breathe | % 18
  a'2.-- a'4 | % 19
  bes'8 g'4 f'8 g'2-- \breathe | % 20
  cis''2.--\< cis''4 | % 21
  d''8 bes'4 a'8 bes'2-- \breathe | % 22
  bes'2.-- g'4 | % 23
  a'1--\! \breathe | % 24
  \break
  \mark \default cis''2.\mf cis''4 | % 25
  d''8 d''4. d''2 \breathe | % 26
  d''2. d''4 | % 27
  c''8 c''4. c''2 \breathe | % 28
  d''2.\> d''4 | % 29
  d''2. \breathe d''4 | % 30
  e''2.^\markup { \italic "rit." } e''4 | % 31
  f''1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 51" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 51" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  This piece uses sixteenth notes: count them carefully before you play. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key f \major \tempo "Jig tempo" 4. = 60 \mark \default c''4\mf d''8 e''4. | % 1
  c''2. | % 2
  d''4 e''8 f''4. | % 3
  d''2. \breathe | % 4
  c''4 d''8 e''4. | % 5
  c''2. | % 6
  c''4 a'8 g'4. | % 7
  f'2. \breathe | % 8
  \break
  \key c \major \mark \default g''4\mp f''8 e''4. | % 9
  g''2. | % 10
  f''4 e''8 d''4. | % 11
  f''2. \breathe | % 12
  g''4\< a''8 b''4. | % 13
  a''4 b''8 c'''4. | % 14
  a''4 g''8 f''4. | % 15
  g''2.\! | % 16
  \break
  \key f \major \mark \default R1*6/8 | % 17
  R1*6/8 | % 18
  R1*6/8 | % 19
  R1*6/8 | % 20
  R1*6/8 | % 21
  R1*6/8 | % 22
  R1*6/8 | % 23
  R1*6/8 | % 24
  \break
  \mark \default r8 d''8-.\mf d''8-. r8 d''8-. d''8-. | % 25
  r8 d''8-. d''8-. r8 d''8-. d''8-. | % 26
  r8 e''8-. e''8-. r8 e''8-. e''8-. | % 27
  r8 f''8-. f''8-. r8 f''8-. f''8-. | % 28
  r8 f''8-.\> f''8-. r8 f''8-. f''8-. | % 29
  r8 g''8-. g''8-. r8 g''8-. g''8-. | % 30
  r8 g''8-.^\markup { \italic "rit." } g''8-. r8 g''8-. g''8-. | % 31
  r8 f''8-.\!\mp f''8-. r8 f''8-. f''8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 52" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \minor \tempo "Easy swing" 4 = 124 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default bes'4\mp a'4 bes'2 | % 9
  g'4 f'4 ees'4. g'8 | % 10
  a'4 g'4 a'2 | % 11
  f'4 ees'4 d'4. f'8 \breathe | % 12
  bes'4\< c''4 bes'2 | % 13
  c''4 d''4 c''2 | % 14
  ees'4 g'4 c''2 | % 15
  a'1\! \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 133 \mark \default bes'4\f c''4 bes'2 | % 17
  d''4 ees''4 fis''4. d''8 | % 18
  d'4 ees'4 d'2 | % 19
  f'4 g'4 a'4. f'8 | % 20
  f'4\< g'4 f'2 \breathe | % 21
  a'4 bes'4 c''4. a'8 | % 22
  ees'4 g'4 c''2 | % 23
  d''1\! | % 24
  \break
  \mark \default r4 d''4-.\mf r4 d''4-. | % 25
  ees''4.-- ees''8-. r2 | % 26
  r4 fis''4-. r4 fis''4-. | % 27
  fis''4.-- fis''8-. r2 | % 28
  r4 g''4-.\> r4 g''4-. | % 29
  f''4.-- f''8-. r2 | % 30
  r4 fis''4-.^\markup { \italic "rit." } r4 fis''4-. | % 31
  g''4.--\!\mp g''8-. r2 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 53" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 53" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses sixteenth notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \minor \tempo "Moderato" 4 = 72 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default c''4\mp c''4 e''4 d''4 | % 9
  d''1 | % 10
  d''1 \breathe | % 11
  e''4 c''4 c''2 | % 12
  c''4\< c''4 d''2 | % 13
  d''2 \breathe c''4 d''4 | % 14
  e''4 f''4 gis''4 f''4 | % 15
  gis''4\! a''4 gis''2 \breathe | % 16
  \break
  \mark \default c''4\mf c''4 e''4 d''4 | % 17
  d''1 | % 18
  d''1 \breathe | % 19
  e''4 c''4 c''2 | % 20
  c''4\< c''4 d''2 | % 21
  d''2 \breathe c''4 d''4 | % 22
  e''4 f''4 gis''4 f''4 | % 23
  gis''4\! a''4 gis''2 \breathe | % 24
  \break
  \mark \default a''4--\f a''2-- a''4-- | % 25
  a''4-- a''2-- a''4-- | % 26
  b''4-- b''2-- \breathe b''4-- | % 27
  c'''4-- c'''2-- c'''4-- | % 28
  a''4--\> a''2-- a''4-- \breathe | % 29
  a''4-- a''2-- a''4-- | % 30
  gis''4--^\markup { \italic "rit." } gis''2-- gis''4-- | % 31
  a''4--\!\mp a''2-- \breathe a''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 54" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key ees \major \tempo "Allegretto" 4 = 86 \mark \default bes''8\mf aes''4 bes''8 | % 1
  g''8 ees''8 g''4 | % 2
  c'''8 bes''4 c'''8 | % 3
  aes''8 f''8 aes''4 | % 4
  bes''8 aes''4 bes''8 | % 5
  g''8 ees''8 g''4 \breathe | % 6
  bes''8 g''4 f''8 | % 7
  ees''2 | % 8
  \break
  \key bes \major \mark \default R1*2/4 | % 9
  R1*2/4 | % 10
  R1*2/4 | % 11
  R1*2/4 | % 12
  R1*2/4 | % 13
  R1*2/4 | % 14
  R1*2/4 | % 15
  R1*2/4 | % 16
  \break
  \key ees \major \tempo "Più mosso" 4 = 92 \mark \default bes'8 aes'4 bes'8 | % 17
  g'8 ees'8 g'4 | % 18
  d''8 c''4 d''8 | % 19
  bes'8 g'8 bes'4 | % 20
  ees''8\< d''4 ees''8 | % 21
  c''8 aes'8 c''4 \breathe | % 22
  c''8 bes'4 aes'8 | % 23
  bes'2\! | % 24
  \break
  \mark \default c''2--\f | % 25
  c''2-- | % 26
  bes'2-- | % 27
  bes'2-- \breathe | % 28
  c''2--\> | % 29
  c''2-- | % 30
  d''2--^\markup { \italic "rit." } | % 31
  ees''2--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 55" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 55" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses sixteenth notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key aes \major \tempo "Allegro" 4 = 82 \mark \default aes'4-.\mp bes'4-. des''2 | % 1
  des''2 f''8-. ees''8-. des''4-. | % 2
  ees''2. \breathe des''4-. | % 3
  des''2 c''4. bes'8-. | % 4
  aes'8-. bes'4-. c''8-. des''2 | % 5
  des''4-. c''4-. bes'4. c''8-. \breathe | % 6
  bes'2 c''8-. c''8-. des''4-. | % 7
  des''4-. c''4-. ees''2 | % 8
  \break
  \mark \default aes'4-. bes'4-. des''2 \breathe | % 9
  des''2 f''8-. ees''8-. des''4-. | % 10
  ees''2. des''4-. | % 11
  des''2 c''4. bes'8-. \breathe | % 12
  aes'8-.\< bes'4-. c''8-. des''2 | % 13
  des''4-. c''4-. bes'4. c''8-. | % 14
  bes'2 c''8-. c''8-. des''4-. \breathe | % 15
  des''4-.\! c''4-. ees''2 | % 16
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
  des''4-- des''2-- des''4-- | % 26
  bes'4-- bes'2-- \breathe bes'4-- | % 27
  des''4-- des''2-- des''4-- | % 28
  c''4--\> c''2-- c''4-- | % 29
  des''4-- des''2-- \breathe des''4-- | % 30
  ees''4--^\markup { \italic "rit." } ees''2-- ees''4-- | % 31
  c''4--\!\mp c''2-- c''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 56" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key d \minor \tempo "Moderato" 4 = 60 \mark \default a'4\p g'2.-- | % 1
  g'4 e'8 f'8 g'4 a'4 \breathe | % 2
  g'4 f'2.-- | % 3
  f'4 d'8 e'8 f'4 g'4 \breathe | % 4
  a'4 g'2.-- | % 5
  g'4 e'8 f'8 g'4 a'4 \breathe | % 6
  a'4 e'2.-- | % 7
  d''1-- \breathe | % 8
  \break
  \mark \default a'4\mp bes'2.-- | % 9
  bes'4 d''8 c''8 bes'4 a'4 \breathe | % 10
  g'4 a'2.-- | % 11
  a'4 cis''8 bes'8 a'4 g'4 \breathe | % 12
  a'4\< g'2.-- | % 13
  bes'4 a'2.-- \breathe | % 14
  bes'4 g'2.-- | % 15
  e'1--\! | % 16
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
  \mark \default g'4\mf f'2.-- | % 25
  f'4 d'8 e'8 f'4 g'4 \breathe | % 26
  a'4 g'2.-- | % 27
  g'4 e'8 f'8 g'4 a'4 \breathe | % 28
  bes'4\> a'2.-- | % 29
  g'4 e'2.-- \breathe | % 30
  a'2.--^\markup { \italic "rit." } e'4 | % 31
  d''1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 57" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 57" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  This piece uses sixteenth notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key bes \major \tempo "March" 4 = 114 \mark \default d''2.\mf ees''4-. | % 1
  f''4. ees''8-. c''2 | % 2
  c''2. d''4-. | % 3
  ees''4. d''8-. bes'2 \breathe | % 4
  d''2. ees''4-. | % 5
  f''4. ees''8-. c''2 | % 6
  f'2. c''4-. | % 7
  bes'1 \breathe | % 8
  \break
  \key f \major \mark \default a'2.\f g'4-. | % 9
  f'4. g'8-. bes'2 | % 10
  g'2. f'4-. | % 11
  e'4. f'8-. a'2 \breathe | % 12
  a'2.\< bes'4-. | % 13
  bes'2. c''4-. | % 14
  d''2. bes'4-. | % 15
  c''1\! | % 16
  \break
  \key bes \major \mark \default R1*2/2 | % 17
  R1*2/2 | % 18
  R1*2/2 | % 19
  R1*2/2 | % 20
  R1*2/2 | % 21
  R1*2/2 | % 22
  R1*2/2 | % 23
  R1*2/2 | % 24
  \break
  \mark \default r4 f''4-.\ff r4 f''4-. | % 25
  r4 g''4-. r4 g''4-. | % 26
  r4 f''4-. r4 f''4-. | % 27
  r4 f''4-. r4 f''4-. | % 28
  r4 d''4-.\> r4 d''4-. | % 29
  r4 c''4-. r4 c''4-. | % 30
  r4 c''4-.^\markup { \italic "rit." } r4 c''4-. | % 31
  r4 d''4-.\!\mp r4 d''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 58" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key c \major \tempo "Andante" 4 = 62 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default c''4\mp d''2 | % 9
  d''2 c''4 | % 10
  c''4 d''4 f''4 \breathe | % 11
  e''2 e''4 | % 12
  f''4\< g''2 | % 13
  g''2 \breathe a''4 | % 14
  a''2. | % 15
  g''4\! f''2 | % 16
  \break
  \tempo "Più mosso" 4 = 66 \mark \default c''4\mf d''2 \breathe | % 17
  d''2 c''4 | % 18
  c''4 d''4 f''4 | % 19
  e''2 e''4 \breathe | % 20
  f''4\< g''2 | % 21
  g''2 a''4 | % 22
  a''2. \breathe | % 23
  g''4\! f''2 | % 24
  \break
  \mark \default c''2.--\f | % 25
  b'2.-- \breathe | % 26
  c''2.-- | % 27
  b'2.-- | % 28
  c''2.--\> \breathe | % 29
  c''2.-- | % 30
  d''2.--^\markup { \italic "rit." } | % 31
  e''2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 59" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 59" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses sixteenth notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \minor \tempo "Allegretto" 4 = 80 \mark \default c''4-.\mp bes'8-. aes'8-. bes'4-. c''4-. | % 1
  c''8-. bes'8-. c''4-. d''2 | % 2
  d''2. \breathe c''4-. | % 3
  b'4-. aes'8-. b'4-. b'4. | % 4
  c''4-. bes'4-. g'4-. aes'4-. | % 5
  aes'2 \breathe c''4-. d''4-. | % 6
  d''4-. c''4-. bes'4-. c''8-. bes'8-. | % 7
  b'2 aes'8-. g'8-. f'4-. \breathe | % 8
  \break
  \mark \default c''4-. bes'8-. aes'8-. bes'4-. c''4-. | % 9
  c''8-. bes'8-. c''4-. d''2 | % 10
  d''2. \breathe c''4-. | % 11
  b'4-. aes'8-. b'4-. b'4. | % 12
  c''4-.\< bes'4-. g'4-. aes'4-. | % 13
  aes'2 \breathe c''4-. d''4-. | % 14
  d''4-. c''4-. bes'4-. c''8-. bes'8-. | % 15
  b'2\! aes'8-. g'8-. f'4-. | % 16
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
  \mark \default g'4--\f g'2-- g'4-- | % 25
  aes'4-- aes'2-- aes'4-- | % 26
  bes'4-- bes'2-- \breathe bes'4-- | % 27
  d''4-- d''2-- d''4-- | % 28
  ees''4--\> ees''2-- ees''4-- | % 29
  f''4-- f''2-- \breathe f''4-- | % 30
  d''4--^\markup { \italic "rit." } d''2-- d''4-- | % 31
  ees''4--\!\mp ees''2-- ees''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 60" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \minor \tempo "Medium swing" 4 = 106 \mark \default aes''4\mf g''4 aes''2 | % 1
  e''2 g''4. aes''8 | % 2
  g''4 f''4 g''2 | % 3
  des''2 \breathe f''4. g''8 | % 4
  aes''2 aes''2 | % 5
  e''2 g''4. aes''8 | % 6
  c'''4 aes''4 g''2 \breathe | % 7
  f''1 | % 8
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
  \key f \minor \tempo "Più mosso" 4 = 114 \mark \default aes'4\f g'4 aes'2 | % 17
  e'2 g'4. aes'8 | % 18
  c''4 bes'4 c''2 | % 19
  g'2 bes'4. c''8 \breathe | % 20
  des''4\< c''4 des''2 | % 21
  aes'2 c''4. des''8 | % 22
  des''4 c''4 bes'2 | % 23
  c''1\! | % 24
  \break
  \mark \default r4 c''4-.\mf r4 c''4-. | % 25
  des''4.-- des''8-. r2 | % 26
  r4 e''4-. r4 e''4-. | % 27
  e''4.-- e''8-. r2 | % 28
  r4 f''4-.\> r4 f''4-. | % 29
  ees''4.-- ees''8-. r2 | % 30
  r4 c''4-.^\markup { \italic "rit." } r4 c''4-. | % 31
  c''4.--\!\mp c''8-. r2 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 61" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 61" opus = "The dotted rhythms bounce: play the short note short and light.  This piece uses dotted-eighth and sixteenth rhythms: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key aes \major \tempo "Allegro" 4. = 70 \mark \default aes'8\mf f'8 ees'8 f'4. | % 1
  g'4. bes'4. | % 2
  c''8 aes'8 g'8 aes'4. | % 3
  bes'4. des''4. | % 4
  aes'8 f'8 ees'8 f'4. \breathe | % 5
  g'4. bes'4. | % 6
  ees'8 f'8 aes'8 bes'4. | % 7
  aes'2. | % 8
  \break
  \mark \default aes'8\mp c''8 des''8 c''4. | % 9
  bes'4. g'4. \breathe | % 10
  g'8 bes'8 c''8 bes'4. | % 11
  aes'4. f'4. | % 12
  aes'8\< f'8 ees'8 f'4. | % 13
  bes'8 g'8 f'8 g'4. | % 14
  f'8 aes'8 bes'8 des''4. \breathe | % 15
  ees'2.\! | % 16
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
  \mark \default g'8\mf ees'8 des'8 ees'4. | % 25
  f'4. aes'4. | % 26
  aes'8 f'8 ees'8 f'4. | % 27
  g'4. bes'4. | % 28
  f'8\> f'8 ees'8 ees'4. \breathe | % 29
  des''8 c''8 c''8 bes'4. | % 30
  ees'4.^\markup { \italic "rit." } bes'4. | % 31
  aes'2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 62" opus = "Keep the accompaniment short and soft so the tune floats on top.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key c \minor \tempo "Tempo di valse" 4 = 108 \mark \default ees'2\mp f'8 g'8 | % 1
  ees'2. | % 2
  d'2 ees'8 f'8 | % 3
  d'2. | % 4
  ees'2 \breathe f'8 g'8 | % 5
  ees'2. | % 6
  g'2 b'8 d''8 | % 7
  c''2. | % 8
  \break
  \mark \default ees'2\mf d'8 c'8 | % 9
  ees'2. \breathe | % 10
  d''2 c''8 b'8 | % 11
  d''2. | % 12
  ees'2\< f'8 g'8 | % 13
  f'2 g'8 aes'8 | % 14
  ees'2 \breathe ees'8 f'8 | % 15
  g'2.\! | % 16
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
  \mark \default b'2. | % 25
  b'2. | % 26
  c''2. | % 27
  c''2. | % 28
  c''2.\> \breathe | % 29
  c''2. | % 30
  d''2^\markup { \italic "rit." } d''4 | % 31
  ees''2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 63" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 63" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses dotted-eighth and sixteenth rhythms: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key bes \major \tempo "Adagio" 4 = 60 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default f''2\mp d''4 | % 9
  d''4 ees''2 | % 10
  ees''2 \breathe d''4 | % 11
  c''2. | % 12
  d''2.\< | % 13
  d''2 \breathe ees''4 | % 14
  ees''2 g''4 | % 15
  f''2.\! | % 16
  \break
  \mark \default f''2\mf \breathe d''4 | % 17
  d''4 ees''2 | % 18
  ees''2 d''4 | % 19
  c''2. \breathe | % 20
  d''2.\< | % 21
  d''2 ees''4 | % 22
  ees''2 \breathe g''4 | % 23
  f''2.\! | % 24
  \break
  \mark \default bes''2.--\f | % 25
  bes''2.-- \breathe | % 26
  bes''2.-- | % 27
  a''2.-- | % 28
  bes''2.--\> \breathe | % 29
  bes''2.-- | % 30
  a''2.--^\markup { \italic "rit." } | % 31
  bes''2.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 64" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \major \tempo "Bossa nova" 4 = 104 \mark \default g'8-.\mf a'4-. g'4-. f'4-. d'8-. | % 1
  e'2. g'4-. | % 2
  b'8-. c''4-. b'4-. a'4-. f'8-. | % 3
  g'2. \breathe b'4-. | % 4
  g'8-. a'2 f'4-. d'8-. | % 5
  e'2. g'4-. | % 6
  g'8-. a'4-. b'4-. c''4-. d''8-. | % 7
  c''1 | % 8
  \break
  \key g \major \mark \default R1*4/4 | % 9
  R1*4/4 | % 10
  R1*4/4 | % 11
  R1*4/4 | % 12
  R1*4/4 | % 13
  R1*4/4 | % 14
  R1*4/4 | % 15
  R1*4/4 | % 16
  \break
  \key c \major \tempo "Più mosso" 4 = 112 \mark \default r8 e''8-. r8 e''8-. r8 e''8-. r8 e''8-. | % 17
  r8 e''8-. r8 e''8-. r4 e''4-. | % 18
  r8 d''8-. r8 d''8-. r8 d''8-. r8 d''8-. | % 19
  r8 e''8-. r8 e''8-. r4 e''4-. | % 20
  r8 d''8-.\< r8 d''8-. r8 d''8-. r8 d''8-. | % 21
  r8 d''8-. r8 d''8-. r4 d''4-. | % 22
  r8 c''8-. r8 c''8-. r8 c''8-. r8 c''8-. | % 23
  r8 d''8-.\! r8 d''8-. r4 d''4-. | % 24
  \break
  \mark \default f'8-.\f g'4-. f'4-. e'4-. c'8-. | % 25
  d'2. f'4-. | % 26
  g'8-. a'4-. g'4-. f'4-. d'8-. | % 27
  e'2. \breathe g'4-. | % 28
  a'8-.\> a'4-. g'4-. g'4-. g'8-. | % 29
  f'8-. g'4-. b'4-. c''4-. d''8-. | % 30
  g'2.^\markup { \italic "rit." } d''4-. | % 31
  c''1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 65" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 65" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted-eighth and sixteenth rhythms: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key g \minor \tempo "Allegretto" 4 = 98 \mark \default d''8-.\mp c''16-. a'16-. c''4-. bes'2 | % 1
  c''2 d''2 | % 2
  ees''2 d''2 | % 3
  d''2. \breathe ees''4-. | % 4
  d''2 d''2 | % 5
  c''8-. bes'4-. d''8-. ees''2 | % 6
  ees''2. c''4-. \breathe | % 7
  d''4-. c''2. | % 8
  \break
  \mark \default d''8-. c''16-. a'16-. c''4-. bes'2 | % 9
  c''2 d''2 | % 10
  ees''2 \breathe d''2 | % 11
  d''2. ees''4-. | % 12
  d''2\< d''2 | % 13
  c''8-. bes'4-. d''8-. ees''2 \breathe | % 14
  ees''2. c''4-. | % 15
  d''4-.\! c''2. | % 16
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
  \mark \default bes'4--\f bes'2-- bes'4-- | % 25
  a'4-- a'2-- a'4-- | % 26
  bes'4-- bes'2-- bes'4-- | % 27
  a'4-- a'2-- \breathe a'4-- | % 28
  bes'4--\> bes'2-- bes'4-- | % 29
  c''4-- c''2-- c''4-- | % 30
  d''4--^\markup { \italic "rit." } d''2-- d''4-- \breathe | % 31
  d''4--\!\mp d''2-- d''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 66" opus = "Play the off-beats lightly so the groove bounces.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \minor \tempo "Medium swing" 4 = 124 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 c''4-.\mp r4 c''4-. | % 9
  b'4.-- b'8-. r2 | % 10
  r4 c''4-. r4 c''4-. | % 11
  d''4.-- d''8-. r2 | % 12
  r4 c''4-.\< r4 c''4-. | % 13
  b'4.-- b'8-. r2 | % 14
  r4 a'4-. r4 a'4-. | % 15
  gis'4.--\! gis'8-. r2 | % 16
  \break
  \tempo "Più mosso" 4 = 133 \mark \default a'8\f b'4 a'8 c''2 | % 17
  b'8 c''4 d''8 b'2 | % 18
  c''8 d''4 c''8 e''2 | % 19
  d''8 e''4 f''8 d''2 | % 20
  e'8\< f'4 e'8 g'2 \breathe | % 21
  f'8 g'4 a'8 f'2 | % 22
  f'8 a'4 b'8 d''2 | % 23
  e'1\! | % 24
  \break
  \mark \default r4 a''4-.\mf r4 a''4-. | % 25
  a''4.-- a''8-. r2 | % 26
  r4 g''4-. r4 g''4-. | % 27
  g''4.-- g''8-. r2 | % 28
  r4 a''4-.\> r4 a''4-. | % 29
  b''4.-- b''8-. r2 | % 30
  r4 b''4-.^\markup { \italic "rit." } r4 b''4-. | % 31
  a''4.--\!\mp a''8-. r2 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 67" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 67" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  This piece uses dotted-eighth and sixteenth rhythms: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key f \major \tempo "Alla marcia" 4 = 100 \mark \default a''8-.\mf g''4-. g''8-. | % 1
  f''4. a''8-. | % 2
  c'''8-. bes''4-. bes''8-. | % 3
  a''4. c'''8-. | % 4
  a''8-. g''4-. g''8-. | % 5
  f''4. a''8-. | % 6
  c'''8-. a''4-. g''8-. \breathe | % 7
  f''2 | % 8
  \break
  \key c \major \mark \default e''8-.\f f''4-. f''8-. | % 9
  g''4. e''8-. | % 10
  d''8-. e''4-. e''8-. | % 11
  f''4. d''8-. | % 12
  e''8-.\< d''4-. d''8-. | % 13
  f''8-. e''4-. e''8-. \breathe | % 14
  a''8-. g''4-. f''8-. | % 15
  g''2\! | % 16
  \break
  \key f \major \mark \default R1*2/4 | % 17
  R1*2/4 | % 18
  R1*2/4 | % 19
  R1*2/4 | % 20
  R1*2/4 | % 21
  R1*2/4 | % 22
  R1*2/4 | % 23
  R1*2/4 | % 24
  \break
  \mark \default g'8-.\ff f'4-. f'8-. | % 25
  e'4. g'8-. | % 26
  a'8-. g'4-. g'8-. | % 27
  f'4. a'8-. | % 28
  d''8-.\> c''4-. c''8-. | % 29
  bes'8-. a'4-. g'8-. | % 30
  g'2^\markup { \italic "rit." } \breathe | % 31
  f'2\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 68" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \major \tempo "Moderato" 4 = 64 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g''1\mp | % 9
  g''4 e''4 fis''4 d''4 \breathe | % 10
  e''2 e''4 d''4 | % 11
  d''1 \breathe | % 12
  d''2\< e''2 | % 13
  e''2 fis''4 a''4 \breathe | % 14
  a''1 | % 15
  a''1\! \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default g''1\mf | % 17
  g''4 e''4 fis''4 d''4 | % 18
  e''2 \breathe e''4 d''4 | % 19
  d''1 | % 20
  d''2\< e''2 \breathe | % 21
  e''2 fis''4 a''4 | % 22
  a''1 | % 23
  a''1\! \breathe | % 24
  \break
  \mark \default b'4--\f b'2-- b'4-- | % 25
  c''4-- c''2-- c''4-- | % 26
  b'4-- b'2-- \breathe b'4-- | % 27
  d''4-- d''2-- d''4-- | % 28
  b'4--\> b'2-- b'4-- \breathe | % 29
  c''4-- c''2-- c''4-- | % 30
  d''4--^\markup { \italic "rit." } d''2-- d''4-- | % 31
  b'4--\!\mp b'2-- \breathe b'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 69" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 69" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted-eighth and sixteenth rhythms: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key e \minor \tempo "Moderato" 4 = 100 \mark \default e'4-.\mp e'4-. e'4-. g'8-. a'8-. | % 1
  a'16-. b'16-. c''8-. a'4-. g'2 | % 2
  fis'4-. g'4-. e'8-. e'16-. e'16-. fis'4-. | % 3
  fis'2. \breathe a'4-. | % 4
  b'4-. a'4-. b'2 | % 5
  a'4-. g'4-. e'2 | % 6
  fis'8-. g'4-. a'8-. b'2 \breathe | % 7
  b'8-. a'8-. b'4-. dis''2 | % 8
  \break
  \mark \default e'4-. e'4-. e'4-. g'8-. a'8-. | % 9
  a'16-. b'16-. c''8-. a'4-. g'2 | % 10
  fis'4-. g'4-. e'8-. e'16-. e'16-. fis'4-. \breathe | % 11
  fis'2. a'4-. | % 12
  b'4-.\< a'4-. b'2 | % 13
  a'4-. g'4-. e'2 | % 14
  fis'8-. g'4-. a'8-. b'2 \breathe | % 15
  b'8-.\! a'8-. b'4-. dis''2 | % 16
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
  \mark \default b'4--\f b'2-- b'4-- | % 25
  c''4-- c''2-- c''4-- | % 26
  d''4-- d''2-- d''4-- | % 27
  dis''4-- dis''2-- \breathe dis''4-- | % 28
  e''4--\> e''2-- e''4-- | % 29
  e''4-- e''2-- e''4-- | % 30
  dis''4--^\markup { \italic "rit." } dis''2-- dis''4-- \breathe | % 31
  e''4--\!\mp e''2-- e''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 70" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key ees \major \tempo "Moderato waltz" 4 = 116 \mark \default g''2\mp aes''4 | % 1
  bes''8 aes''4 g''4 bes''8 | % 2
  f''2 g''4 | % 3
  aes''8 g''4 f''4 aes''8 | % 4
  g''2 aes''4 \breathe | % 5
  bes''8 aes''4 g''4 bes''8 | % 6
  bes''2 f''4 | % 7
  ees''2. | % 8
  \break
  \key bes \major \mark \default R1*3/4 | % 9
  R1*3/4 | % 10
  R1*3/4 | % 11
  R1*3/4 | % 12
  R1*3/4 | % 13
  R1*3/4 | % 14
  R1*3/4 | % 15
  R1*3/4 | % 16
  \break
  \key ees \major \tempo "Più mosso" 4 = 125 \mark \default r4 g''4-.\f g''4-. | % 17
  r4 g''4-. g''4-. | % 18
  r4 g''4-. g''4-. | % 19
  r4 g''4-. g''4-. | % 20
  r4 ees''4-.\< ees''4-. | % 21
  r4 ees''4-. ees''4-. | % 22
  r4 f''4-. f''4-. | % 23
  r4 d''4-.\! d''4-. | % 24
  \break
  \mark \default f''2\mf g''4 | % 25
  aes''8 g''4 f''4 aes''8 | % 26
  g''2 aes''4 | % 27
  bes''8 aes''4 g''4 bes''8 | % 28
  c'''2\> \breathe bes''4 | % 29
  aes''2 f''4 | % 30
  bes''2^\markup { \italic "rit." } f''4 | % 31
  ees''2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 71" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 71" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \major \tempo "Rhumba" 4 = 102 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r8 b'8-.\mp r8 b'8-. r8 b'8-. r8 b'8-. | % 9
  r8 c''8-. r8 c''8-. r4 c''4-. | % 10
  r8 d''8-. r8 d''8-. r8 d''8-. r8 d''8-. | % 11
  r8 b'8-. r8 b'8-. r4 b'4-. | % 12
  r8 b'8-.\< r8 b'8-. r8 b'8-. r8 b'8-. | % 13
  r8 e''8-. r8 e''8-. r4 e''4-. | % 14
  r8 d''8-. r8 d''8-. r8 d''8-. r8 d''8-. | % 15
  r8 d''8-.\! r8 d''8-. r4 d''4-. | % 16
  \break
  \mark \default b'4-.\mf d''8-. c''8-. d''4-. b'4-. | % 17
  c''4-. d''8-. e''4-. d''4. | % 18
  d''4-. fis''8-. e''8-. fis''4-. d''4-. \breathe | % 19
  e''4-. fis''8-. g''4-. fis''4. | % 20
  fis'4-.\< a'8-. g'8-. a'4-. fis'4-. | % 21
  g'4-. a'8-. b'4-. a'4. | % 22
  e'4-. fis'8-. g'8-. b'4-. c''4-. \breathe | % 23
  d''1\! | % 24
  \break
  \mark \default r8 b''8-.\f r8 b''8-. r8 b''8-. r8 b''8-. | % 25
  r8 b''8-. r8 b''8-. r4 b''4-. | % 26
  r8 a''8-. r8 a''8-. r8 a''8-. r8 a''8-. | % 27
  r8 a''8-. r8 a''8-. r4 a''4-. | % 28
  r8 g''8-.\> r8 g''8-. r8 g''8-. r8 g''8-. | % 29
  r8 a''8-. r8 a''8-. r4 a''4-. | % 30
  r8 a''8-.^\markup { \italic "rit." } r8 a''8-. r8 a''8-. r8 a''8-. | % 31
  r8 b''8-.\!\mp r8 b''8-. r4 b''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 72" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key e \minor \tempo "Driving rock" 4 = 126 \mark \default g''2->\mf b''2 | % 1
  g''4.-> e''8 g''2 | % 2
  fis''2-> a''2 | % 3
  fis''4.-> dis''8 fis''2 \breathe | % 4
  g''2-> b''2 | % 5
  g''4.-> e''8 g''2 | % 6
  b''2-> fis''2 | % 7
  e''1-> \breathe | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 126 \mark \default g''2->\mp e''4 | % 9
  g''4.-> b''8 g''4 | % 10
  fis''2-> d''4 | % 11
  fis''4.-> a''8 fis''4 | % 12
  g''2->\< b''4 | % 13
  a''2-> \breathe c'''4 | % 14
  c'''2-> a''4 | % 15
  b''2.->\! | % 16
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
  \mark \default g''1->\ff | % 25
  b''1-> | % 26
  fis''1-> | % 27
  a''1-> | % 28
  c'''2->\> \breathe b''2 | % 29
  a''2-> fis''2 | % 30
  b''2.->^\markup { \italic "rit." } fis''4 | % 31
  e''1->\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 73" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 73" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Andante" 4 = 62 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default f''2\mp g''4 f''4 | % 9
  f''1 \breathe | % 10
  g''2 a''4 f''4 | % 11
  f''2 ees''2 \breathe | % 12
  ees''2\< f''4 a''4 | % 13
  bes''1 \breathe | % 14
  bes''4 g''4 g''4 f''4 | % 15
  f''4\! g''4 a''2 \breathe | % 16
  \break
  \mark \default f''2\mf g''4 f''4 | % 17
  f''1 \breathe | % 18
  g''2 a''4 f''4 | % 19
  f''2 ees''2 \breathe | % 20
  ees''2\< f''4 a''4 | % 21
  bes''1 \breathe | % 22
  bes''4 g''4 g''4 f''4 | % 23
  f''4\! g''4 a''2 \breathe | % 24
  \break
  \mark \default f''4--\f f''2-- f''4-- | % 25
  f''4-- f''2-- f''4-- \breathe | % 26
  g''4-- g''2-- g''4-- | % 27
  f''4-- f''2-- f''4-- \breathe | % 28
  ees''4--\> ees''2-- ees''4-- | % 29
  d''4-- d''2-- d''4-- \breathe | % 30
  c''4--^\markup { \italic "rit." } c''2-- c''4-- | % 31
  d''4--\!\mp d''2-- d''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 74" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \major \tempo "Tempo di marcia" 4 = 112 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key g \major \mark \default d''4.\f fis''8-. d''2 | % 9
  fis''8-. e''16-. g''16-. fis''4-. d''2 | % 10
  c''4. e''8-. c''2 | % 11
  e''8-. d''16-. fis''16-. e''4-. c''2 \breathe | % 12
  d''4.\< b'8-. d''2 | % 13
  e''4. c''8-. e''2 | % 14
  e''4. d''8-. c''2 | % 15
  d''1\! \breathe | % 16
  \break
  \key c \major \tempo "Più mosso" 4 = 120 \mark \default g'4. e'8-. g'2 | % 17
  e'8-. f'16-. d'16-. e'4-. g'2 | % 18
  b'4. g'8-. b'2 | % 19
  g'8-. a'16-. f'16-. g'4-. b'2 \breathe | % 20
  d''4.\< b'8-. d''2 | % 21
  b'8-. c''16-. a'16-. b'4-. d''2 | % 22
  a'4. g'8-. f'2 | % 23
  g'1\! | % 24
  \break
  \mark \default r4 e''4-.\ff r4 e''4-. | % 25
  r4 e''4-. r4 e''4-. | % 26
  r4 f''4-. r4 f''4-. | % 27
  r4 f''4-. r4 f''4-. | % 28
  r4 f''4-.\> r4 f''4-. | % 29
  r4 f''4-. r4 f''4-. | % 30
  r4 d''4-.^\markup { \italic "rit." } r4 d''4-. | % 31
  r4 e''4-.\!\mp r4 e''4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 75" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 75" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \minor \tempo "Moderato" 4 = 88 \mark \default bes'8.-.\mp d''16-. ees''4-. c''2 | % 1
  c''8-. ees''8-. ees''4-. f''2 | % 2
  f''2 f''4-. ees''4-. \breathe | % 3
  d''2 bes'8-. d''8-. c''4-. | % 4
  bes'16-. c''16-. d''8-. c''4-. a'2 | % 5
  g'4. f'8-. f'2 \breathe | % 6
  f'16-. g'16-. bes'8-. d''4-. d''2 | % 7
  d''2. ees''4-. | % 8
  \break
  \mark \default bes'8.-. d''16-. ees''4-. c''2 \breathe | % 9
  c''8-. ees''8-. ees''4-. f''2 | % 10
  f''2 f''4-. ees''4-. | % 11
  d''2 bes'8-. d''8-. c''4-. \breathe | % 12
  bes'16-.\< c''16-. d''8-. c''4-. a'2 | % 13
  g'4. f'8-. f'2 | % 14
  f'16-. g'16-. bes'8-. d''4-. d''2 \breathe | % 15
  d''2.\! ees''4-. | % 16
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
  \mark \default d''4--\f d''2-- d''4-- | % 25
  ees''4-- ees''2-- ees''4-- | % 26
  f''4-- f''2-- f''4-- \breathe | % 27
  fis''4-- fis''2-- fis''4-- | % 28
  g''4--\> g''2-- g''4-- | % 29
  g''4-- g''2-- g''4-- \breathe | % 30
  fis''4--^\markup { \italic "rit." } fis''2-- fis''4-- | % 31
  g''4--\!\mp g''2-- g''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 76" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key a \minor \tempo "Moderato waltz" 4 = 116 \mark \default e''4\mp f''4 g''8 a''8 | % 1
  b''2 b''4 | % 2
  f''4 g''4 a''8 b''8 | % 3
  c'''2 c'''4 | % 4
  e''2 g''8 a''8 \breathe | % 5
  b''2 b''4 | % 6
  e''4 f''4 a''8 b''8 | % 7
  a''2. | % 8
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
  \tempo "Più mosso" 4 = 125 \mark \default e'4\f f'4 g'8 a'8 | % 17
  b'2 b'4 | % 18
  g'4 a'4 b'8 c''8 | % 19
  d''2 d''4 | % 20
  b'4\< c''4 d''8 e''8 | % 21
  f''2 \breathe f''4 | % 22
  f'4 a'4 b'8 d''8 | % 23
  e'2.\! | % 24
  \break
  \mark \default b''4\mf b''2 | % 25
  a''2 a''4 | % 26
  a''4 a''2 \breathe | % 27
  gis''2 gis''4 | % 28
  f''4\> f''2 | % 29
  f''4 f''2 | % 30
  e''2^\markup { \italic "rit." } e''4 | % 31
  e''2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 77" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 77" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key ees \major \tempo "Moderato" 2 = 52 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \key bes \major \mark \default bes''4--\mp bes''2-- bes''4-- | % 9
  bes''4-- bes''2-- bes''4-- | % 10
  a''4-- a''2-- a''4-- | % 11
  a''4-- a''2-- \breathe a''4-- | % 12
  bes''4--\< bes''2-- bes''4-- | % 13
  bes''4-- bes''2-- bes''4-- | % 14
  bes''4-- bes''2-- bes''4-- | % 15
  bes''4--\! bes''2-- \breathe bes''4-- | % 16
  \break
  \key ees \major \mark \default g'8->\f aes'4 g'8 bes'2 | % 17
  d''2-> bes'2 | % 18
  bes'8-> c''4 bes'8 d''2 | % 19
  f''2-> \breathe d''2 | % 20
  d'8->\< ees'4 d'8 f'2 | % 21
  aes'2-> f'2 | % 22
  c''8-> bes'4 bes'8 aes'2 \breathe | % 23
  bes'1->\! | % 24
  \break
  \mark \default r4 g''4-.\ff r4 g''4-. | % 25
  r4 g''4-. r4 g''4-. | % 26
  r4 aes''4-. r4 aes''4-. | % 27
  r4 aes''4-. r4 aes''4-. | % 28
  r4 aes''4-.\> r4 aes''4-. | % 29
  r4 aes''4-. r4 aes''4-. | % 30
  r4 f''4-.^\markup { \italic "rit." } r4 f''4-. | % 31
  r4 g''4-.\!\mp r4 g''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 78" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key aes \major \tempo "Adagio" 4 = 58 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default c''2\mp c''4 | % 9
  des''2 c''4 | % 10
  c''4 ees''2 \breathe | % 11
  ees''2 g''4 | % 12
  aes''2\< g''4 | % 13
  f''2. \breathe | % 14
  f''4 ees''2 | % 15
  ees''2.\! | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default c''2\mf \breathe c''4 | % 17
  des''2 c''4 | % 18
  c''4 ees''2 | % 19
  ees''2 \breathe g''4 | % 20
  aes''2\< g''4 | % 21
  f''2. | % 22
  f''4 ees''2 \breathe | % 23
  ees''2.\! | % 24
  \break
  \mark \default aes'2.--\f | % 25
  aes'2.-- \breathe | % 26
  aes'2.-- | % 27
  bes'2.-- | % 28
  c''2.--\> \breathe | % 29
  des''2.-- | % 30
  ees''2.--^\markup { \italic "rit." } | % 31
  c''2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 79" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 79" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \minor \tempo "Allegro" 4 = 90 \mark \default g'8.-.\mp aes'16-. c''4-. c''2 | % 1
  c''2 bes'4. c''8-. | % 2
  c''2 d''2 \breathe | % 3
  d''2 c''4. b'8-. | % 4
  c''4-. bes'4-. aes'8-. c''16-. bes'16-. c''4-. | % 5
  c''8-. d''4-. ees''8-. d''2 \breathe | % 6
  c''8-. bes'4-. aes'8-. g'2 | % 7
  g'4-. aes'4-. b'4-. d''4-. | % 8
  \break
  \mark \default g'8.-. aes'16-. c''4-. c''2 \breathe | % 9
  c''2 bes'4. c''8-. | % 10
  c''2 d''2 | % 11
  d''2 c''4. b'8-. \breathe | % 12
  c''4-.\< bes'4-. aes'8-. c''16-. bes'16-. c''4-. | % 13
  c''8-. d''4-. ees''8-. d''2 | % 14
  c''8-. bes'4-. aes'8-. g'2 \breathe | % 15
  g'4-.\! aes'4-. b'4-. d''4-. | % 16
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
  \mark \default c'''4--\f c'''2-- c'''4-- | % 25
  c'''4-- c'''2-- c'''4-- | % 26
  c'''4-- c'''2-- c'''4-- \breathe | % 27
  b''4-- b''2-- b''4-- | % 28
  c'''4--\> c'''2-- c'''4-- | % 29
  c'''4-- c'''2-- c'''4-- \breathe | % 30
  b''4--^\markup { \italic "rit." } b''2-- b''4-- | % 31
  c'''4--\!\mp c'''2-- c'''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 80" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \minor \tempo "Straight eighths" 4 = 126 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key f \major \mark \default c''8->\mp bes'4 a'4 g'4 bes'8 | % 9
  a'2.-> c''4 | % 10
  bes'8-> a'4 g'4 f'4 a'8 | % 11
  g'2.-> bes'4 \breathe | % 12
  c''8->\< d''4 e''4 f''4 d''8 | % 13
  d''8-> e''4 f''4 g''4 e''8 | % 14
  d''8-> c''4 c''4 c''4 bes'8 | % 15
  c''1->\! \breathe | % 16
  \break
  \key d \minor \tempo "Più mosso" 4 = 136 \mark \default a'8->\f bes'4 c''4 d''4 bes'8 | % 17
  c''2.-> a'4 | % 18
  c''8-> d''4 e''4 f''4 d''8 | % 19
  e''2.-> c''4 | % 20
  e'8->\< f'4 g'4 a'4 f'8 \breathe | % 21
  g'2.-> e'4 | % 22
  bes'8-> a'4 a'4 a'4 g'8 | % 23
  a'1->\! | % 24
  \break
  \mark \default r4 bes'4->\ff r4 bes'4-> | % 25
  r4 g'4-> r4 g'4-> | % 26
  r4 a'4-> r4 a'4-> | % 27
  r4 a'4-> r4 a'8-> a'8-> | % 28
  r4 d''4->\> r4 d''4-> | % 29
  r4 d''4-> r4 d''4-> | % 30
  r4 cis''4->^\markup { \italic "rit." } r4 cis''4-> | % 31
  r4 d''4->\!\mp r4 d''8-> d''8-> | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 81" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 81" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key c \minor \tempo "March" 4 = 108 \mark \default ees'4.\mf g'8-. bes'2 | % 1
  c''8-. bes'8-. g'4-. ees'2 | % 2
  f'4. aes'8-. c''2 | % 3
  d''8-. c''8-. aes'4-. f'2 \breathe | % 4
  ees'4. g'8-. bes'4-. bes'4-. | % 5
  c''8-. bes'8-. g'4-. ees'2 | % 6
  g'4. b'8-. d''2 | % 7
  c''1 | % 8
  \break
  \key ees \major \mark \default R1*2/2 | % 9
  R1*2/2 | % 10
  R1*2/2 | % 11
  R1*2/2 | % 12
  R1*2/2 | % 13
  R1*2/2 | % 14
  R1*2/2 | % 15
  R1*2/2 | % 16
  \break
  \key c \minor \mark \default ees'4.\f g'8-. bes'2 | % 17
  c''8-. bes'8-. g'4-. ees'2 | % 18
  g'4. b'8-. d''2 | % 19
  ees''8-. d''8-. bes'4-. g'2 \breathe | % 20
  aes'4.\< c''8-. ees''2 | % 21
  f''8-. ees''8-. c''4-. aes'2 | % 22
  aes'4. g'8-. f'2 | % 23
  g'1\! | % 24
  \break
  \mark \default r4 ees''4-.\ff r4 ees''4-. | % 25
  r4 ees''4-. r4 ees''4-. | % 26
  r4 d''4-. r4 d''4-. | % 27
  r4 c''4-. r4 c''4-. | % 28
  r4 c''4-.\> r4 c''4-. | % 29
  r4 d''4-. r4 d''4-. | % 30
  r4 d''4-.^\markup { \italic "rit." } r4 d''4-. | % 31
  r4 ees''4-.\!\mp r4 ees''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 82" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \minor \tempo "Allegro moderato" 4 = 100 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 100 \mark \default r4 cis''4-.\mp cis''4-. | % 9
  r4 d''4-. d''4-. | % 10
  r4 d''4-. d''4-. | % 11
  r4 cis''4-. cis''4-. | % 12
  r4 d''4-.\< d''4-. | % 13
  r4 d''4-. d''4-. | % 14
  r4 d''4-. d''4-. | % 15
  r4 cis''4-.\! cis''4-. | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 108 \mark \default a'4-.\mf g'4-. a'4. a'8-. | % 17
  c''2. a'4-. | % 18
  c''4-. bes'4-. c''4. c''8-. \breathe | % 19
  e''2. c''4-. | % 20
  d''4-.\< c''4-. d''4. d''8-. | % 21
  f''2. d''4-. | % 22
  bes'4-. a'4-. a'4. g'8-. \breathe | % 23
  a'1\! | % 24
  \break
  \mark \default a'1--\f | % 25
  a'1-- | % 26
  bes'1-- \breathe | % 27
  bes'1-- | % 28
  bes'1--\> | % 29
  bes'1-- | % 30
  cis''1--^\markup { \italic "rit." } \breathe | % 31
  d''1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 83" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 83" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key f \major \tempo "Moderato" 4 = 60 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default c''2.\mp | % 9
  d''4 f''2 | % 10
  f''2. \breathe | % 11
  e''4 g''4 f''4 | % 12
  f''2\< g''4 | % 13
  f''4 e''2 \breathe | % 14
  d''4 e''2 | % 15
  e''2.\! | % 16
  \break
  \mark \default c''2.\mf \breathe | % 17
  d''4 f''2 | % 18
  f''2. | % 19
  e''4 g''4 f''4 \breathe | % 20
  f''2\< g''4 | % 21
  f''4 e''2 | % 22
  d''4 e''2 \breathe | % 23
  e''2.\! | % 24
  \break
  \mark \default a'2.--\f | % 25
  d''2.-- \breathe | % 26
  d''2.-- | % 27
  c''2.-- | % 28
  c''2.--\> \breathe | % 29
  bes'2.-- | % 30
  c''2.--^\markup { \italic "rit." } | % 31
  c''2.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 84" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key d \major \tempo "Maestoso" 2 = 52 \mark \default fis'2.->\f g'4 | % 1
  a'8-> a'16 g'16 a'4 fis'2 | % 2
  a'2.-> b'4 | % 3
  cis''8-> cis''16 b'16 cis''4 a'2 \breathe | % 4
  fis'2.-> g'4 | % 5
  a'8-> a'16 g'16 a'4 fis'2 | % 6
  a'2.-> e'4 | % 7
  d''1-> \breathe | % 8
  \break
  \key a \major \mark \default cis''2.->\mp b'4 | % 9
  a'8-> a'16 b'16 a'4 cis''2 | % 10
  b'2.-> a'4 | % 11
  gis'8-> gis'16 a'16 gis'4 b'2 \breathe | % 12
  cis''2.->\< d''4 | % 13
  d''2.-> e''4 | % 14
  fis''2.-> d''4 | % 15
  e''1->\! | % 16
  \break
  \key d \major \tempo "Più mosso" 2 = 56 \mark \default R1*2/2 | % 17
  R1*2/2 | % 18
  R1*2/2 | % 19
  R1*2/2 | % 20
  R1*2/2 | % 21
  R1*2/2 | % 22
  R1*2/2 | % 23
  R1*2/2 | % 24
  \break
  \mark \default r4 g''4-.\ff r4 g''4-. | % 25
  r4 e''4-. r4 e''4-. | % 26
  r4 d''4-. r4 d''4-. | % 27
  r4 cis''4-. r4 cis''4-. | % 28
  r4 b'4-.\> r4 b'4-. | % 29
  r4 b'4-. r4 b'4-. | % 30
  r4 cis''4-.^\markup { \italic "rit." } r4 cis''4-. | % 31
  r4 d''4-.\!\mp r4 d''4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 85" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 85" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key e \minor \tempo "Allegro" 4 = 92 \mark \default g'8-.\mp a'16-. fis'16-. g'4-. fis'2 | % 1
  fis'4-. a'4-. b'4. g'8-. | % 2
  g'8-. fis'4-. a'8-. b'2 \breathe | % 3
  b'8-. c''8-. b'4-. a'2 | % 4
  b'4-. c''4-. b'8-. c''8-. d''4-. | % 5
  d''4-. c''4-. e''8-. d''8-. e''4-. \breathe | % 6
  e''4-. d''4-. e''8-. d''16-. b'16-. g'4-. | % 7
  fis'4-. g'8-. a'4-. g'4. | % 8
  \break
  \mark \default g'8-. a'16-. fis'16-. g'4-. fis'2 \breathe | % 9
  fis'4-. a'4-. b'4. g'8-. | % 10
  g'8-. fis'4-. a'8-. b'2 | % 11
  b'8-. c''8-. b'4-. a'2 \breathe | % 12
  b'4-.\< c''4-. b'8-. c''8-. d''4-. | % 13
  d''4-. c''4-. e''8-. d''8-. e''4-. | % 14
  e''4-. d''4-. e''8-. d''16-. b'16-. g'4-. \breathe | % 15
  fis'4-.\! g'8-. a'4-. g'4. | % 16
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
  \mark \default b'4--\f b'2-- b'4-- | % 25
  d''4-- d''2-- d''4-- | % 26
  e''4-- e''2-- e''4-- \breathe | % 27
  dis''4-- dis''2-- dis''4-- | % 28
  e''4--\> e''2-- e''4-- | % 29
  c''4-- c''2-- c''4-- \breathe | % 30
  b'4--^\markup { \italic "rit." } b'2-- b'4-- | % 31
  b'4--\!\mp b'2-- b'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 86" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Rhumba" 4 = 114 \mark \default f''2.\mf ees''4-. | % 1
  d''8.-. f''16-. a''4-. f''2 | % 2
  a''2. g''4-. | % 3
  f''8.-. a''16-. c'''4-. a''2 \breathe | % 4
  f''2. ees''4-. | % 5
  d''8.-. f''16-. a''4-. f''2 | % 6
  f''2. c'''4-. | % 7
  bes''1 | % 8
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
  \tempo "Più mosso" 4 = 123 \mark \default r8 d''8-. r8 d''8-. r8 d''8-. r8 d''8-. | % 17
  r8 d''8-. r8 d''8-. r4 d''4-. | % 18
  r8 c''8-. r8 c''8-. r8 c''8-. r8 c''8-. | % 19
  r8 c''8-. r8 c''8-. r4 c''4-. | % 20
  r8 d''8-.\< r8 d''8-. r8 d''8-. r8 d''8-. | % 21
  r8 d''8-. r8 d''8-. r4 d''4-. | % 22
  r8 ees''8-. r8 ees''8-. r8 ees''8-. r8 ees''8-. | % 23
  r8 f''8-.\! r8 f''8-. r4 f''4-. | % 24
  \break
  \mark \default ees''2.\f d''4-. | % 25
  c''8.-. ees''16-. g''4-. ees''2 | % 26
  f''2. ees''4-. | % 27
  d''8.-. f''16-. a''4-. f''2 \breathe | % 28
  g''2.\> f''4-. | % 29
  ees''2. c'''4-. | % 30
  f''2.^\markup { \italic "rit." } c'''4-. | % 31
  bes''1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 87" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 87" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \major \tempo "Driving rock" 4 = 112 \mark \default g'8->\mf e'8 d'4 e'2 | % 1
  f'4.-> g'8 a'4 g'4 | % 2
  a'8-> f'8 e'4 f'2 | % 3
  g'4.-> a'8 b'4 a'4 \breathe | % 4
  g'8-> e'8 d'4 e'2 | % 5
  f'4.-> g'8 a'4 g'4 | % 6
  g'8-> a'8 c''4 d''2 | % 7
  c''1-> | % 8
  \break
  \key g \major \mark \default R1*4/4 | % 9
  R1*4/4 | % 10
  R1*4/4 | % 11
  R1*4/4 | % 12
  R1*4/4 | % 13
  R1*4/4 | % 14
  R1*4/4 | % 15
  R1*4/4 | % 16
  \break
  \key c \major \mark \default g'8->\f e'8 d'4 e'2 | % 17
  f'4.-> g'8 a'4 g'4 | % 18
  b'8-> g'8 f'4 g'2 | % 19
  a'4.-> b'8 c''4 b'4 \breathe | % 20
  c''8->\< a'8 g'4 a'2 | % 21
  b'4.-> c''8 d''4 c''4 | % 22
  a'8-> g'8 g'4 f'2 | % 23
  g'1->\! | % 24
  \break
  \mark \default r4 b'4->\ff r4 b'4-> | % 25
  r4 c''4-> r4 c''4-> | % 26
  r4 c''4-> r4 c''4-> | % 27
  r4 d''4-> r4 d''8-> d''8-> | % 28
  r4 c''4->\> r4 c''4-> | % 29
  r4 d''4-> r4 d''4-> | % 30
  r4 d''4->^\markup { \italic "rit." } r4 d''4-> | % 31
  r4 e''4->\!\mp r4 e''8-> e''8-> | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 88" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \minor \tempo "Andante" 4 = 66 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g''1\mp | % 9
  g''4 ees''4 d''2 | % 10
  c''2 \breathe d''2 | % 11
  d''1 | % 12
  ees''2\< d''4 ees''4 \breathe | % 13
  ees''2 d''4 ees''4 | % 14
  fis''4 a''4 fis''4 fis''4 | % 15
  fis''2\! \breathe d''2 | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default g''1\mf | % 17
  g''4 ees''4 d''2 \breathe | % 18
  c''2 d''2 | % 19
  d''1 | % 20
  ees''2\< \breathe d''4 ees''4 | % 21
  ees''2 d''4 ees''4 | % 22
  fis''4 a''4 fis''4 fis''4 \breathe | % 23
  fis''2\! d''2 | % 24
  \break
  \mark \default bes''4--\f bes''2-- bes''4-- | % 25
  c'''4-- c'''2-- \breathe c'''4-- | % 26
  a''4-- a''2-- a''4-- | % 27
  bes''4-- bes''2-- bes''4-- \breathe | % 28
  g''4--\> g''2-- g''4-- | % 29
  g''4-- g''2-- g''4-- | % 30
  fis''4--^\markup { \italic "rit." } fis''2-- \breathe fis''4-- | % 31
  bes''4--\!\mp bes''2-- bes''4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 89" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 89" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key b \minor \tempo "Allegretto" 4 = 86 \mark \default b'2\mp d''2 | % 1
  d''4-. b'8-. a'4-. b'4. | % 2
  b'8-. b'16-. a'16-. b'4-. d''2 \breathe | % 3
  cis''4-. b'4-. cis''8-. e''8-. d''4-. | % 4
  d''2 cis''4. a'8-. | % 5
  b'2 cis''2 \breathe | % 6
  b'8-. cis''4-. d''8-. fis''2 | % 7
  fis''2 g''2 | % 8
  \break
  \mark \default b'2 d''2 \breathe | % 9
  d''4-. b'8-. a'4-. b'4. | % 10
  b'8-. b'16-. a'16-. b'4-. d''2 | % 11
  cis''4-. b'4-. cis''8-. e''8-. d''4-. \breathe | % 12
  d''2\< cis''4. a'8-. | % 13
  b'2 cis''2 | % 14
  b'8-. cis''4-. d''8-. fis''2 \breathe | % 15
  fis''2\! g''2 | % 16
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
  \mark \default b''4--\f b''2-- b''4-- | % 25
  b''4-- b''2-- b''4-- | % 26
  b''4-- b''2-- \breathe b''4-- | % 27
  ais''4-- ais''2-- ais''4-- | % 28
  b''4--\> b''2-- b''4-- | % 29
  b''4-- b''2-- \breathe b''4-- | % 30
  ais''4--^\markup { \italic "rit." } ais''2-- ais''4-- | % 31
  b''4--\!\mp b''2-- b''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 90" opus = "Short notes, bright sound: do not let the tempo drag.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Allegretto" 4 = 106 \mark \default bes'8-.\mf g'8-. f'4-. g'2 | % 1
  aes'4. bes'8-. c''4-. bes'4-. | % 2
  c''8-. aes'8-. g'4-. aes'2 | % 3
  bes'4. c''8-. d''4-. c''4-. \breathe | % 4
  bes'8-. g'8-. f'4-. g'2 | % 5
  aes'4. bes'8-. c''4-. bes'4-. | % 6
  bes'8-. aes'8-. g'4-. f'2 | % 7
  ees''1 \breathe | % 8
  \break
  \key bes \major \mark \default f'8-.\mp a'8-. bes'4-. a'2 | % 9
  g'4. f'8-. ees'4-. f'4-. | % 10
  ees'8-. g'8-. a'4-. g'2 | % 11
  f'4. ees'8-. d'4-. ees'4-. \breathe | % 12
  f''8-.\< d''8-. c''4-. d''2 | % 13
  g''8-. ees''8-. d''4-. ees''2 | % 14
  g''8-. f''8-. f''4-. ees''2 | % 15
  f''1\! | % 16
  \break
  \key ees \major \tempo "Più mosso" 4 = 114 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default bes'1--\f | % 25
  bes'1-- | % 26
  c''1-- | % 27
  c''1-- \breathe | % 28
  c''1--\> | % 29
  c''1-- | % 30
  d''1--^\markup { \italic "rit." } | % 31
  ees''1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 91" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 91" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key e \minor \tempo "Alla marcia" 4 = 106 \mark \default b''4.\mf a''8-. | % 1
  b''8-. c'''8-. b''4-. | % 2
  c'''4. b''8-. | % 3
  c'''8-. d'''8-. c'''4-. | % 4
  b''4. a''8-. | % 5
  b''8-. c'''8-. b''4-. | % 6
  b''4. fis''8-. \breathe | % 7
  e''2 | % 8
  \break
  \key g \major \mark \default R1*2/4 | % 9
  R1*2/4 | % 10
  R1*2/4 | % 11
  R1*2/4 | % 12
  R1*2/4 | % 13
  R1*2/4 | % 14
  R1*2/4 | % 15
  R1*2/4 | % 16
  \break
  \key e \minor \mark \default r8 g''8-.\f r8 g''8-. | % 17
  r8 g''8-. r8 g''8-. | % 18
  r8 fis''8-. r8 fis''8-. | % 19
  r8 g''8-. r8 g''8-. | % 20
  r8 e''8-.\< r8 e''8-. | % 21
  r8 e''8-. r8 e''8-. | % 22
  r8 e''8-. r8 e''8-. | % 23
  r8 dis''8-.\! r8 dis''8-. \breathe | % 24
  \break
  \mark \default a''4.\ff g''8-. | % 25
  a''8-. b''8-. a''4-. | % 26
  b''4. a''8-. | % 27
  b''8-. c'''8-. b''4-. | % 28
  c'''4.\> b''8-. | % 29
  a''4. fis''8-. | % 30
  fis''2^\markup { \italic "rit." } \breathe | % 31
  e''2\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 92" opus = "Short notes, bright sound: do not let the tempo drag.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \minor \tempo "Vivace" 4 = 110 \mark \default e''2.\mf f''4-. | % 1
  gis''4. f''8-. e''2 | % 2
  f''2. g''4-. | % 3
  a''4. g''8-. f''2 \breathe | % 4
  e''2. f''4-. | % 5
  gis''4. f''8-. e''2 | % 6
  e''2. b''4-. | % 7
  a''1 | % 8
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
  \time 4/4 \tempo "Più mosso" 4 = 118 \mark \default e''2. f''4-. | % 17
  g''4. f''8-. e''2 | % 18
  g''2. a''4-. | % 19
  b''4. a''8-. gis''2 \breathe | % 20
  a''2.\< b''4-. | % 21
  c'''4. b''8-. a''2 | % 22
  f''2. d'''4-. | % 23
  e''1\! \breathe | % 24
  \break
  \mark \default a''1--\f | % 25
  a''1-- | % 26
  a''1-- | % 27
  b''1-- \breathe | % 28
  a''1--\> | % 29
  a''1-- | % 30
  gis''1--^\markup { \italic "rit." } | % 31
  a''1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 93" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 93" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Adagio" 4 = 62 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default c''4\mp d''4 e''2 | % 9
  f''2 f''4 g''4 \breathe | % 10
  a''4 bes''4 c'''2 | % 11
  c'''1 \breathe | % 12
  c'''2\< a''4 bes''4 | % 13
  bes''2 g''2 \breathe | % 14
  g''4 a''4 c'''2 | % 15
  c'''2\! a''2 \breathe | % 16
  \break
  \mark \default c''4\mf d''4 e''2 | % 17
  f''2 f''4 g''4 \breathe | % 18
  a''4 bes''4 c'''2 | % 19
  c'''1 \breathe | % 20
  c'''2\< a''4 bes''4 | % 21
  bes''2 g''2 \breathe | % 22
  g''4 a''4 c'''2 | % 23
  c'''2\! a''2 \breathe | % 24
  \break
  \mark \default a''4--\f a''2-- a''4-- | % 25
  bes''4-- bes''2-- bes''4-- \breathe | % 26
  a''4-- a''2-- a''4-- | % 27
  c'''4-- c'''2-- c'''4-- \breathe | % 28
  c'''4--\> c'''2-- c'''4-- | % 29
  bes''4-- bes''2-- bes''4-- \breathe | % 30
  g''4--^\markup { \italic "rit." } g''2-- g''4-- | % 31
  a''4--\!\mp a''2-- a''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 94" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \major \tempo "Allegro maestoso" 2 = 50 \mark \default a''2.->\f b''4 | % 1
  cis'''4.-> b''8 a''2 | % 2
  b''2.-> cis'''4 | % 3
  d'''4.-> cis'''8 b''2 \breathe | % 4
  a''2.-> b''4 | % 5
  cis'''4.-> b''8 a''2 | % 6
  a''2.-> e''4 | % 7
  d'''1-> \breathe | % 8
  \break
  \key a \major \mark \default e''2.->\mp d''4 | % 9
  cis''4.-> d''8 e''2 | % 10
  d''2.-> cis''4 | % 11
  b'4.-> cis''8 d''2 \breathe | % 12
  e''2.->\< fis''4 | % 13
  fis''2.-> gis''4 | % 14
  fis''2.-> d''4 | % 15
  e''1->\! | % 16
  \break
  \key d \major \tempo "Più mosso" 2 = 54 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default g''2.->\ff a''4 | % 25
  b''4.-> a''8 g''2 | % 26
  a''2.-> b''4 | % 27
  cis'''4.-> b''8 a''2 \breathe | % 28
  b''2.->\> a''4 | % 29
  g''2.-> e''4 | % 30
  a''2.->^\markup { \italic "rit." } e''4 | % 31
  d'''1->\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 95" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 95" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key e \minor \tempo "Allegretto" 4 = 84 \mark \default g'8.-.\mp b'16-. a'4-. g'2 | % 1
  g'8-. a'8-. g'4-. a'2 | % 2
  a'2 c''4-. a'4-. \breathe | % 3
  b'2 c''4. a'8-. | % 4
  g'2 a'4. c''8-. | % 5
  c''4-. d''4-. c''2 \breathe | % 6
  c''2 b'2 | % 7
  b'2 c''4-. dis''4-. | % 8
  \break
  \mark \default g'8.-. b'16-. a'4-. g'2 \breathe | % 9
  g'8-. a'8-. g'4-. a'2 | % 10
  a'2 c''4-. a'4-. | % 11
  b'2 c''4. a'8-. \breathe | % 12
  g'2\< a'4. c''8-. | % 13
  c''4-. d''4-. c''2 | % 14
  c''2 b'2 \breathe | % 15
  b'2\! c''4-. dis''4-. | % 16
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
  \mark \default b''4--\f b''2-- b''4-- | % 25
  c'''4-- c'''2-- c'''4-- | % 26
  c'''4-- c'''2-- \breathe c'''4-- | % 27
  b''4-- b''2-- b''4-- | % 28
  b''4--\> b''2-- b''4-- | % 29
  c'''4-- c'''2-- \breathe c'''4-- | % 30
  b''4--^\markup { \italic "rit." } b''2-- b''4-- | % 31
  b''4--\!\mp b''2-- b''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 96" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key a \minor \tempo "Andante" 4 = 70 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default a''2.--\mp b''4 | % 9
  a''8 f''16 g''16 f''4 f''2-- | % 10
  g''2.-- \breathe a''4 | % 11
  g''8 e''16 f''16 e''4 e''2-- | % 12
  a''2.--\< g''4 \breathe | % 13
  b''2.-- a''4 | % 14
  c'''2.-- d'''4 | % 15
  b''1--\! \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 75 \mark \default a'2.--\f g'4 | % 17
  a'8 c''16 b'16 c''4 c''2-- | % 18
  c''2.-- \breathe b'4 | % 19
  c''8 e''16 d''16 e''4 e''2-- | % 20
  d''2.--\< c''4 | % 21
  d''8 f''16 e''16 f''4 f''2-- \breathe | % 22
  f'2.-- d''4 | % 23
  e'1--\! | % 24
  \break
  \mark \default b''2.\mf \breathe b''4 | % 25
  b''4 b''4 b''2 | % 26
  c'''2. c'''4 | % 27
  a''4 a''4 a''2 \breathe | % 28
  a''2.\> a''4 | % 29
  a''2. a''4 | % 30
  gis''2.^\markup { \italic "rit." } \breathe gis''4 | % 31
  a''1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 97" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 97" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Bossa nova" 4 = 108 \mark \default a''2\mf f''4-. g''4-. | % 1
  a''2. a''4-. | % 2
  c'''2 a''4-. bes''4-. | % 3
  c'''2. \breathe c'''4-. | % 4
  a''4-. a''4-. f''4-. g''4-. | % 5
  a''2. a''4-. | % 6
  c'''2 a''4-. g''4-. | % 7
  f''1 | % 8
  \break
  \key c \major \mark \default R1*4/4 | % 9
  R1*4/4 | % 10
  R1*4/4 | % 11
  R1*4/4 | % 12
  R1*4/4 | % 13
  R1*4/4 | % 14
  R1*4/4 | % 15
  R1*4/4 | % 16
  \break
  \key f \major \mark \default r8 c''8-. r8 c''8-. r8 c''8-. r8 c''8-. | % 17
  r8 c''8-. r8 c''8-. r4 c''4-. | % 18
  r8 c''8-. r8 c''8-. r8 c''8-. r8 c''8-. | % 19
  r8 c''8-. r8 c''8-. r4 c''4-. | % 20
  r8 c''8-.\< r8 c''8-. r8 c''8-. r8 c''8-. | % 21
  r8 c''8-. r8 c''8-. r4 c''4-. | % 22
  r8 d''8-. r8 d''8-. r8 d''8-. r8 d''8-. | % 23
  r8 e''8-.\! r8 e''8-. r4 e''4-. | % 24
  \break
  \mark \default a''1\f | % 25
  f''2 g''2 | % 26
  g''1 | % 27
  e''2 \breathe f''2 | % 28
  d'''2\> c'''4-. c'''4-. | % 29
  bes''2 a''4-. g''4-. | % 30
  c'''2.^\markup { \italic "rit." } g''4-. \breathe | % 31
  f''1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 98" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key d \major \tempo "Moderato" 4 = 60 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default d''2\mp cis''4 | % 9
  cis''4 d''2 | % 10
  d''2. \breathe | % 11
  cis''4 e''2 | % 12
  g''4\< fis''4 e''4 | % 13
  d''2. \breathe | % 14
  d''2 cis''4 | % 15
  cis''4\! cis''4 cis''4 | % 16
  \break
  \tempo "Più mosso" 4 = 64 \mark \default d''2\mf \breathe cis''4 | % 17
  cis''4 d''2 | % 18
  d''2. | % 19
  cis''4 e''2 \breathe | % 20
  g''4\< fis''4 e''4 | % 21
  d''2. | % 22
  d''2 \breathe cis''4 | % 23
  cis''4\! cis''4 cis''4 | % 24
  \break
  \mark \default fis''2.--\f | % 25
  e''2.-- \breathe | % 26
  d''2.-- | % 27
  cis''2.-- | % 28
  d''2.--\> \breathe | % 29
  d''2.-- | % 30
  cis''2.--^\markup { \italic "rit." } | % 31
  d''2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 99" instrument = \markup { Flute 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 99" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key e \minor \tempo "Moderato" 4 = 88 \mark \default e''4-.\mp g''8-. b''4-. g''4. | % 1
  g''4-. a''4-. c'''8.-. b''16-. a''4-. | % 2
  a''2 g''4-. fis''4-. \breathe | % 3
  fis''8-. fis''4-. e''8-. e''2 | % 4
  e''4-. fis''8-. a''16-. g''16-. e''2 | % 5
  e''4. g''8-. b''4-. c'''4-. \breathe | % 6
  c'''4. b''8-. a''4-. b''4-. | % 7
  b''2. a''4-. | % 8
  \break
  \mark \default e''4-. g''8-. b''4-. g''4. \breathe | % 9
  g''4-. a''4-. c'''8.-. b''16-. a''4-. | % 10
  a''2 g''4-. fis''4-. | % 11
  fis''8-. fis''4-. e''8-. e''2 \breathe | % 12
  e''4-.\< fis''8-. a''16-. g''16-. e''2 | % 13
  e''4. g''8-. b''4-. c'''4-. | % 14
  c'''4. b''8-. a''4-. b''4-. \breathe | % 15
  b''2.\! a''4-. | % 16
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
  \mark \default e''4--\f e''2-- e''4-- | % 25
  e''4-- e''2-- e''4-- | % 26
  e''4-- e''2-- e''4-- \breathe | % 27
  dis''4-- dis''2-- dis''4-- | % 28
  e''4--\> e''2-- e''4-- | % 29
  c''4-- c''2-- c''4-- \breathe | % 30
  b'4--^\markup { \italic "rit." } b'2-- b'4-- | % 31
  b'4--\!\mp b'2-- b'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 100" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key a \minor \tempo "Alla marcia" 4 = 116 \mark \default e''8-.\mf d''8-. c''4-. | % 1
  e''4-. e''16-. d''16-. e''8-. | % 2
  f''8-. e''8-. d''4-. | % 3
  f''4-. f''16-. e''16-. f''8-. | % 4
  e''8-. d''8-. c''4-. | % 5
  e''4-. e''16-. d''16-. e''8-. | % 6
  e''8-. gis''8-. b''4-. | % 7
  a''2 \breathe | % 8
  \break
  \key c \major \mark \default g'8-.\f a'8-. b'4-. | % 9
  g'4-. g'16-. a'16-. g'8-. | % 10
  f'8-. g'8-. a'4-. | % 11
  f'4-. f'16-. g'16-. f'8-. | % 12
  g'8-.\< f'8-. e'4-. | % 13
  a'8-. g'8-. f'4-. | % 14
  a'8-. c''8-. f''4-. | % 15
  g'2\! | % 16
  \break
  \key a \minor \tempo "Più mosso" 4 = 125 \mark \default R1*2/4 | % 17
  R1*2/4 | % 18
  R1*2/4 | % 19
  R1*2/4 | % 20
  R1*2/4 | % 21
  R1*2/4 | % 22
  R1*2/4 | % 23
  R1*2/4 | % 24
  \break
  \mark \default d'''8-.\ff c'''8-. b''4-. | % 25
  d'''4-. d'''16-. c'''16-. d'''8-. | % 26
  e''8-. d''8-. c''4-. | % 27
  e''4-. e''16-. d''16-. e''8-. | % 28
  f''8-.\> f''8-. e''4-. | % 29
  d'''8-. c'''8-. b''4-. | % 30
  b''2^\markup { \italic "rit." } | % 31
  a''2\!\mp | % 32
 \bar "|." } }
 } }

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
\score { \header { piece = "No. 1" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } \new Staff { \clef treble \compressMMRests \time 4/4 \key bes \major \tempo "Andante" 4 = 72 \mark \default f'4\mp g'4 a'2 | % 1
  a'4 f'4 f'2 \breathe | % 2
  ees'4 f'4 g'2 | % 3
  g'4 ees'4 ees'2 \breathe | % 4
  f'2 a'2 | % 5
  a'4 f'4 f'2 \breathe | % 6
  f'4 a'4 c''2 | % 7
  bes'1 | % 8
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
  \mark \default f'4\f g'4 a'2 | % 17
  a'4 f'4 f'2 \breathe | % 18
  a'4 bes'4 c''2 | % 19
  c''4 a'4 a'2 \breathe | % 20
  bes'4 c''4 d''2 | % 21
  d''4 bes'4 bes'2 \breathe | % 22
  g'4 f'4 ees'2 | % 23
  f'1 \breathe | % 24
  \break
  \mark \default d''2 d''2 | % 25
  f''1 \breathe | % 26
  ees''2 ees''2 | % 27
  c''1 \breathe | % 28
  ees''4\> ees''4 ees''2 | % 29
  c''4 c''4 c''2 \breathe | % 30
  c''2^\markup { \italic "rit." } c''2 | % 31
  d''1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 2" opus = "A short ground bass repeats four times and each time another layer joins in. Listen for it under everything and keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests \time 4/4 \key ees \major \tempo "Moderato" 4 = 88 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default ees''2\mp f''2 | % 9
  f''2 f''2 | % 10
  ees''2 \breathe d''2 | % 11
  d''2 c''2 | % 12
  c''2\< ees''2 \breathe | % 13
  ees''1 | % 14
  ees''2 g''4 ees''4 | % 15
  d''1\! \breathe | % 16
  \break
  \mark \default ees''2\mf f''2 | % 17
  f''2 f''2 | % 18
  ees''2 \breathe d''2 | % 19
  d''2 c''2 | % 20
  c''2\< ees''2 \breathe | % 21
  ees''1 | % 22
  ees''2 g''4 ees''4 | % 23
  d''1\! \breathe | % 24
  \break
  \mark \default ees''4--\f ees''2-- ees''4-- | % 25
  d''4-- d''2-- d''4-- | % 26
  g''4-- g''2-- \breathe g''4-- | % 27
  g''4-- g''2-- g''4-- | % 28
  ees''4--\> ees''2-- ees''4-- \breathe | % 29
  ees''4-- ees''2-- ees''4-- | % 30
  d''4--^\markup { \italic "rit." } d''2-- d''4-- | % 31
  ees''4--\!\mp ees''2-- \breathe ees''4-- | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 3" instrument = \markup { Flute 1 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 3" opus = "The same tune enters again four bars later, so you are always playing a different bar from your neighbours. Count your entrance and listen across the band to stay together." } \new Staff { \clef treble \compressMMRests \time 4/4 \key f \major \tempo "Adagio" 4 = 60 \mark \default c''4\p c''4 c''2 | % 1
  d''1 \breathe | % 2
  d''4 e''4 f''4 e''4 | % 3
  e''4 f''4 e''4 c''4 \breathe | % 4
  c''4 c''4 e''2 | % 5
  d''2 \breathe e''4 d''4 | % 6
  d''4 f''4 e''2 \breathe | % 7
  e''1 | % 8
  \break
  \mark \default c''4\mp c''4 c''2 \breathe | % 9
  d''1 | % 10
  d''4 e''4 f''4 e''4 \breathe | % 11
  e''4 f''4 e''4 c''4 | % 12
  c''4\< c''4 e''2 \breathe | % 13
  d''2 e''4 d''4 | % 14
  d''4 f''4 e''2 \breathe | % 15
  e''1\! | % 16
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
  \mark \default f''4--\f f''2-- f''4-- | % 25
  f''4-- f''2-- \breathe f''4-- | % 26
  f''4-- f''2-- f''4-- | % 27
  e''4-- e''2-- \breathe e''4-- | % 28
  f''4--\> f''2-- f''4-- | % 29
  f''4-- f''2-- \breathe f''4-- | % 30
  g''4--^\markup { \italic "rit." } g''2-- g''4-- | % 31
  f''4--\!\mp f''2-- \breathe f''4-- | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 4" opus = "Play the long notes full and connected and keep the half-note pulse steady. The opening idea comes back in every phrase, so listen for it in the other parts and match its shape." } \new Staff { \clef treble \compressMMRests \time 4/4 \key bes \major \tempo "Andante" 4 = 80 \mark \default d'2\mp f'2 | % 1
  ees'4 c'4 d'2 \breathe | % 2
  ees'2 g'2 | % 3
  f'4 d'4 ees'2 \breathe | % 4
  d'4 d'4 f'2 | % 5
  ees'4 c'4 d'2 \breathe | % 6
  f'2 c''2 | % 7
  bes'1 \breathe | % 8
  \break
  \mark \default d''2 bes'2 | % 9
  c''4 ees''4 d''2 \breathe | % 10
  c''2 a'2 | % 11
  bes'4 d''4 c''2 \breathe | % 12
  d'2\< f'2 | % 13
  ees'2 g'2 \breathe | % 14
  g'2 ees'2 | % 15
  f'1\! | % 16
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
  \mark \default d''1\f | % 25
  d''1 \breathe | % 26
  ees''1 | % 27
  ees''1 \breathe | % 28
  ees''2\> ees''2 | % 29
  c''2 c''2 \breathe | % 30
  c''2^\markup { \italic "rit." } c''2 | % 31
  d''1\!\mp | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 5" instrument = \markup { Flute 1 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 5" opus = "A short ground bass repeats four times and each time another layer joins in. Listen for it under everything and keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests \time 4/4 \key ees \major \tempo "Moderato" 4 = 92 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g'2\mp ees'2 | % 9
  ees'1 | % 10
  ees'1 \breathe | % 11
  d'2 f'4 aes'4 | % 12
  bes'2\< aes'2 | % 13
  aes'2 \breathe f'2 | % 14
  f'2 g'2 | % 15
  f'1\! \breathe | % 16
  \break
  \mark \default g'2\mf ees'2 | % 17
  ees'1 | % 18
  ees'1 \breathe | % 19
  d'2 f'4 aes'4 | % 20
  bes'2\< aes'2 | % 21
  aes'2 \breathe f'2 | % 22
  f'2 g'2 | % 23
  f'1\! \breathe | % 24
  \break
  \mark \default ees''4--\f ees''2-- ees''4-- | % 25
  ees''4-- ees''2-- ees''4-- | % 26
  c''4-- c''2-- \breathe c''4-- | % 27
  d''4-- d''2-- d''4-- | % 28
  ees''4--\> ees''2-- ees''4-- | % 29
  c''4-- c''2-- \breathe c''4-- | % 30
  f''4--^\markup { \italic "rit." } f''2-- f''4-- | % 31
  g''4--\!\mp g''2-- g''4-- | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 6" opus = "The same tune enters again four bars later, so you are always playing a different bar from your neighbours. Count your entrance and listen across the band to stay together." } \new Staff { \clef treble \compressMMRests \time 4/4 \key f \major \tempo "Andante" 4 = 76 \mark \default c''2\p e''2 | % 1
  e''2 d''4 e''4 \breathe | % 2
  f''1 | % 3
  f''4 e''4 f''2 \breathe | % 4
  f''4 d''4 c''2 | % 5
  c''4 d''4 e''4 f''4 \breathe | % 6
  f''4 g''4 f''4 d''4 | % 7
  d''1 \breathe | % 8
  \break
  \mark \default c''2\mp e''2 | % 9
  e''2 d''4 e''4 \breathe | % 10
  f''1 | % 11
  f''4 e''4 f''2 \breathe | % 12
  f''4\< d''4 c''2 | % 13
  c''4 d''4 e''4 f''4 \breathe | % 14
  f''4 g''4 f''4 d''4 | % 15
  d''1\! | % 16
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
  f''4--\> f''2-- f''4-- | % 29
  d''4-- d''2-- d''4-- \breathe | % 30
  c''4--^\markup { \italic "rit." } c''2-- c''4-- | % 31
  c''4--\!\mp c''2-- c''4-- | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 7" instrument = \markup { Flute 1 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 7" opus = "Aim each short note at the long note it leads to, and let the long note sing. Notice how the tune turns upside down in the second phrase, then returns; keep your tone even through the change." } \new Staff { \clef treble \compressMMRests \time 4/4 \key bes \major \tempo "Adagio" 4 = 66 \mark \default f'4\mp g'4 a'2 | % 1
  f'1 \breathe | % 2
  a'4 bes'4 c''2 | % 3
  a'1 \breathe | % 4
  f'2 a'2 | % 5
  f'1 \breathe | % 6
  f'4 a'4 c''2 | % 7
  bes'1 | % 8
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
  \mark \default f'4\f g'4 a'2 | % 17
  f'1 \breathe | % 18
  a'4 bes'4 c''2 | % 19
  a'1 \breathe | % 20
  bes'4 c''4 d''2 | % 21
  bes'1 \breathe | % 22
  g'4 f'4 ees'2 | % 23
  f'1 \breathe | % 24
  \break
  \mark \default d''2 d''2 | % 25
  f''1 \breathe | % 26
  ees''2 ees''2 | % 27
  c''1 \breathe | % 28
  ees''4\> ees''4 ees''2 | % 29
  c''4 c''4 c''2 \breathe | % 30
  c''2^\markup { \italic "rit." } c''2 | % 31
  d''1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 8" opus = "A short ground bass repeats four times and each time another layer joins in. Listen for it under everything and keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests \time 4/4 \key f \major \tempo "Moderato" 4 = 84 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default f''2\mp d''2 | % 9
  d''2 c''2 | % 10
  d''2 \breathe f''4 g''4 | % 11
  g''2 g''4 f''4 | % 12
  f''1\< \breathe | % 13
  f''2 g''2 | % 14
  g''1 | % 15
  g''1\! \breathe | % 16
  \break
  \mark \default f''2\mf d''2 | % 17
  d''2 c''2 | % 18
  d''2 \breathe f''4 g''4 | % 19
  g''2 g''4 f''4 | % 20
  f''1\< \breathe | % 21
  f''2 g''2 | % 22
  g''1 | % 23
  g''1\! \breathe | % 24
  \break
  \mark \default f''4--\f f''2-- f''4-- | % 25
  f''4-- f''2-- f''4-- | % 26
  f''4-- f''2-- \breathe f''4-- | % 27
  g''4-- g''2-- g''4-- | % 28
  f''4--\> f''2-- f''4-- \breathe | % 29
  f''4-- f''2-- f''4-- | % 30
  g''4--^\markup { \italic "rit." } g''2-- g''4-- | % 31
  f''4--\!\mp f''2-- \breathe f''4-- | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 9" instrument = \markup { Flute 1 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 9" opus = "The same tune enters again four bars later, so you are always playing a different bar from your neighbours. Count your entrance and listen across the band to stay together." } \new Staff { \clef treble \compressMMRests \time 4/4 \key ees \major \tempo "Andante" 4 = 84 \mark \default ees''4\p c''4 c''4 c''4 | % 1
  d''2 ees''4 ees''4 | % 2
  ees''2 \breathe f''2 | % 3
  f''1 | % 4
  ees''2 d''4 f''4 \breathe | % 5
  f''4 ees''4 c''4 c''4 | % 6
  c''4 d''4 ees''2 | % 7
  f''2 \breathe g''2 | % 8
  \break
  \mark \default ees''4\mp c''4 c''4 c''4 | % 9
  d''2 ees''4 ees''4 \breathe | % 10
  ees''2 f''2 | % 11
  f''1 | % 12
  ees''2\< \breathe d''4 f''4 | % 13
  f''4 ees''4 c''4 c''4 | % 14
  c''4 d''4 ees''2 \breathe | % 15
  f''2\! g''2 | % 16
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
  f''4-- f''2-- f''4-- | % 26
  c''4-- c''2-- \breathe c''4-- | % 27
  f''4-- f''2-- f''4-- | % 28
  ees''4--\> ees''2-- ees''4-- \breathe | % 29
  ees''4-- ees''2-- ees''4-- | % 30
  f''4--^\markup { \italic "rit." } f''2-- f''4-- | % 31
  g''4--\!\mp g''2-- \breathe g''4-- | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 10" opus = "Aim each short note at the long note it leads to, and let the long note sing. The music grows to its loudest point in the third phrase and then settles into the ending: pace your volume." } \new Staff { \clef treble \compressMMRests \time 4/4 \key bes \major \tempo "Moderato" 4 = 96 \mark \default f'4\mp ees'4 d'2 | % 1
  ees'2 g'4 f'4 | % 2
  g'4 f'4 ees'2 \breathe | % 3
  f'2 a'4 g'4 | % 4
  f'2 d'2 | % 5
  ees'2 \breathe g'4 f'4 | % 6
  f'4 a'4 c''2 | % 7
  bes'1 \breathe | % 8
  \break
  \mark \default f''4 g''4 a''2 | % 9
  g''2 ees''4 f''4 | % 10
  ees''4 f''4 g''2 \breathe | % 11
  f''2 d''4 ees''4 | % 12
  f''4\< ees''4 d''2 | % 13
  g''4 f''4 ees''2 \breathe | % 14
  g''4 f''4 ees''2 | % 15
  f''1\! | % 16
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
  \mark \default d''2\f d''2 | % 25
  d''1 | % 26
  c''2 \breathe c''2 | % 27
  c''1 | % 28
  d''4\> d''4 d''2 \breathe | % 29
  c''4 c''4 c''2 | % 30
  c''2^\markup { \italic "rit." } c''2 | % 31
  d''1\!\mp | % 32
 \bar "|." }
 } }

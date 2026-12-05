\version "2.24.3"
#(set-global-staff-size 8.2)

\paper { paper-width = 17\in paper-height = 11\in left-margin = 0.7\in right-margin = 0.6\in top-margin = 0.45\in bottom-margin = 0.5\in
  indent = 2.6\cm short-indent = 0 ragged-right = ##f ragged-bottom = ##f systems-per-page = 1 page-breaking = #ly:minimal-breaking
  bookTitleMarkup = ##f
  scoreTitleMarkup = \markup { \column { \line { \fontsize #3 \bold \fromproperty #'header:piece }
       \fontsize #-1 \wordwrap-field #'header:opus \vspace #0.2 } }
  oddFooterMarkup = \markup { \fill-line { \fontsize #-2 \fromproperty #'header:footer } }
  evenFooterMarkup = \markup { \fill-line { \fontsize #-2 \fromproperty #'header:footer } } }
\layout { \context { \Score \override BarNumber.break-visibility = #end-of-line-invisible barNumberVisibility = #all-bar-numbers-visible
    \override BarNumber.font-size = #-3 \override RehearsalMark.stencil = #(make-stencil-boxer 0.1 0.8 ly:text-interface::print)
    \override RehearsalMark.font-size = #1 \override MetronomeMark.padding = #1.0 \override StaffGrouper.staff-staff-spacing.basic-distance = #6.2
    \override StaffGrouper.staff-staff-spacing.minimum-distance = #5 \override StaffGrouper.staff-staff-spacing.padding = #0.5 }
  \context { \Staff \override TimeSignature.break-align-anchor-alignment = #CENTER } }

\header { tagline = ##f }

\bookpart { \header { title = "No. 1"  footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \header { piece = "No. 1" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } << \new StaffGroup << \new Staff \with { instrumentName = "Fl. 1" } { \clef "treble" \time 4/4 \key bes \major \tempo "Andante" 4 = 72 \mark \default f'4\mp g'4 a'2 | % 1
  a'4 f'4 f'2 | % 2
  ees'4 f'4 g'2 | % 3
  g'4 ees'4 ees'2 | % 4
  f'2 a'2 | % 5
  a'4 f'4 f'2 | % 6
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
  a'4 f'4 f'2 | % 18
  a'4 bes'4 c''2 | % 19
  c''4 a'4 a'2 | % 20
  bes'4 c''4 d''2 | % 21
  d''4 bes'4 bes'2 | % 22
  g'4 f'4 ees'2 | % 23
  f'1 | % 24
  \break
  \mark \default d''2 d''2 | % 25
  f''1 | % 26
  ees''2 ees''2 | % 27
  c''1 | % 28
  ees''4\> ees''4 ees''2 | % 29
  c''4 c''4 c''2 | % 30
  c''2^\markup { \italic "rit." } c''2 | % 31
  d''1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Fl. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default r4 d''4-.\mp r4 d''4-. | % 1
  r4 f''4-. r4 f''4-. | % 2
  r4 ees''4-. r4 ees''4-. | % 3
  r4 c''4-. r4 c''4-. | % 4
  r4 c''4-. r4 c''4-. | % 5
  r4 c''4-. r4 c''4-. | % 6
  r4 c''4-. r4 c''4-. | % 7
  r4 d''4-. r4 d''4-. | % 8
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
  \mark \default f''4--\f f''2-- f''4-- | % 17
  f''4-- f''2-- f''4-- | % 18
  f''4-- f''2-- f''4-- | % 19
  f''4-- f''2-- f''4-- | % 20
  d''4-- d''2-- d''4-- | % 21
  d''4-- d''2-- d''4-- | % 22
  c''4-- c''2-- c''4-- | % 23
  c''4-- c''2-- c''4-- | % 24
  \break
  \mark \default f'2 g'2 | % 25
  a'1 | % 26
  ees'2 f'2 | % 27
  g'1 | % 28
  g'4\> g'4 f'2 | % 29
  ees'4 g'4 c''2 | % 30
  f'2^\markup { \italic "rit." } c''2 | % 31
  bes'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Ob. 1" } { \clef "treble" \time 4/4 \key bes \major \mark \default r4 d'4-.\mp r4 d'4-. | % 1
  r4 f'4-. r4 f'4-. | % 2
  r4 ees'4-. r4 ees'4-. | % 3
  r4 c'4-. r4 c'4-. | % 4
  r4 c'4-. r4 c'4-. | % 5
  r4 c'4-. r4 c'4-. | % 6
  r4 c'4-. r4 c'4-. | % 7
  r4 d'4-. r4 d'4-. | % 8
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
  \mark \default f'4--\f f'2-- f'4-- | % 17
  f'4-- f'2-- f'4-- | % 18
  f'4-- f'2-- f'4-- | % 19
  f'4-- f'2-- f'4-- | % 20
  d'4-- d'2-- d'4-- | % 21
  d'4-- d'2-- d'4-- | % 22
  c'4-- c'2-- c'4-- | % 23
  c'4-- c'2-- c'4-- | % 24
  \break
  \mark \default f'2 f'2 | % 25
  f'1 | % 26
  g'2 g'2 | % 27
  g'1 | % 28
  g'4\> g'4 g'2 | % 29
  g'4 g'4 g'2 | % 30
  f'2^\markup { \italic "rit." } f'2 | % 31
  f'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Ob. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default r4 f'4-.\mp r4 f'4-. | % 1
  r4 f'4-. r4 f'4-. | % 2
  r4 g'4-. r4 g'4-. | % 3
  r4 g'4-. r4 g'4-. | % 4
  r4 a'4-. r4 a'4-. | % 5
  r4 f'4-. r4 f'4-. | % 6
  r4 f'4-. r4 f'4-. | % 7
  r4 f'4-. r4 f'4-. | % 8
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
  \mark \default a'4--\f a'2-- a'4-- | % 17
  c''4-- c''2-- c''4-- | % 18
  c''4-- c''2-- c''4-- | % 19
  a'4-- a'2-- a'4-- | % 20
  bes'4-- bes'2-- bes'4-- | % 21
  bes'4-- bes'2-- bes'4-- | % 22
  g'4-- g'2-- g'4-- | % 23
  a'4-- a'2-- a'4-- | % 24
  \break
  \mark \default d'2 d'2 | % 25
  f'1 | % 26
  ees'2 ees'2 | % 27
  c'1 | % 28
  ees'4\> ees'4 ees'2 | % 29
  c'4 c'4 c'2 | % 30
  c'2^\markup { \italic "rit." } c'2 | % 31
  d'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bsn. 1" } { \clef "bass" \time 4/4 \key bes \major \mark \default r4 f4-.\mp r4 f4-. | % 1
  r4 f4-. r4 f4-. | % 2
  r4 g4-. r4 g4-. | % 3
  r4 g4-. r4 g4-. | % 4
  r4 a4-. r4 a4-. | % 5
  r4 f4-. r4 f4-. | % 6
  r4 f4-. r4 f4-. | % 7
  r4 f4-. r4 f4-. | % 8
  \break
  \mark \default f1-- | % 9
  f1-- | % 10
  g1-- | % 11
  g1-- | % 12
  a1--\< | % 13
  bes1-- | % 14
  bes1-- | % 15
  a1--\! | % 16
  \break
  \mark \default a4--\f a2-- a4-- | % 17
  c'4-- c'2-- c'4-- | % 18
  c'4-- c'2-- c'4-- | % 19
  a4-- a2-- a4-- | % 20
  bes4-- bes2-- bes4-- | % 21
  bes4-- bes2-- bes4-- | % 22
  g4-- g2-- g4-- | % 23
  a4-- a2-- a4-- | % 24
  \break
  \mark \default f2 f2 | % 25
  f1 | % 26
  g2 g2 | % 27
  g1 | % 28
  g4\> g4 g2 | % 29
  g4 g4 g2 | % 30
  f2^\markup { \italic "rit." } f2 | % 31
  f1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bsn. 2" } { \clef "bass" \time 4/4 \key bes \major \mark \default bes,4-.\mp r4 f,4-. r4 | % 1
  d,4-. r4 a,4-. r4 | % 2
  ees,4-. r4 bes,4-. r4 | % 3
  ees,4-. r4 g,4-. r4 | % 4
  f,4-. r4 a,4-. r4 | % 5
  f,4-. r4 a,4-. r4 | % 6
  a,4-. r4 a,4-. r4 | % 7
  bes,4-. r4 f,4-. r4 | % 8
  \break
  \mark \default bes,4-- d,4-- f,4-- bes,4-- | % 9
  bes,4-- f,4-- f,4-- bes,4-- | % 10
  ees,4-- ees,4-- g,4-- f,4-- | % 11
  ees,4-- g,4-- g,4-- f,4-- | % 12
  d,4--\< f,4-- a,4-- ees,4-- | % 13
  g,4-- bes,4-- bes,4-- a,4-- | % 14
  bes,4-- d,4-- f,4-- bes,4-- | % 15
  f,4--\! a,4-- a,4-- g,4-- | % 16
  \break
  \mark \default f,2--\f a,2-- | % 17
  f,2-- a,2-- | % 18
  f,2-- a,2-- | % 19
  f,2-- a,2-- | % 20
  bes,2-- f,2-- | % 21
  g,2-- d,2-- | % 22
  ees,2-- g,2-- | % 23
  f,2-- a,2-- | % 24
  \break
  \mark \default bes,2 bes,2 | % 25
  d,1 | % 26
  ees,2 ees,2 | % 27
  ees,1 | % 28
  ees,4\> ees,4 ees,2 | % 29
  ees,4 ees,4 ees,2 | % 30
  a,2^\markup { \italic "rit." } a,2 | % 31
  bes,1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 1" } { \clef "treble" \time 4/4 \key bes \major \mark \default f'4\mp g'4 a'2 | % 1
  a'4 f'4 f'2 | % 2
  ees'4 f'4 g'2 | % 3
  g'4 ees'4 ees'2 | % 4
  f'2 a'2 | % 5
  a'4 f'4 f'2 | % 6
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
  a'4 f'4 f'2 | % 18
  a'4 bes'4 c''2 | % 19
  c''4 a'4 a'2 | % 20
  bes'4 c''4 d''2 | % 21
  d''4 bes'4 bes'2 | % 22
  g'4 f'4 ees'2 | % 23
  f'1 | % 24
  \break
  \mark \default d''2 d''2 | % 25
  f''1 | % 26
  ees''2 ees''2 | % 27
  c''1 | % 28
  ees''4\> ees''4 ees''2 | % 29
  c''4 c''4 c''2 | % 30
  c''2^\markup { \italic "rit." } c''2 | % 31
  d''1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default r4 d''4-.\mp r4 d''4-. | % 1
  r4 f''4-. r4 f''4-. | % 2
  r4 ees''4-. r4 ees''4-. | % 3
  r4 c''4-. r4 c''4-. | % 4
  r4 c''4-. r4 c''4-. | % 5
  r4 c''4-. r4 c''4-. | % 6
  r4 c''4-. r4 c''4-. | % 7
  r4 d''4-. r4 d''4-. | % 8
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
  \mark \default f'4--\f f'2-- f'4-- | % 17
  f'4-- f'2-- f'4-- | % 18
  f'4-- f'2-- f'4-- | % 19
  f'4-- f'2-- f'4-- | % 20
  d'4-- d'2-- d'4-- | % 21
  d'4-- d'2-- d'4-- | % 22
  c'4-- c'2-- c'4-- | % 23
  c'4-- c'2-- c'4-- | % 24
  \break
  \mark \default f'2 f'2 | % 25
  f'1 | % 26
  g'2 g'2 | % 27
  g'1 | % 28
  g'4\> g'4 g'2 | % 29
  g'4 g'4 g'2 | % 30
  f'2^\markup { \italic "rit." } f'2 | % 31
  f'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 3" } { \clef "treble" \time 4/4 \key bes \major \mark \default r4 f4-.\mp r4 f4-. | % 1
  r4 f4-. r4 f4-. | % 2
  r4 g4-. r4 g4-. | % 3
  r4 g4-. r4 g4-. | % 4
  r4 a4-. r4 a4-. | % 5
  r4 f4-. r4 f4-. | % 6
  r4 f4-. r4 f4-. | % 7
  r4 f4-. r4 f4-. | % 8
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
  \mark \default a4--\f a2-- a4-- | % 17
  c'4-- c'2-- c'4-- | % 18
  c'4-- c'2-- c'4-- | % 19
  a4-- a2-- a4-- | % 20
  bes4-- bes2-- bes4-- | % 21
  bes4-- bes2-- bes4-- | % 22
  g4-- g2-- g4-- | % 23
  a4-- a2-- a4-- | % 24
  \break
  \mark \default f2 g2 | % 25
  a1 | % 26
  ees2 f2 | % 27
  g1 | % 28
  g4\> g4 f2 | % 29
  ees4 g4 c'2 | % 30
  f2^\markup { \italic "rit." } c'2 | % 31
  bes1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "B. Cl." } { \clef "bass" \time 4/4 \key bes \major \mark \default r4 f4-.\mp r4 f4-. | % 1
  r4 f4-. r4 f4-. | % 2
  r4 g4-. r4 g4-. | % 3
  r4 g4-. r4 g4-. | % 4
  r4 a4-. r4 a4-. | % 5
  r4 f4-. r4 f4-. | % 6
  r4 f4-. r4 f4-. | % 7
  r4 f4-. r4 f4-. | % 8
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
  \mark \default a,4--\f a,2-- a,4-- | % 17
  c4-- c2-- c4-- | % 18
  c4-- c2-- c4-- | % 19
  a,4-- a,2-- a,4-- | % 20
  bes,4-- bes,2-- bes,4-- | % 21
  bes,4-- bes,2-- bes,4-- | % 22
  g,4-- g,2-- g,4-- | % 23
  a,4-- a,2-- a,4-- | % 24
  \break
  \mark \default f2 f2 | % 25
  f1 | % 26
  g2 g2 | % 27
  g1 | % 28
  g4\> g4 g2 | % 29
  g4 g4 g2 | % 30
  f2^\markup { \italic "rit." } f2 | % 31
  f1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "A. Sx. 1" } { \clef "treble" \time 4/4 \key bes \major \mark \default r4 d'4-.\mp r4 d'4-. | % 1
  r4 f'4-. r4 f'4-. | % 2
  r4 ees'4-. r4 ees'4-. | % 3
  r4 c'4-. r4 c'4-. | % 4
  r4 c'4-. r4 c'4-. | % 5
  r4 c'4-. r4 c'4-. | % 6
  r4 c'4-. r4 c'4-. | % 7
  r4 d'4-. r4 d'4-. | % 8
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
  \mark \default a'2--\f f'2-- | % 17
  f'1-- | % 18
  f'2-- a'4 a'4 | % 19
  a'4 f'4 f'2-- | % 20
  f'1-- | % 21
  bes'2-- g'4 g'4 | % 22
  ees'4 ees'4 g'2-- | % 23
  a'2-- a'4 a'4 | % 24
  \break
  \mark \default f'2 f'2 | % 25
  f'1 | % 26
  g'2 g'2 | % 27
  g'1 | % 28
  g'4\> g'4 g'2 | % 29
  g'4 g'4 g'2 | % 30
  f'2^\markup { \italic "rit." } f'2 | % 31
  f'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "A. Sx. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default r4 f'4-.\mp r4 f'4-. | % 1
  r4 f'4-. r4 f'4-. | % 2
  r4 g'4-. r4 g'4-. | % 3
  r4 g'4-. r4 g'4-. | % 4
  r4 a'4-. r4 a'4-. | % 5
  r4 f'4-. r4 f'4-. | % 6
  r4 f'4-. r4 f'4-. | % 7
  r4 f'4-. r4 f'4-. | % 8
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
  \mark \default a4--\f a2-- a4-- | % 17
  c'4-- c'2-- c'4-- | % 18
  c'4-- c'2-- c'4-- | % 19
  a4-- a2-- a4-- | % 20
  bes4-- bes2-- bes4-- | % 21
  bes4-- bes2-- bes4-- | % 22
  g4-- g2-- g4-- | % 23
  a4-- a2-- a4-- | % 24
  \break
  \mark \default d'2 d'2 | % 25
  f'1 | % 26
  ees'2 ees'2 | % 27
  c'1 | % 28
  ees'4\> ees'4 ees'2 | % 29
  c'4 c'4 c'2 | % 30
  c'2^\markup { \italic "rit." } c'2 | % 31
  d'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "T. Sx." } { \clef "treble_8" \time 4/4 \key bes \major \mark \default r4 f4-.\mp r4 f4-. | % 1
  r4 f4-. r4 f4-. | % 2
  r4 g4-. r4 g4-. | % 3
  r4 g4-. r4 g4-. | % 4
  r4 a4-. r4 a4-. | % 5
  r4 f4-. r4 f4-. | % 6
  r4 f4-. r4 f4-. | % 7
  r4 f4-. r4 f4-. | % 8
  \break
  \mark \default f1-- | % 9
  f1-- | % 10
  g1-- | % 11
  g1-- | % 12
  a1--\< | % 13
  bes1-- | % 14
  bes1-- | % 15
  a1--\! | % 16
  \break
  \mark \default a4--\f a2-- a4-- | % 17
  c'4-- c'2-- c'4-- | % 18
  c'4-- c'2-- c'4-- | % 19
  a4-- a2-- a4-- | % 20
  bes4-- bes2-- bes4-- | % 21
  bes4-- bes2-- bes4-- | % 22
  g4-- g2-- g4-- | % 23
  a4-- a2-- a4-- | % 24
  \break
  \mark \default f2 f2 | % 25
  f1 | % 26
  g2 g2 | % 27
  g1 | % 28
  g4\> g4 g2 | % 29
  g4 g4 g2 | % 30
  f2^\markup { \italic "rit." } f2 | % 31
  f1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "B. Sx." } { \clef "bass" \time 4/4 \key bes \major \mark \default bes,4-.\mp r4 f,4-. r4 | % 1
  d,4-. r4 a,4-. r4 | % 2
  ees,4-. r4 bes,4-. r4 | % 3
  ees,4-. r4 g,4-. r4 | % 4
  f,4-. r4 a,4-. r4 | % 5
  f,4-. r4 a,4-. r4 | % 6
  a,4-. r4 a,4-. r4 | % 7
  bes,4-. r4 f,4-. r4 | % 8
  \break
  \mark \default bes,4-- d,4-- f,4-- bes,4-- | % 9
  bes,4-- f,4-- f,4-- bes,4-- | % 10
  ees,4-- ees,4-- g,4-- f,4-- | % 11
  ees,4-- g,4-- g,4-- f,4-- | % 12
  d,4--\< f,4-- a,4-- ees,4-- | % 13
  g,4-- bes,4-- bes,4-- a,4-- | % 14
  bes,4-- d,4-- f,4-- bes,4-- | % 15
  f,4--\! a,4-- a,4-- g,4-- | % 16
  \break
  \mark \default f,2--\f a,2-- | % 17
  f,2-- a,2-- | % 18
  f,2-- a,2-- | % 19
  f,2-- a,2-- | % 20
  bes,2-- f,2-- | % 21
  g,2-- d,2-- | % 22
  ees,2-- g,2-- | % 23
  f,2-- a,2-- | % 24
  \break
  \mark \default bes,2 bes,2 | % 25
  d,1 | % 26
  ees,2 ees,2 | % 27
  ees,1 | % 28
  ees,4\> ees,4 ees,2 | % 29
  ees,4 ees,4 ees,2 | % 30
  a,2^\markup { \italic "rit." } a,2 | % 31
  bes,1\!\mp | % 32
 \bar "|." } >>
\new StaffGroup << \new Staff \with { instrumentName = "Tpt. 1" } { \clef "treble" \time 4/4 \key bes \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default f'4\mp ees'4 d'2 | % 9
  d'4 f'4 f'2 | % 10
  ees'4 d'4 c'2 | % 11
  c'4 ees'4 ees'2 | % 12
  f'4\< g'4 a'2 | % 13
  g'4 a'4 bes'2 | % 14
  d'4 ees'4 ees'2 | % 15
  f'1\! | % 16
  \break
  \mark \default f'4\f g'4 a'2 | % 17
  a'4 f'4 f'2 | % 18
  a'4 bes'4 c''2 | % 19
  c''4 a'4 a'2 | % 20
  bes'4 c''4 d''2 | % 21
  d''4 bes'4 bes'2 | % 22
  g'4 f'4 ees'2 | % 23
  f'1 | % 24
  \break
  \mark \default d'2 d'2 | % 25
  f'1 | % 26
  ees'2 ees'2 | % 27
  c'1 | % 28
  ees'4\> ees'4 ees'2 | % 29
  c'4 c'4 c'2 | % 30
  c'2^\markup { \italic "rit." } c'2 | % 31
  d'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tpt. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default d'1--\mp | % 9
  d'1-- | % 10
  c'1-- | % 11
  c'1-- | % 12
  d'1--\< | % 13
  ees'1-- | % 14
  f'1-- | % 15
  f'1--\! | % 16
  \break
  \mark \default f'4--\f f'2-- f'4-- | % 17
  f'4-- f'2-- f'4-- | % 18
  f'4-- f'2-- f'4-- | % 19
  f'4-- f'2-- f'4-- | % 20
  d'4-- d'2-- d'4-- | % 21
  d'4-- d'2-- d'4-- | % 22
  c'4-- c'2-- c'4-- | % 23
  c'4-- c'2-- c'4-- | % 24
  \break
  \mark \default f'2 f'2 | % 25
  f'1 | % 26
  g'2 g'2 | % 27
  g'1 | % 28
  g'4\> g'4 g'2 | % 29
  g'4 g'4 g'2 | % 30
  f'2^\markup { \italic "rit." } f'2 | % 31
  f'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tpt. 3" } { \clef "treble" \time 4/4 \key bes \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default f'1--\mp | % 9
  f'1-- | % 10
  g'1-- | % 11
  g'1-- | % 12
  a'1--\< | % 13
  bes'1-- | % 14
  bes'1-- | % 15
  a'1--\! | % 16
  \break
  \mark \default a'4--\f a'2-- a'4-- | % 17
  c''4-- c''2-- c''4-- | % 18
  c''4-- c''2-- c''4-- | % 19
  a'4-- a'2-- a'4-- | % 20
  bes'4-- bes'2-- bes'4-- | % 21
  bes'4-- bes'2-- bes'4-- | % 22
  g'4-- g'2-- g'4-- | % 23
  a'4-- a'2-- a'4-- | % 24
  \break
  \mark \default f'2 g'2 | % 25
  a'1 | % 26
  ees'2 f'2 | % 27
  g'1 | % 28
  g'4\> g'4 f'2 | % 29
  ees'4 g'4 c''2 | % 30
  f'2^\markup { \italic "rit." } c''2 | % 31
  bes'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Hn. 1" } { \clef "treble" \time 4/4 \key bes \major \mark \default r4 d'4-.\mp r4 d'4-. | % 1
  r4 f'4-. r4 f'4-. | % 2
  r4 ees'4-. r4 ees'4-. | % 3
  r4 c'4-. r4 c'4-. | % 4
  r4 c'4-. r4 c'4-. | % 5
  r4 c'4-. r4 c'4-. | % 6
  r4 c'4-. r4 c'4-. | % 7
  r4 d'4-. r4 d'4-. | % 8
  \break
  \mark \default d'1-- | % 9
  d'1-- | % 10
  c'1-- | % 11
  c'1-- | % 12
  d'1--\< | % 13
  ees'1-- | % 14
  f'1-- | % 15
  f'1--\! | % 16
  \break
  \mark \default f'4--\f f'2-- f'4-- | % 17
  f'4-- f'2-- f'4-- | % 18
  f'4-- f'2-- f'4-- | % 19
  f'4-- f'2-- f'4-- | % 20
  d'4-- d'2-- d'4-- | % 21
  d'4-- d'2-- d'4-- | % 22
  c'4-- c'2-- c'4-- | % 23
  c'4-- c'2-- c'4-- | % 24
  \break
  \mark \default f'2 f'2 | % 25
  f'1 | % 26
  g'2 g'2 | % 27
  g'1 | % 28
  g'4\> g'4 g'2 | % 29
  g'4 g'4 g'2 | % 30
  f'2^\markup { \italic "rit." } f'2 | % 31
  f'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Hn. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default r4 f4-.\mp r4 f4-. | % 1
  r4 f4-. r4 f4-. | % 2
  r4 g4-. r4 g4-. | % 3
  r4 g4-. r4 g4-. | % 4
  r4 a4-. r4 a4-. | % 5
  r4 f4-. r4 f4-. | % 6
  r4 f4-. r4 f4-. | % 7
  r4 f4-. r4 f4-. | % 8
  \break
  \mark \default f1-- | % 9
  f1-- | % 10
  g1-- | % 11
  g1-- | % 12
  a1--\< | % 13
  bes1-- | % 14
  bes1-- | % 15
  a1--\! | % 16
  \break
  \mark \default a4--\f a2-- a4-- | % 17
  c'4-- c'2-- c'4-- | % 18
  c'4-- c'2-- c'4-- | % 19
  a4-- a2-- a4-- | % 20
  bes4-- bes2-- bes4-- | % 21
  bes4-- bes2-- bes4-- | % 22
  g4-- g2-- g4-- | % 23
  a4-- a2-- a4-- | % 24
  \break
  \mark \default d'2 d'2 | % 25
  f'1 | % 26
  ees'2 ees'2 | % 27
  c'1 | % 28
  ees'4\> ees'4 ees'2 | % 29
  c'4 c'4 c'2 | % 30
  c'2^\markup { \italic "rit." } c'2 | % 31
  d'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 1" } { \clef "bass" \time 4/4 \key bes \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default f2--\mp f2-- | % 9
  f1-- | % 10
  g2-- g4 g4 | % 11
  g4 g4 g2-- | % 12
  a1--\< | % 13
  bes2-- g4 g4 | % 14
  f4 f4 f2-- | % 15
  a2--\! a4 a4 | % 16
  \break
  \mark \default a2--\f f2-- | % 17
  f1-- | % 18
  f2-- a4 a4 | % 19
  a4 f4 f2-- | % 20
  f1-- | % 21
  bes2-- g4 g4 | % 22
  ees4 ees4 g2-- | % 23
  a2-- a4 a4 | % 24
  \break
  \mark \default d2 d2 | % 25
  f1 | % 26
  ees2 ees2 | % 27
  c1 | % 28
  ees4\> ees4 ees2 | % 29
  c4 c4 c2 | % 30
  c2^\markup { \italic "rit." } c2 | % 31
  d1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 2" } { \clef "bass" \time 4/4 \key bes \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default f1--\mp | % 9
  f1-- | % 10
  g1-- | % 11
  g1-- | % 12
  a1--\< | % 13
  bes1-- | % 14
  bes1-- | % 15
  a1--\! | % 16
  \break
  \mark \default a,4--\f a,2-- a,4-- | % 17
  c4-- c2-- c4-- | % 18
  c4-- c2-- c4-- | % 19
  a,4-- a,2-- a,4-- | % 20
  bes,4-- bes,2-- bes,4-- | % 21
  bes,4-- bes,2-- bes,4-- | % 22
  g,4-- g,2-- g,4-- | % 23
  a,4-- a,2-- a,4-- | % 24
  \break
  \mark \default f2 f2 | % 25
  f1 | % 26
  g2 g2 | % 27
  g1 | % 28
  g4\> g4 g2 | % 29
  g4 g4 g2 | % 30
  f2^\markup { \italic "rit." } f2 | % 31
  f1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 3" } { \clef "bass" \time 4/4 \key bes \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default bes4--\mp d4-- f4-- bes4-- | % 9
  bes4-- f4-- f4-- bes4-- | % 10
  ees4-- ees4-- g4-- f4-- | % 11
  ees4-- g4-- g4-- f4-- | % 12
  d4--\< f4-- a4-- ees4-- | % 13
  g4-- bes4-- bes4-- a4-- | % 14
  bes4-- d4-- f4-- bes4-- | % 15
  f4--\! a4-- a4-- g4-- | % 16
  \break
  \mark \default f2--\f a2-- | % 17
  f2-- a2-- | % 18
  f2-- a2-- | % 19
  f2-- a2-- | % 20
  bes2-- f2-- | % 21
  g2-- d2-- | % 22
  ees2-- g2-- | % 23
  f2-- a2-- | % 24
  \break
  \mark \default bes2 bes2 | % 25
  d1 | % 26
  ees2 ees2 | % 27
  ees1 | % 28
  ees4\> ees4 ees2 | % 29
  ees4 ees4 ees2 | % 30
  a2^\markup { \italic "rit." } a2 | % 31
  bes1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Euph." } { \clef "bass" \time 4/4 \key bes \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default f2--\mp f2-- | % 9
  f1-- | % 10
  g2-- g4 g4 | % 11
  g4 g4 g2-- | % 12
  a1--\< | % 13
  bes2-- g4 g4 | % 14
  f4 f4 f2-- | % 15
  a2--\! a4 a4 | % 16
  \break
  \mark \default a2--\f f2-- | % 17
  f1-- | % 18
  f2-- a4 a4 | % 19
  a4 f4 f2-- | % 20
  f1-- | % 21
  bes2-- g4 g4 | % 22
  ees4 ees4 g2-- | % 23
  a2-- a4 a4 | % 24
  \break
  \mark \default f2 f2 | % 25
  f1 | % 26
  g2 g2 | % 27
  g1 | % 28
  g4\> g4 g2 | % 29
  g4 g4 g2 | % 30
  f2^\markup { \italic "rit." } f2 | % 31
  f1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Euph. TC" } { \clef "bass" \time 4/4 \key bes \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default f2--\mp f2-- | % 9
  f1-- | % 10
  g2-- g4 g4 | % 11
  g4 g4 g2-- | % 12
  a1--\< | % 13
  bes2-- g4 g4 | % 14
  f4 f4 f2-- | % 15
  a2--\! a4 a4 | % 16
  \break
  \mark \default a2--\f f2-- | % 17
  f1-- | % 18
  f2-- a4 a4 | % 19
  a4 f4 f2-- | % 20
  f1-- | % 21
  bes2-- g4 g4 | % 22
  ees4 ees4 g2-- | % 23
  a2-- a4 a4 | % 24
  \break
  \mark \default f2 f2 | % 25
  f1 | % 26
  g2 g2 | % 27
  g1 | % 28
  g4\> g4 g2 | % 29
  g4 g4 g2 | % 30
  f2^\markup { \italic "rit." } f2 | % 31
  f1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tuba" } { \clef "bass" \time 4/4 \key bes \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default bes,4--\mp d,4-- f,4-- bes,4-- | % 9
  bes,4-- f,4-- f,4-- bes,4-- | % 10
  ees,4-- ees,4-- g,4-- f,4-- | % 11
  ees,4-- g,4-- g,4-- f,4-- | % 12
  d,4--\< f,4-- a,4-- ees,4-- | % 13
  g,4-- bes,4-- bes,4-- a,4-- | % 14
  bes,4-- d,4-- f,4-- bes,4-- | % 15
  f,4--\! a,4-- a,4-- g,4-- | % 16
  \break
  \mark \default f,2--\f a,2-- | % 17
  f,2-- a,2-- | % 18
  f,2-- a,2-- | % 19
  f,2-- a,2-- | % 20
  bes,2-- f,2-- | % 21
  g,2-- d,2-- | % 22
  ees,2-- g,2-- | % 23
  f,2-- a,2-- | % 24
  \break
  \mark \default bes,2 bes,2 | % 25
  d,1 | % 26
  ees,2 ees,2 | % 27
  ees,1 | % 28
  ees,4\> ees,4 ees,2 | % 29
  ees,4 ees,4 ees,2 | % 30
  a,2^\markup { \italic "rit." } a,2 | % 31
  bes,1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bass" } { \clef "bass" \time 4/4 \key bes \major \mark \default bes,4-.\mp r4 f,4-. r4 | % 1
  d,4-. r4 a,4-. r4 | % 2
  ees,4-. r4 bes,4-. r4 | % 3
  ees,4-. r4 g,4-. r4 | % 4
  f,4-. r4 a,4-. r4 | % 5
  f,4-. r4 a,4-. r4 | % 6
  a,4-. r4 a,4-. r4 | % 7
  bes,4-. r4 f,4-. r4 | % 8
  \break
  \mark \default bes,4-- d,4-- f,4-- bes,4-- | % 9
  bes,4-- f,4-- f,4-- bes,4-- | % 10
  ees,4-- ees,4-- g,4-- f,4-- | % 11
  ees,4-- g,4-- g,4-- f,4-- | % 12
  d,4--\< f,4-- a,4-- ees,4-- | % 13
  g,4-- bes,4-- bes,4-- a,4-- | % 14
  bes,4-- d,4-- f,4-- bes,4-- | % 15
  f,4--\! a,4-- a,4-- g,4-- | % 16
  \break
  \mark \default f,2--\f a,2-- | % 17
  f,2-- a,2-- | % 18
  f,2-- a,2-- | % 19
  f,2-- a,2-- | % 20
  bes,2-- f,2-- | % 21
  g,2-- d,2-- | % 22
  ees,2-- g,2-- | % 23
  f,2-- a,2-- | % 24
  \break
  \mark \default bes,2 bes,2 | % 25
  d,1 | % 26
  ees,2 ees,2 | % 27
  ees,1 | % 28
  ees,4\> ees,4 ees,2 | % 29
  ees,4 ees,4 ees,2 | % 30
  a,2^\markup { \italic "rit." } a,2 | % 31
  bes,1\!\mp | % 32
 \bar "|." } >>
\new StaffGroup << \new Staff \with { instrumentName = "Timp." } { \clef "bass" \time 4/4 \mark \default bes,1--\mp | % 1
  R1*4/4 | % 2
  bes,1-- | % 3
  R1*4/4 | % 4
  f,1-- | % 5
  R1*4/4 | % 6
  f,1-- | % 7
  bes,1-- | % 8
  \break
  \mark \default bes,1-- | % 9
  R1*4/4 | % 10
  bes,1-- | % 11
  R1*4/4 | % 12
  f,1--\< | % 13
  R1*4/4 | % 14
  bes,1-- | % 15
  f,1--\! | % 16
  \break
  \mark \default f,1--\f | % 17
  R1*4/4 | % 18
  f,1-- | % 19
  R1*4/4 | % 20
  bes,1-- | % 21
  R1*4/4 | % 22
  bes,1-- | % 23
  f,1-- | % 24
  \break
  \mark \default bes,1-- | % 25
  R1*4/4 | % 26
  bes,1-- | % 27
  R1*4/4 | % 28
  bes,1--\> | % 29
  R1*4/4 | % 30
  f,1--^\markup { \italic "rit." } | % 31
  bes,1--\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Mal." } { \clef "treble" \time 4/4 \key bes \major \mark \default r4 f''4-.\mp r4 bes'4-. | % 1
  r4 a''4-. r4 f''4-. | % 2
  r4 ees''4-. r4 g''4-. | % 3
  r4 g''4-. r4 ees''4-. | % 4
  r4 f''4-. r4 a''4-. | % 5
  r4 a''4-. r4 f''4-. | % 6
  r4 f''4-. r4 a''4-. | % 7
  r4 bes'4-. r4 f''4-. | % 8
  \break
  \mark \default bes'4-- d''4-- f''4-- bes'4-- | % 9
  bes'4-- f''4-- d''4-- bes'4-- | % 10
  g'4-- c''4-- ees''4-- g''4-- | % 11
  g''4-- ees''4-- c''4-- g'4-- | % 12
  a'4--\< d''4-- f''4-- a''4-- | % 13
  g''4-- ees''4-- bes'4-- g'4-- | % 14
  bes'4-- d''4-- f''4-- bes'4-- | % 15
  a''4--\! f''4-- c''4-- a'4-- | % 16
  \break
  \mark \default a''4-.\f f''2-- a'4-. | % 17
  a''4-. f''2-- a'4-. | % 18
  a''4-. f''2-- a'4-. | % 19
  a''4-. f''2-- a'4-. | % 20
  bes'4-. f''2-- d''4-. | % 21
  g''4-. d''2-- g'4-. | % 22
  g''4-. ees''2-- g'4-. | % 23
  a''4-. f''2-- a'4-. | % 24
  \break
  \mark \default bes'4-- r4 f''4-- r4 | % 25
  a'4-- r4 a''4-- r4 | % 26
  g''4-- r4 ees''4-- r4 | % 27
  g'4-- r4 g''4-- r4 | % 28
  g''4--\> r4 ees''4-- r4 | % 29
  g'4-- r4 g''4-- r4 | % 30
  a''4--^\markup { \italic "rit." } r4 f''4-- r4 | % 31
  d''4--\!\mp r4 bes'4-- r4 | % 32
 \bar "|." }
\new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = "S.D./B.D./Aux" } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\f sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4 r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8 sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4 r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >> >> >> } }

\bookpart { \header { title = "No. 2"  footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \header { piece = "No. 2" opus = "Aim each short note at the long note it leads to, and let the long note sing. The music grows to its loudest point in the third phrase and then settles into the ending: pace your volume." } << \new StaffGroup << \new Staff \with { instrumentName = "Fl. 1" } { \clef "treble" \time 4/4 \key ees \major \tempo "Moderato" 4 = 88 \mark \default R1*4/4 | % 1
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
  r4 c''4-. r4 c''4-. | % 14
  r4 c''4-. r4 c''4-. | % 15
  r4 d''4-.\! r4 d''4-. | % 16
  \break
  \mark \default g'4\f aes'4 bes'2 | % 17
  g'1 | % 18
  bes'4 c''4 d''2 | % 19
  bes'1 | % 20
  c''4 d''4 ees''2 | % 21
  c''1 | % 22
  c''4 bes'4 aes'2 | % 23
  bes'1 | % 24
  \break
  \mark \default g''4-- g''2-- g''4-- | % 25
  g''4-- g''2-- g''4-- | % 26
  f''4-- f''2-- f''4-- | % 27
  ees''4-- ees''2-- ees''4-- | % 28
  ees''4--\> ees''2-- ees''4-- | % 29
  f''4-- f''2-- f''4-- | % 30
  f''4--^\markup { \italic "rit." } f''2-- f''4-- | % 31
  g''4--\!\mp g''2-- g''4-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Fl. 2" } { \clef "treble" \time 4/4 \key ees \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g'4\mp f'4 ees'2 | % 9
  g'1 | % 10
  f'4 ees'4 d'2 | % 11
  f'1 | % 12
  g'4\< aes'4 bes'2 | % 13
  aes'4 bes'4 c''2 | % 14
  c''4 bes'4 aes'2 | % 15
  bes'1\! | % 16
  \break
  \mark \default ees''1--\f | % 17
  ees''1-- | % 18
  d''1-- | % 19
  ees''1-- | % 20
  ees''1-- | % 21
  ees''1-- | % 22
  f''1-- | % 23
  d''1-- | % 24
  \break
  \mark \default g'2 aes'2 | % 25
  bes'1 | % 26
  f'2 g'2 | % 27
  aes'1 | % 28
  c''4\> c''4 bes'2 | % 29
  aes'4 g'4 f'2 | % 30
  bes'2^\markup { \italic "rit." } f'2 | % 31
  ees'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Ob. 1" } { \clef "treble" \time 4/4 \key ees \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 bes'4-.\mp r4 bes'4-. | % 9
  r4 bes'4-. r4 bes'4-. | % 10
  r4 bes'4-. r4 bes'4-. | % 11
  r4 bes'4-. r4 bes'4-. | % 12
  r4 bes'4-.\< r4 bes'4-. | % 13
  r4 aes'4-. r4 aes'4-. | % 14
  r4 aes'4-. r4 aes'4-. | % 15
  r4 bes'4-.\! r4 bes'4-. | % 16
  \break
  \mark \default ees'1--\f | % 17
  ees'1-- | % 18
  d'1-- | % 19
  ees'1-- | % 20
  ees'1-- | % 21
  ees'1-- | % 22
  f'1-- | % 23
  d'1-- | % 24
  \break
  \mark \default bes'4-- bes'2-- bes'4-- | % 25
  bes'4-- bes'2-- bes'4-- | % 26
  c''4-- c''2-- c''4-- | % 27
  c''4-- c''2-- c''4-- | % 28
  c''4--\> c''2-- c''4-- | % 29
  c''4-- c''2-- c''4-- | % 30
  bes'4--^\markup { \italic "rit." } bes'2-- bes'4-- | % 31
  bes'4--\!\mp bes'2-- bes'4-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Ob. 2" } { \clef "treble" \time 4/4 \key ees \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 ees'4-.\mp r4 ees'4-. | % 9
  r4 ees'4-. r4 ees'4-. | % 10
  r4 d'4-. r4 d'4-. | % 11
  r4 d'4-. r4 d'4-. | % 12
  r4 ees'4-.\< r4 ees'4-. | % 13
  r4 c'4-. r4 c'4-. | % 14
  r4 c'4-. r4 c'4-. | % 15
  r4 d'4-.\! r4 d'4-. | % 16
  \break
  \mark \default bes'1--\f | % 17
  bes'1-- | % 18
  bes'1-- | % 19
  g'1-- | % 20
  g'1-- | % 21
  aes'1-- | % 22
  aes'1-- | % 23
  bes'1-- | % 24
  \break
  \mark \default g'4-- g'2-- g'4-- | % 25
  g'4-- g'2-- g'4-- | % 26
  f'4-- f'2-- f'4-- | % 27
  ees'4-- ees'2-- ees'4-- | % 28
  ees'4--\> ees'2-- ees'4-- | % 29
  f'4-- f'2-- f'4-- | % 30
  f'4--^\markup { \italic "rit." } f'2-- f'4-- | % 31
  g'4--\!\mp g'2-- g'4-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bsn. 1" } { \clef "bass" \time 4/4 \key ees \major \mark \default r4 g2--\mp g4-- | % 1
  r4 g2-- g4-- | % 2
  r4 aes2-- aes4-- | % 3
  r4 bes2-- bes4-- | % 4
  r4 bes2-- bes4-- | % 5
  r4 bes2-- bes4-- | % 6
  r4 bes2-- bes4-- | % 7
  r4 bes2-- bes4-- | % 8
  \break
  \mark \default r4 bes4-. r4 bes4-. | % 9
  r4 bes4-. r4 bes4-. | % 10
  r4 bes4-. r4 bes4-. | % 11
  r4 bes4-. r4 bes4-. | % 12
  r4 bes4-.\< r4 bes4-. | % 13
  r4 aes4-. r4 aes4-. | % 14
  r4 aes4-. r4 aes4-. | % 15
  r4 bes4-.\! r4 bes4-. | % 16
  \break
  \mark \default bes1--\f | % 17
  bes1-- | % 18
  bes1-- | % 19
  g1-- | % 20
  g1-- | % 21
  aes1-- | % 22
  aes1-- | % 23
  bes1-- | % 24
  \break
  \mark \default bes,4-- bes,2-- bes,4-- | % 25
  bes,4-- bes,2-- bes,4-- | % 26
  c4-- c2-- c4-- | % 27
  c4-- c2-- c4-- | % 28
  c4--\> c2-- c4-- | % 29
  c4-- c2-- c4-- | % 30
  bes,4--^\markup { \italic "rit." } bes,2-- bes,4-- | % 31
  bes,4--\!\mp bes,2-- bes,4-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bsn. 2" } { \clef "bass" \time 4/4 \key ees \major \mark \default ees,1--\mp | % 1
  ees,1-- | % 2
  f,1-- | % 3
  bes,1-- | % 4
  ees,1-- | % 5
  ees,1-- | % 6
  d,1-- | % 7
  ees,1-- | % 8
  \break
  \mark \default ees,4-. r4 bes,4-. r4 | % 9
  ees,4-. r4 bes,4-. r4 | % 10
  bes,4-. r4 f,4-. r4 | % 11
  bes,4-. r4 f,4-. r4 | % 12
  ees,4-.\< r4 bes,4-. r4 | % 13
  aes,4-. r4 ees,4-. r4 | % 14
  f,4-. r4 aes,4-. r4 | % 15
  bes,4-.\! r4 f,4-. r4 | % 16
  \break
  \mark \default ees,4--\f g,4-- bes,4-- f,4-- | % 17
  ees,4-- bes,4-- bes,4-- f,4-- | % 18
  bes,4-- d,4-- f,4-- bes,4-- | % 19
  ees,4-- bes,4-- bes,4-- f,4-- | % 20
  ees,4-- ees,4-- g,4-- f,4-- | % 21
  aes,4-- ees,4-- ees,4-- bes,4-- | % 22
  f,4-- aes,4-- aes,4-- g,4-- | % 23
  bes,4-- f,4-- f,4-- bes,4-- | % 24
  \break
  \mark \default ees,2-- bes,2-- | % 25
  ees,2-- bes,2-- | % 26
  aes,2-- aes,2-- | % 27
  aes,2-- ees,2-- | % 28
  aes,2--\> ees,2-- | % 29
  f,2-- aes,2-- | % 30
  d,2--^\markup { \italic "rit." } f,2-- | % 31
  ees,2--\!\mp bes,2-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 1" } { \clef "treble" \time 4/4 \key ees \major \mark \default R1*4/4 | % 1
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
  r4 c''4-. r4 c''4-. | % 14
  r4 c''4-. r4 c''4-. | % 15
  r4 d''4-.\! r4 d''4-. | % 16
  \break
  \mark \default g'4\f aes'4 bes'2 | % 17
  g'1 | % 18
  bes'4 c''4 d''2 | % 19
  bes'1 | % 20
  c''4 d''4 ees''2 | % 21
  c''1 | % 22
  c''4 bes'4 aes'2 | % 23
  bes'1 | % 24
  \break
  \mark \default g'4-- g'2-- g'4-- | % 25
  g'4-- g'2-- g'4-- | % 26
  f'4-- f'2-- f'4-- | % 27
  ees'4-- ees'2-- ees'4-- | % 28
  ees'4--\> ees'2-- ees'4-- | % 29
  f'4-- f'2-- f'4-- | % 30
  f'4--^\markup { \italic "rit." } f'2-- f'4-- | % 31
  g'4--\!\mp g'2-- g'4-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 2" } { \clef "treble" \time 4/4 \key ees \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 bes'4-.\mp r4 bes'4-. | % 9
  r4 bes'4-. r4 bes'4-. | % 10
  r4 bes'4-. r4 bes'4-. | % 11
  r4 bes'4-. r4 bes'4-. | % 12
  r4 bes'4-.\< r4 bes'4-. | % 13
  r4 aes'4-. r4 aes'4-. | % 14
  r4 aes'4-. r4 aes'4-. | % 15
  r4 bes'4-.\! r4 bes'4-. | % 16
  \break
  \mark \default ees'1--\f | % 17
  ees'1-- | % 18
  d'1-- | % 19
  ees'1-- | % 20
  ees'1-- | % 21
  ees'1-- | % 22
  f'1-- | % 23
  d'1-- | % 24
  \break
  \mark \default bes'4-- bes'2-- bes'4-- | % 25
  bes'4-- bes'2-- bes'4-- | % 26
  c''4-- c''2-- c''4-- | % 27
  c''4-- c''2-- c''4-- | % 28
  c''4--\> c''2-- c''4-- | % 29
  c''4-- c''2-- c''4-- | % 30
  bes'4--^\markup { \italic "rit." } bes'2-- bes'4-- | % 31
  bes'4--\!\mp bes'2-- bes'4-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 3" } { \clef "treble" \time 4/4 \key ees \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g4\mp f4 ees2 | % 9
  g1 | % 10
  f4 ees4 d2 | % 11
  f1 | % 12
  g4\< aes4 bes2 | % 13
  aes4 bes4 c'2 | % 14
  c'4 bes4 aes2 | % 15
  bes1\! | % 16
  \break
  \mark \default bes1--\f | % 17
  bes1-- | % 18
  bes1-- | % 19
  g1-- | % 20
  g1-- | % 21
  aes1-- | % 22
  aes1-- | % 23
  bes1-- | % 24
  \break
  \mark \default g2 aes2 | % 25
  bes1 | % 26
  f2 g2 | % 27
  aes1 | % 28
  c'4\> c'4 bes2 | % 29
  aes4 g4 f2 | % 30
  bes2^\markup { \italic "rit." } f2 | % 31
  ees1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "B. Cl." } { \clef "bass" \time 4/4 \key ees \major \mark \default R1*4/4 | % 1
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
  r4 bes4-. r4 bes4-. | % 11
  r4 bes4-. r4 bes4-. | % 12
  r4 bes4-.\< r4 bes4-. | % 13
  r4 aes4-. r4 aes4-. | % 14
  r4 aes4-. r4 aes4-. | % 15
  r4 bes4-.\! r4 bes4-. | % 16
  \break
  \mark \default bes1--\f | % 17
  bes1-- | % 18
  bes1-- | % 19
  g1-- | % 20
  g1-- | % 21
  aes1-- | % 22
  aes1-- | % 23
  bes1-- | % 24
  \break
  \mark \default bes,4-- bes,2-- bes,4-- | % 25
  bes,4-- bes,2-- bes,4-- | % 26
  c4-- c2-- c4-- | % 27
  c4-- c2-- c4-- | % 28
  c4--\> c2-- c4-- | % 29
  c4-- c2-- c4-- | % 30
  bes,4--^\markup { \italic "rit." } bes,2-- bes,4-- | % 31
  bes,4--\!\mp bes,2-- bes,4-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "A. Sx. 1" } { \clef "treble" \time 4/4 \key ees \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 bes'4-.\mp r4 bes'4-. | % 9
  r4 bes'4-. r4 bes'4-. | % 10
  r4 bes'4-. r4 bes'4-. | % 11
  r4 bes'4-. r4 bes'4-. | % 12
  r4 bes'4-.\< r4 bes'4-. | % 13
  r4 aes'4-. r4 aes'4-. | % 14
  r4 aes'4-. r4 aes'4-. | % 15
  r4 bes'4-.\! r4 bes'4-. | % 16
  \break
  \mark \default ees'2--\f g'2-- | % 17
  bes'4 bes'4 bes'2-- | % 18
  f'2-- f'4 f'4 | % 19
  g'4 g'4 g'4 g'4 | % 20
  g'1-- | % 21
  aes'4 aes'4 aes'4 aes'4 | % 22
  aes'4 aes'4 f'2-- | % 23
  f'2-- f'4 f'4 | % 24
  \break
  \mark \default bes4-- bes2-- bes4-- | % 25
  bes4-- bes2-- bes4-- | % 26
  c'4-- c'2-- c'4-- | % 27
  c'4-- c'2-- c'4-- | % 28
  c'4--\> c'2-- c'4-- | % 29
  c'4-- c'2-- c'4-- | % 30
  bes4--^\markup { \italic "rit." } bes2-- bes4-- | % 31
  bes4--\!\mp bes2-- bes4-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "A. Sx. 2" } { \clef "treble" \time 4/4 \key ees \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default ees'2--\mp g'2-- | % 9
  bes'4 bes'4 bes'2-- | % 10
  bes'2-- bes'4 bes'4 | % 11
  bes'4 bes'4 bes'4 bes'4 | % 12
  bes'1--\< | % 13
  ees'2-- ees'4 ees'4 | % 14
  aes'4 aes'4 f'2-- | % 15
  f'2--\! f'4 f'4 | % 16
  \break
  \mark \default bes1--\f | % 17
  bes1-- | % 18
  bes1-- | % 19
  g1-- | % 20
  g1-- | % 21
  aes1-- | % 22
  aes1-- | % 23
  bes1-- | % 24
  \break
  \mark \default ees'4 ees'4 ees'4 ees'4 | % 25
  g'4 g'4 g'2-- | % 26
  aes'2-- aes'4 aes'4 | % 27
  ees'4 ees'4 ees'4 ees'4 | % 28
  ees'1--\> | % 29
  f'2-- aes'4 aes'4 | % 30
  f'4^\markup { \italic "rit." } f'4 f'2-- | % 31
  g'2--\!\mp g'4 g'4 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "T. Sx." } { \clef "treble_8" \time 4/4 \key ees \major \mark \default r4 g2--\mp g4-- | % 1
  r4 g2-- g4-- | % 2
  r4 aes2-- aes4-- | % 3
  r4 bes2-- bes4-- | % 4
  r4 bes2-- bes4-- | % 5
  r4 bes2-- bes4-- | % 6
  r4 bes2-- bes4-- | % 7
  r4 bes2-- bes4-- | % 8
  \break
  \mark \default r4 bes4-. r4 bes4-. | % 9
  r4 bes4-. r4 bes4-. | % 10
  r4 bes4-. r4 bes4-. | % 11
  r4 bes4-. r4 bes4-. | % 12
  r4 bes4-.\< r4 bes4-. | % 13
  r4 aes4-. r4 aes4-. | % 14
  r4 aes4-. r4 aes4-. | % 15
  r4 bes4-.\! r4 bes4-. | % 16
  \break
  \mark \default bes1--\f | % 17
  bes1-- | % 18
  bes1-- | % 19
  g1-- | % 20
  g1-- | % 21
  aes1-- | % 22
  aes1-- | % 23
  bes1-- | % 24
  \break
  \mark \default bes4-- bes2-- bes4-- | % 25
  bes4-- bes2-- bes4-- | % 26
  c'4-- c'2-- c'4-- | % 27
  c'4-- c'2-- c'4-- | % 28
  c'4--\> c'2-- c'4-- | % 29
  c'4-- c'2-- c'4-- | % 30
  bes4--^\markup { \italic "rit." } bes2-- bes4-- | % 31
  bes4--\!\mp bes2-- bes4-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "B. Sx." } { \clef "bass" \time 4/4 \key ees \major \mark \default ees,1--\mp | % 1
  ees,1-- | % 2
  f,1-- | % 3
  bes,1-- | % 4
  ees,1-- | % 5
  ees,1-- | % 6
  d,1-- | % 7
  ees,1-- | % 8
  \break
  \mark \default ees,4-. r4 bes,4-. r4 | % 9
  ees,4-. r4 bes,4-. r4 | % 10
  bes,4-. r4 f,4-. r4 | % 11
  bes,4-. r4 f,4-. r4 | % 12
  ees,4-.\< r4 bes,4-. r4 | % 13
  aes,4-. r4 ees,4-. r4 | % 14
  f,4-. r4 aes,4-. r4 | % 15
  bes,4-.\! r4 f,4-. r4 | % 16
  \break
  \mark \default ees,4--\f g,4-- bes,4-- f,4-- | % 17
  ees,4-- bes,4-- bes,4-- f,4-- | % 18
  bes,4-- d,4-- f,4-- bes,4-- | % 19
  ees,4-- bes,4-- bes,4-- f,4-- | % 20
  ees,4-- ees,4-- g,4-- f,4-- | % 21
  aes,4-- ees,4-- ees,4-- bes,4-- | % 22
  f,4-- aes,4-- aes,4-- g,4-- | % 23
  bes,4-- f,4-- f,4-- bes,4-- | % 24
  \break
  \mark \default ees,2-- bes,2-- | % 25
  ees,2-- bes,2-- | % 26
  aes,2-- aes,2-- | % 27
  aes,2-- ees,2-- | % 28
  aes,2--\> ees,2-- | % 29
  f,2-- aes,2-- | % 30
  d,2--^\markup { \italic "rit." } f,2-- | % 31
  ees,2--\!\mp bes,2-- | % 32
 \bar "|." } >>
\new StaffGroup << \new Staff \with { instrumentName = "Tpt. 1" } { \clef "treble" \time 4/4 \key ees \major \mark \default g'4\mp aes'4 bes'2 | % 1
  g'1 | % 2
  f'4 g'4 aes'2 | % 3
  f'1 | % 4
  g'2 bes'2 | % 5
  g'1 | % 6
  bes'4 aes'4 f'2 | % 7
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
  \mark \default g'4\f aes'4 bes'2 | % 17
  g'1 | % 18
  bes'4 c''4 d''2 | % 19
  bes'1 | % 20
  c''4 d''4 ees''2 | % 21
  c''1 | % 22
  c''4 bes'4 aes'2 | % 23
  bes'1 | % 24
  \break
  \mark \default g'4-- g'2-- g'4-- | % 25
  g'4-- g'2-- g'4-- | % 26
  f'4-- f'2-- f'4-- | % 27
  ees'4-- ees'2-- ees'4-- | % 28
  ees'4--\> ees'2-- ees'4-- | % 29
  f'4-- f'2-- f'4-- | % 30
  f'4--^\markup { \italic "rit." } f'2-- f'4-- | % 31
  g'4--\!\mp g'2-- g'4-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tpt. 2" } { \clef "treble" \time 4/4 \key ees \major \mark \default ees'2--\mp ees'2-- | % 1
  c'2-- c'2-- | % 2
  c'2-- c'2-- | % 3
  d'2-- d'2-- | % 4
  ees'2-- ees'2-- | % 5
  ees'2-- ees'2-- | % 6
  f'2-- f'2-- | % 7
  g'2-- g'2-- | % 8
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
  \mark \default ees'1--\f | % 17
  ees'1-- | % 18
  d'1-- | % 19
  ees'1-- | % 20
  ees'1-- | % 21
  ees'1-- | % 22
  f'1-- | % 23
  d'1-- | % 24
  \break
  \mark \default bes'4-- bes'2-- bes'4-- | % 25
  bes'4-- bes'2-- bes'4-- | % 26
  c''4-- c''2-- c''4-- | % 27
  c''4-- c''2-- c''4-- | % 28
  c''4--\> c''2-- c''4-- | % 29
  c''4-- c''2-- c''4-- | % 30
  bes'4--^\markup { \italic "rit." } bes'2-- bes'4-- | % 31
  bes'4--\!\mp bes'2-- bes'4-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tpt. 3" } { \clef "treble" \time 4/4 \key ees \major \mark \default r4 g'2--\mp g'4-- | % 1
  r4 g'2-- g'4-- | % 2
  r4 aes'2-- aes'4-- | % 3
  r4 bes'2-- bes'4-- | % 4
  r4 bes'2-- bes'4-- | % 5
  r4 bes'2-- bes'4-- | % 6
  r4 bes'2-- bes'4-- | % 7
  r4 bes'2-- bes'4-- | % 8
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
  \mark \default bes'1--\f | % 17
  bes'1-- | % 18
  bes'1-- | % 19
  g'1-- | % 20
  g'1-- | % 21
  aes'1-- | % 22
  aes'1-- | % 23
  bes'1-- | % 24
  \break
  \mark \default g'2 aes'2 | % 25
  bes'1 | % 26
  f'2 g'2 | % 27
  aes'1 | % 28
  c''4\> c''4 bes'2 | % 29
  aes'4 g'4 f'2 | % 30
  bes'2^\markup { \italic "rit." } f'2 | % 31
  ees'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Hn. 1" } { \clef "treble" \time 4/4 \key ees \major \mark \default ees'2--\mp ees'2-- | % 1
  c'2-- c'2-- | % 2
  c'2-- c'2-- | % 3
  d'2-- d'2-- | % 4
  ees'2-- ees'2-- | % 5
  ees'2-- ees'2-- | % 6
  f'2-- f'2-- | % 7
  g'2-- g'2-- | % 8
  \break
  \mark \default r4 bes4-. r4 bes4-. | % 9
  r4 bes4-. r4 bes4-. | % 10
  r4 bes4-. r4 bes4-. | % 11
  r4 bes4-. r4 bes4-. | % 12
  r4 bes4-.\< r4 bes4-. | % 13
  r4 aes4-. r4 aes4-. | % 14
  r4 aes4-. r4 aes4-. | % 15
  r4 bes4-.\! r4 bes4-. | % 16
  \break
  \mark \default ees'1--\f | % 17
  ees'1-- | % 18
  d'1-- | % 19
  ees'1-- | % 20
  ees'1-- | % 21
  ees'1-- | % 22
  f'1-- | % 23
  d'1-- | % 24
  \break
  \mark \default bes4-- bes2-- bes4-- | % 25
  bes4-- bes2-- bes4-- | % 26
  c'4-- c'2-- c'4-- | % 27
  c'4-- c'2-- c'4-- | % 28
  c'4--\> c'2-- c'4-- | % 29
  c'4-- c'2-- c'4-- | % 30
  bes4--^\markup { \italic "rit." } bes2-- bes4-- | % 31
  bes4--\!\mp bes2-- bes4-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Hn. 2" } { \clef "treble" \time 4/4 \key ees \major \mark \default r4 g2--\mp g4-- | % 1
  r4 g2-- g4-- | % 2
  r4 aes2-- aes4-- | % 3
  r4 bes2-- bes4-- | % 4
  r4 bes2-- bes4-- | % 5
  r4 bes2-- bes4-- | % 6
  r4 bes2-- bes4-- | % 7
  r4 bes2-- bes4-- | % 8
  \break
  \mark \default r4 ees'4-. r4 ees'4-. | % 9
  r4 ees'4-. r4 ees'4-. | % 10
  r4 d'4-. r4 d'4-. | % 11
  r4 d'4-. r4 d'4-. | % 12
  r4 ees'4-.\< r4 ees'4-. | % 13
  r4 c'4-. r4 c'4-. | % 14
  r4 c'4-. r4 c'4-. | % 15
  r4 d'4-.\! r4 d'4-. | % 16
  \break
  \mark \default bes1--\f | % 17
  bes1-- | % 18
  bes1-- | % 19
  g1-- | % 20
  g1-- | % 21
  aes1-- | % 22
  aes1-- | % 23
  bes1-- | % 24
  \break
  \mark \default g'4-- g'2-- g'4-- | % 25
  g'4-- g'2-- g'4-- | % 26
  f'4-- f'2-- f'4-- | % 27
  ees'4-- ees'2-- ees'4-- | % 28
  ees'4--\> ees'2-- ees'4-- | % 29
  f'4-- f'2-- f'4-- | % 30
  f'4--^\markup { \italic "rit." } f'2-- f'4-- | % 31
  g'4--\!\mp g'2-- g'4-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 1" } { \clef "bass" \time 4/4 \key ees \major \mark \default ees2--\mp ees2-- | % 1
  c2-- c2-- | % 2
  c2-- c2-- | % 3
  d2-- d2-- | % 4
  ees2-- ees2-- | % 5
  ees2-- ees2-- | % 6
  f2-- f2-- | % 7
  g2-- g2-- | % 8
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
  \mark \default ees2--\f g2-- | % 17
  bes4 bes4 bes2-- | % 18
  f2-- f4 f4 | % 19
  g4 g4 g4 g4 | % 20
  g1-- | % 21
  aes4 aes4 aes4 aes4 | % 22
  aes4 aes4 f2-- | % 23
  f2-- f4 f4 | % 24
  \break
  \mark \default ees4 ees4 ees4 ees4 | % 25
  g4 g4 g2-- | % 26
  aes2-- aes4 aes4 | % 27
  ees4 ees4 ees4 ees4 | % 28
  ees1--\> | % 29
  f2-- aes4 aes4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 2" } { \clef "bass" \time 4/4 \key ees \major \mark \default r4 g2--\mp g4-- | % 1
  r4 g2-- g4-- | % 2
  r4 aes2-- aes4-- | % 3
  r4 bes2-- bes4-- | % 4
  r4 bes2-- bes4-- | % 5
  r4 bes2-- bes4-- | % 6
  r4 bes2-- bes4-- | % 7
  r4 bes2-- bes4-- | % 8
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
  \mark \default bes1--\f | % 17
  bes1-- | % 18
  bes1-- | % 19
  g1-- | % 20
  g1-- | % 21
  aes1-- | % 22
  aes1-- | % 23
  bes1-- | % 24
  \break
  \mark \default bes,4-- bes,2-- bes,4-- | % 25
  bes,4-- bes,2-- bes,4-- | % 26
  c4-- c2-- c4-- | % 27
  c4-- c2-- c4-- | % 28
  c4--\> c2-- c4-- | % 29
  c4-- c2-- c4-- | % 30
  bes,4--^\markup { \italic "rit." } bes,2-- bes,4-- | % 31
  bes,4--\!\mp bes,2-- bes,4-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 3" } { \clef "bass" \time 4/4 \key ees \major \mark \default ees1--\mp | % 1
  ees1-- | % 2
  f1-- | % 3
  bes1-- | % 4
  ees1-- | % 5
  ees1-- | % 6
  d1-- | % 7
  ees1-- | % 8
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
  \mark \default ees4--\f g4-- bes4-- f4-- | % 17
  ees4-- bes4-- bes4-- f4-- | % 18
  bes4-- d4-- f4-- bes4-- | % 19
  ees4-- bes4-- bes4-- f4-- | % 20
  ees4-- ees4-- g4-- f4-- | % 21
  aes4-- ees4-- ees4-- bes4-- | % 22
  f4-- aes4-- aes4-- g4-- | % 23
  bes4-- f4-- f4-- bes4-- | % 24
  \break
  \mark \default ees2-- bes2-- | % 25
  ees2-- bes2-- | % 26
  aes2-- aes2-- | % 27
  aes2-- ees2-- | % 28
  aes2--\> ees2-- | % 29
  f2-- aes2-- | % 30
  d2--^\markup { \italic "rit." } f2-- | % 31
  ees2--\!\mp bes2-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Euph." } { \clef "bass" \time 4/4 \key ees \major \mark \default r4 g2--\mp g4-- | % 1
  r4 g2-- g4-- | % 2
  r4 aes2-- aes4-- | % 3
  r4 bes2-- bes4-- | % 4
  r4 bes2-- bes4-- | % 5
  r4 bes2-- bes4-- | % 6
  r4 bes2-- bes4-- | % 7
  r4 bes2-- bes4-- | % 8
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
  \mark \default ees2--\f g2-- | % 17
  bes4 bes4 bes2-- | % 18
  f2-- f4 f4 | % 19
  g4 g4 g4 g4 | % 20
  g1-- | % 21
  aes4 aes4 aes4 aes4 | % 22
  aes4 aes4 f2-- | % 23
  f2-- f4 f4 | % 24
  \break
  \mark \default ees4 ees4 ees4 ees4 | % 25
  g4 g4 g2-- | % 26
  aes2-- aes4 aes4 | % 27
  ees4 ees4 ees4 ees4 | % 28
  ees1--\> | % 29
  f2-- aes4 aes4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Euph. TC" } { \clef "bass" \time 4/4 \key ees \major \mark \default r4 g2--\mp g4-- | % 1
  r4 g2-- g4-- | % 2
  r4 aes2-- aes4-- | % 3
  r4 bes2-- bes4-- | % 4
  r4 bes2-- bes4-- | % 5
  r4 bes2-- bes4-- | % 6
  r4 bes2-- bes4-- | % 7
  r4 bes2-- bes4-- | % 8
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
  \mark \default ees2--\f g2-- | % 17
  bes4 bes4 bes2-- | % 18
  f2-- f4 f4 | % 19
  g4 g4 g4 g4 | % 20
  g1-- | % 21
  aes4 aes4 aes4 aes4 | % 22
  aes4 aes4 f2-- | % 23
  f2-- f4 f4 | % 24
  \break
  \mark \default ees4 ees4 ees4 ees4 | % 25
  g4 g4 g2-- | % 26
  aes2-- aes4 aes4 | % 27
  ees4 ees4 ees4 ees4 | % 28
  ees1--\> | % 29
  f2-- aes4 aes4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tuba" } { \clef "bass" \time 4/4 \key ees \major \mark \default ees,1--\mp | % 1
  ees,1-- | % 2
  f,1-- | % 3
  bes,1-- | % 4
  ees,1-- | % 5
  ees,1-- | % 6
  d,1-- | % 7
  ees,1-- | % 8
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
  \mark \default ees,4--\f g,4-- bes,4-- f,4-- | % 17
  ees,4-- bes,4-- bes,4-- f,4-- | % 18
  bes,4-- d,4-- f,4-- bes,4-- | % 19
  ees,4-- bes,4-- bes,4-- f,4-- | % 20
  ees,4-- ees,4-- g,4-- f,4-- | % 21
  aes,4-- ees,4-- ees,4-- bes,4-- | % 22
  f,4-- aes,4-- aes,4-- g,4-- | % 23
  bes,4-- f,4-- f,4-- bes,4-- | % 24
  \break
  \mark \default ees,2-- bes,2-- | % 25
  ees,2-- bes,2-- | % 26
  aes,2-- aes,2-- | % 27
  aes,2-- ees,2-- | % 28
  aes,2--\> ees,2-- | % 29
  f,2-- aes,2-- | % 30
  d,2--^\markup { \italic "rit." } f,2-- | % 31
  ees,2--\!\mp bes,2-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bass" } { \clef "bass" \time 4/4 \key ees \major \mark \default ees,1--\mp | % 1
  ees,1-- | % 2
  f,1-- | % 3
  bes,1-- | % 4
  ees,1-- | % 5
  ees,1-- | % 6
  d,1-- | % 7
  ees,1-- | % 8
  \break
  \mark \default ees,4-. r4 bes,4-. r4 | % 9
  ees,4-. r4 bes,4-. r4 | % 10
  bes,4-. r4 f,4-. r4 | % 11
  bes,4-. r4 f,4-. r4 | % 12
  ees,4-.\< r4 bes,4-. r4 | % 13
  aes,4-. r4 ees,4-. r4 | % 14
  f,4-. r4 aes,4-. r4 | % 15
  bes,4-.\! r4 f,4-. r4 | % 16
  \break
  \mark \default ees,4--\f g,4-- bes,4-- f,4-- | % 17
  ees,4-- bes,4-- bes,4-- f,4-- | % 18
  bes,4-- d,4-- f,4-- bes,4-- | % 19
  ees,4-- bes,4-- bes,4-- f,4-- | % 20
  ees,4-- ees,4-- g,4-- f,4-- | % 21
  aes,4-- ees,4-- ees,4-- bes,4-- | % 22
  f,4-- aes,4-- aes,4-- g,4-- | % 23
  bes,4-- f,4-- f,4-- bes,4-- | % 24
  \break
  \mark \default ees,2-- bes,2-- | % 25
  ees,2-- bes,2-- | % 26
  aes,2-- aes,2-- | % 27
  aes,2-- ees,2-- | % 28
  aes,2--\> ees,2-- | % 29
  f,2-- aes,2-- | % 30
  d,2--^\markup { \italic "rit." } f,2-- | % 31
  ees,2--\!\mp bes,2-- | % 32
 \bar "|." } >>
\new StaffGroup << \new Staff \with { instrumentName = "Timp." } { \clef "bass" \time 4/4 \mark \default ees1--\mp | % 1
  R1*4/4 | % 2
  ees1-- | % 3
  R1*4/4 | % 4
  ees1-- | % 5
  R1*4/4 | % 6
  bes,1-- | % 7
  ees1-- | % 8
  \break
  \mark \default ees1-- | % 9
  R1*4/4 | % 10
  bes,1-- | % 11
  R1*4/4 | % 12
  ees1--\< | % 13
  R1*4/4 | % 14
  ees1-- | % 15
  bes,1--\! | % 16
  \break
  \mark \default ees1--\f | % 17
  R1*4/4 | % 18
  bes,1-- | % 19
  R1*4/4 | % 20
  ees1-- | % 21
  R1*4/4 | % 22
  ees1-- | % 23
  bes,1-- | % 24
  \break
  \mark \default ees1-- | % 25
  R1*4/4 | % 26
  ees1-- | % 27
  R1*4/4 | % 28
  ees1--\> | % 29
  R1*4/4 | % 30
  bes,1--^\markup { \italic "rit." } | % 31
  ees1--\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Mal." } { \clef "treble" \time 4/4 \key ees \major \mark \default g''2--\mp ees''2-- | % 1
  g''2-- g'2-- | % 2
  aes''2-- f''2-- | % 3
  bes'2-- d''2-- | % 4
  g''2-- ees''2-- | % 5
  g''2-- g'2-- | % 6
  bes'2-- f''2-- | % 7
  g''2-- g'2-- | % 8
  \break
  \mark \default r4 ees''4-. r4 g''4-. | % 9
  r4 g''4-. r4 ees''4-. | % 10
  r4 f''4-. r4 bes'4-. | % 11
  r4 bes'4-. r4 f''4-. | % 12
  r4 ees''4-.\< r4 g''4-. | % 13
  r4 aes''4-. r4 ees''4-. | % 14
  r4 f''4-. r4 aes''4-. | % 15
  r4 bes'4-.\! r4 f''4-. | % 16
  \break
  \mark \default g'4--\f bes'4-- ees''4-- g''4-- | % 17
  g''4-- ees''4-- bes'4-- g'4-- | % 18
  bes'4-- d''4-- f''4-- bes'4-- | % 19
  g''4-- ees''4-- bes'4-- g'4-- | % 20
  g'4-- c''4-- ees''4-- g''4-- | % 21
  aes''4-- ees''4-- c''4-- aes'4-- | % 22
  aes'4-- c''4-- f''4-- aes''4-- | % 23
  bes'4-- f''4-- d''4-- bes'4-- | % 24
  \break
  \mark \default g''4-. ees''2-- g'4-. | % 25
  g''4-. ees''2-- g'4-. | % 26
  aes''4-. f''2-- aes'4-. | % 27
  aes''4-. ees''2-- aes'4-. | % 28
  aes''4-.\> ees''2-- aes'4-. | % 29
  aes''4-. f''2-- aes'4-. | % 30
  bes'4-.^\markup { \italic "rit." } f''2-- d''4-. | % 31
  g''4-.\!\mp ees''2-- g'4-. | % 32
 \bar "|." }
\new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = "S.D./B.D./Aux" } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\f sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4 r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8 sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4 r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >> >> >> } }

\bookpart { \header { title = "No. 3"  footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \header { piece = "No. 3" opus = "Aim each short note at the long note it leads to, and let the long note sing. Notice how the tune turns upside down in the second phrase, then returns; keep your tone even through the change." } << \new StaffGroup << \new Staff \with { instrumentName = "Fl. 1" } { \clef "treble" \time 4/4 \key f \major \tempo "Adagio" 4 = 60 \mark \default f'4\mp e'4 f'2 | % 1
  e'2 g'4 a'4 | % 2
  e'4 d'4 e'2 | % 3
  d'2 f'4 g'4 | % 4
  f'2 f'2 | % 5
  e'2 g'4 a'4 | % 6
  c''4 bes'4 g'2 | % 7
  f'1 | % 8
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
  \mark \default f'4\f e'4 f'2 | % 17
  e'2 g'4 a'4 | % 18
  a'4 g'4 a'2 | % 19
  g'2 bes'4 c''4 | % 20
  bes'4 a'4 bes'2 | % 21
  a'2 c''4 d''4 | % 22
  d'4 g'4 bes'2 | % 23
  c''1 | % 24
  \break
  \mark \default r4 c''4-. r4 c''4-. | % 25
  r4 d''4-. r4 d''4-. | % 26
  r4 c''4-. r4 c''4-. | % 27
  r4 c''4-. r4 c''4-. | % 28
  r4 d''4-.\> r4 d''4-. | % 29
  r4 d''4-. r4 d''4-. | % 30
  r4 c''4-.^\markup { \italic "rit." } r4 c''4-. | % 31
  r4 c''4-.\!\mp r4 c''4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Fl. 2" } { \clef "treble" \time 4/4 \key f \major \mark \default c''4--\mp c''2-- c''4-- | % 1
  c''4-- c''2-- c''4-- | % 2
  c''4-- c''2-- c''4-- | % 3
  d''4-- d''2-- d''4-- | % 4
  d''4-- d''2-- d''4-- | % 5
  c''4-- c''2-- c''4-- | % 6
  c''4-- c''2-- c''4-- | % 7
  c''4-- c''2-- c''4-- | % 8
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
  \mark \default c''1--\f | % 17
  c''1-- | % 18
  c''1-- | % 19
  d''1-- | % 20
  d''1-- | % 21
  f''1-- | % 22
  d''1-- | % 23
  c''1-- | % 24
  \break
  \mark \default f'2 e'2 | % 25
  f'1 | % 26
  e'2 d'2 | % 27
  e'1 | % 28
  d'4\> g'4 c''2 | % 29
  bes'4 a'4 g'2 | % 30
  c''2^\markup { \italic "rit." } g'2 | % 31
  f'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Ob. 1" } { \clef "treble" \time 4/4 \key f \major \mark \default c''4--\mp c''2-- c''4-- | % 1
  c''4-- c''2-- c''4-- | % 2
  c''4-- c''2-- c''4-- | % 3
  d''4-- d''2-- d''4-- | % 4
  d''4-- d''2-- d''4-- | % 5
  c''4-- c''2-- c''4-- | % 6
  c''4-- c''2-- c''4-- | % 7
  c''4-- c''2-- c''4-- | % 8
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
  \mark \default c'1--\f | % 17
  c'1-- | % 18
  c'1-- | % 19
  d'1-- | % 20
  d'1-- | % 21
  f'1-- | % 22
  d'1-- | % 23
  c'1-- | % 24
  \break
  \mark \default r4 a'4-. r4 a'4-. | % 25
  r4 a'4-. r4 a'4-. | % 26
  r4 a'4-. r4 a'4-. | % 27
  r4 a'4-. r4 a'4-. | % 28
  r4 f'4-.\> r4 f'4-. | % 29
  r4 g'4-. r4 g'4-. | % 30
  r4 g'4-.^\markup { \italic "rit." } r4 g'4-. | % 31
  r4 a'4-.\!\mp r4 a'4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Ob. 2" } { \clef "treble" \time 4/4 \key f \major \mark \default f'4--\mp f'2-- f'4-- | % 1
  g'4-- g'2-- g'4-- | % 2
  g'4-- g'2-- g'4-- | % 3
  f'4-- f'2-- f'4-- | % 4
  f'4-- f'2-- f'4-- | % 5
  g'4-- g'2-- g'4-- | % 6
  g'4-- g'2-- g'4-- | % 7
  a'4-- a'2-- a'4-- | % 8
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
  \mark \default f'1--\f | % 17
  g'1-- | % 18
  a'1-- | % 19
  bes'1-- | % 20
  bes'1-- | % 21
  c''1-- | % 22
  bes'1-- | % 23
  g'1-- | % 24
  \break
  \mark \default r4 c''4-. r4 c''4-. | % 25
  r4 d''4-. r4 d''4-. | % 26
  r4 c''4-. r4 c''4-. | % 27
  r4 c''4-. r4 c''4-. | % 28
  r4 d''4-.\> r4 d''4-. | % 29
  r4 d''4-. r4 d''4-. | % 30
  r4 c''4-.^\markup { \italic "rit." } r4 c''4-. | % 31
  r4 c''4-.\!\mp r4 c''4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bsn. 1" } { \clef "bass" \time 4/4 \key f \major \mark \default f4--\mp f2-- f4-- | % 1
  g4-- g2-- g4-- | % 2
  g4-- g2-- g4-- | % 3
  f4-- f2-- f4-- | % 4
  f4-- f2-- f4-- | % 5
  g4-- g2-- g4-- | % 6
  g4-- g2-- g4-- | % 7
  a4-- a2-- a4-- | % 8
  \break
  \mark \default bes4 bes4 bes2 | % 9
  g2 g4 g4 | % 10
  g4 g4 g2 | % 11
  a2 a4 a4 | % 12
  bes4\< bes4 bes2 | % 13
  g4 g4 g2 | % 14
  f4 f4 f2 | % 15
  g1\! | % 16
  \break
  \mark \default f1--\f | % 17
  g1-- | % 18
  a1-- | % 19
  bes1-- | % 20
  bes1-- | % 21
  c'1-- | % 22
  bes1-- | % 23
  g1-- | % 24
  \break
  \mark \default r4 a4-. r4 a4-. | % 25
  r4 a4-. r4 a4-. | % 26
  r4 a4-. r4 a4-. | % 27
  r4 a4-. r4 a4-. | % 28
  r4 f4-.\> r4 f4-. | % 29
  r4 g4-. r4 g4-. | % 30
  r4 g4-.^\markup { \italic "rit." } r4 g4-. | % 31
  r4 a4-.\!\mp r4 a4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bsn. 2" } { \clef "bass" \time 4/4 \key f \major \mark \default a,2--\mp a,2-- | % 1
  e,2-- g,2-- | % 2
  e,2-- g,2-- | % 3
  f,2-- a,2-- | % 4
  bes,2-- f,2-- | % 5
  e,2-- g,2-- | % 6
  e,2-- g,2-- | % 7
  f,2-- a,2-- | % 8
  \break
  \mark \default bes,4 bes,4 bes,2 | % 9
  e,2 e,4 e,4 | % 10
  e,4 e,4 e,2 | % 11
  d,2 d,4 d,4 | % 12
  bes,4\< bes,4 bes,2 | % 13
  e,4 e,4 e,2 | % 14
  f,4 f,4 f,2 | % 15
  e,1\! | % 16
  \break
  \mark \default a,4--\f a,4-- a,4-- bes,4-- | % 17
  e,4-- g,4-- g,4-- f,4-- | % 18
  f,4-- a,4-- a,4-- g,4-- | % 19
  bes,4-- d,4-- d,4-- bes,4-- | % 20
  bes,4-- d,4-- f,4-- bes,4-- | % 21
  f,4-- a,4-- a,4-- g,4-- | % 22
  g,4-- bes,4-- d,4-- a,4-- | % 23
  e,4-- g,4-- g,4-- f,4-- | % 24
  \break
  \mark \default f,4-. r4 a,4-. r4 | % 25
  d,4-. r4 a,4-. r4 | % 26
  a,4-. r4 e,4-. r4 | % 27
  a,4-. r4 e,4-. r4 | % 28
  bes,4-.\> r4 f,4-. r4 | % 29
  g,4-. r4 d,4-. r4 | % 30
  e,4-.^\markup { \italic "rit." } r4 g,4-. r4 | % 31
  f,4-.\!\mp r4 a,4-. r4 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 1" } { \clef "treble" \time 4/4 \key f \major \mark \default f'4\mp e'4 f'2 | % 1
  e'2 g'4 a'4 | % 2
  e'4 d'4 e'2 | % 3
  d'2 f'4 g'4 | % 4
  f'2 f'2 | % 5
  e'2 g'4 a'4 | % 6
  c''4 bes'4 g'2 | % 7
  f'1 | % 8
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
  \mark \default f'4\f e'4 f'2 | % 17
  e'2 g'4 a'4 | % 18
  a'4 g'4 a'2 | % 19
  g'2 bes'4 c''4 | % 20
  bes'4 a'4 bes'2 | % 21
  a'2 c''4 d''4 | % 22
  d'4 g'4 bes'2 | % 23
  c''1 | % 24
  \break
  \mark \default r4 c''4-. r4 c''4-. | % 25
  r4 d''4-. r4 d''4-. | % 26
  r4 c''4-. r4 c''4-. | % 27
  r4 c''4-. r4 c''4-. | % 28
  r4 d''4-.\> r4 d''4-. | % 29
  r4 d''4-. r4 d''4-. | % 30
  r4 c''4-.^\markup { \italic "rit." } r4 c''4-. | % 31
  r4 c''4-.\!\mp r4 c''4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 2" } { \clef "treble" \time 4/4 \key f \major \mark \default c''4--\mp c''2-- c''4-- | % 1
  c''4-- c''2-- c''4-- | % 2
  c''4-- c''2-- c''4-- | % 3
  d''4-- d''2-- d''4-- | % 4
  d''4-- d''2-- d''4-- | % 5
  c''4-- c''2-- c''4-- | % 6
  c''4-- c''2-- c''4-- | % 7
  c''4-- c''2-- c''4-- | % 8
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
  \mark \default c''1--\f | % 17
  c''1-- | % 18
  c''1-- | % 19
  d''1-- | % 20
  d''1-- | % 21
  f''1-- | % 22
  d''1-- | % 23
  c''1-- | % 24
  \break
  \mark \default r4 a'4-. r4 a'4-. | % 25
  r4 a'4-. r4 a'4-. | % 26
  r4 a'4-. r4 a'4-. | % 27
  r4 a'4-. r4 a'4-. | % 28
  r4 f'4-.\> r4 f'4-. | % 29
  r4 g'4-. r4 g'4-. | % 30
  r4 g'4-.^\markup { \italic "rit." } r4 g'4-. | % 31
  r4 a'4-.\!\mp r4 a'4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 3" } { \clef "treble" \time 4/4 \key f \major \mark \default f4--\mp f2-- f4-- | % 1
  g4-- g2-- g4-- | % 2
  g4-- g2-- g4-- | % 3
  f4-- f2-- f4-- | % 4
  f4-- f2-- f4-- | % 5
  g4-- g2-- g4-- | % 6
  g4-- g2-- g4-- | % 7
  a4-- a2-- a4-- | % 8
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
  \mark \default f1--\f | % 17
  g1-- | % 18
  a1-- | % 19
  bes1-- | % 20
  bes1-- | % 21
  c'1-- | % 22
  bes1-- | % 23
  g1-- | % 24
  \break
  \mark \default f2 e2 | % 25
  f1 | % 26
  e2 d2 | % 27
  e1 | % 28
  d4\> g4 c'2 | % 29
  bes4 a4 g2 | % 30
  c'2^\markup { \italic "rit." } g2 | % 31
  f1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "B. Cl." } { \clef "bass" \time 4/4 \key f \major \mark \default f4--\mp f2-- f4-- | % 1
  g4-- g2-- g4-- | % 2
  g4-- g2-- g4-- | % 3
  f4-- f2-- f4-- | % 4
  f4-- f2-- f4-- | % 5
  g4-- g2-- g4-- | % 6
  g4-- g2-- g4-- | % 7
  a4-- a2-- a4-- | % 8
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
  \mark \default f,1--\f | % 17
  g,1-- | % 18
  a,1-- | % 19
  bes,1-- | % 20
  bes,1-- | % 21
  c1-- | % 22
  bes,1-- | % 23
  g,1-- | % 24
  \break
  \mark \default r4 a4-. r4 a4-. | % 25
  r4 a4-. r4 a4-. | % 26
  r4 a4-. r4 a4-. | % 27
  r4 a4-. r4 a4-. | % 28
  r4 f4-.\> r4 f4-. | % 29
  r4 g4-. r4 g4-. | % 30
  r4 g4-.^\markup { \italic "rit." } r4 g4-. | % 31
  r4 a4-.\!\mp r4 a4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "A. Sx. 1" } { \clef "treble" \time 4/4 \key f \major \mark \default c'4--\mp c'2-- c'4-- | % 1
  c'4-- c'2-- c'4-- | % 2
  c'4-- c'2-- c'4-- | % 3
  d'4-- d'2-- d'4-- | % 4
  d'4-- d'2-- d'4-- | % 5
  c'4-- c'2-- c'4-- | % 6
  c'4-- c'2-- c'4-- | % 7
  c'4-- c'2-- c'4-- | % 8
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
  \mark \default a'2--\f a'2-- | % 17
  g'1-- | % 18
  f'2-- f'4 f'4 | % 19
  bes'4 bes'4 g'2-- | % 20
  f'1-- | % 21
  f'2-- a'4 a'4 | % 22
  bes'4 bes'4 g'2-- | % 23
  e'2-- e'4 e'4 | % 24
  \break
  \mark \default r4 a'4-. r4 a'4-. | % 25
  r4 a'4-. r4 a'4-. | % 26
  r4 a'4-. r4 a'4-. | % 27
  r4 a'4-. r4 a'4-. | % 28
  r4 f'4-.\> r4 f'4-. | % 29
  r4 g'4-. r4 g'4-. | % 30
  r4 g'4-.^\markup { \italic "rit." } r4 g'4-. | % 31
  r4 a'4-.\!\mp r4 a'4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "A. Sx. 2" } { \clef "treble" \time 4/4 \key f \major \mark \default f'4--\mp f'2-- f'4-- | % 1
  g'4-- g'2-- g'4-- | % 2
  g'4-- g'2-- g'4-- | % 3
  f'4-- f'2-- f'4-- | % 4
  f'4-- f'2-- f'4-- | % 5
  g'4-- g'2-- g'4-- | % 6
  g'4-- g'2-- g'4-- | % 7
  a'4-- a'2-- a'4-- | % 8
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
  \mark \default f1--\f | % 17
  g1-- | % 18
  a1-- | % 19
  bes1-- | % 20
  bes1-- | % 21
  c'1-- | % 22
  bes1-- | % 23
  g1-- | % 24
  \break
  \mark \default a4 a4 f4 f4 | % 25
  a4 a4 a2-- | % 26
  a2-- a4 a4 | % 27
  a4 a4 a4 a4 | % 28
  bes1--\> | % 29
  g2-- bes4 bes4 | % 30
  e4^\markup { \italic "rit." } e4 e2-- | % 31
  a2--\!\mp a4 a4 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "T. Sx." } { \clef "treble_8" \time 4/4 \key f \major \mark \default f4--\mp f2-- f4-- | % 1
  g4-- g2-- g4-- | % 2
  g4-- g2-- g4-- | % 3
  f4-- f2-- f4-- | % 4
  f4-- f2-- f4-- | % 5
  g4-- g2-- g4-- | % 6
  g4-- g2-- g4-- | % 7
  a4-- a2-- a4-- | % 8
  \break
  \mark \default bes4 bes4 bes2 | % 9
  g2 g4 g4 | % 10
  g4 g4 g2 | % 11
  a2 a4 a4 | % 12
  bes4\< bes4 bes2 | % 13
  g4 g4 g2 | % 14
  f4 f4 f2 | % 15
  g1\! | % 16
  \break
  \mark \default f1--\f | % 17
  g1-- | % 18
  a1-- | % 19
  bes1-- | % 20
  bes1-- | % 21
  c'1-- | % 22
  bes1-- | % 23
  g1-- | % 24
  \break
  \mark \default r4 a4-. r4 a4-. | % 25
  r4 a4-. r4 a4-. | % 26
  r4 a4-. r4 a4-. | % 27
  r4 a4-. r4 a4-. | % 28
  r4 f4-.\> r4 f4-. | % 29
  r4 g4-. r4 g4-. | % 30
  r4 g4-.^\markup { \italic "rit." } r4 g4-. | % 31
  r4 a4-.\!\mp r4 a4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "B. Sx." } { \clef "bass" \time 4/4 \key f \major \mark \default a,2--\mp a,2-- | % 1
  e,2-- g,2-- | % 2
  e,2-- g,2-- | % 3
  f,2-- a,2-- | % 4
  bes,2-- f,2-- | % 5
  e,2-- g,2-- | % 6
  e,2-- g,2-- | % 7
  f,2-- a,2-- | % 8
  \break
  \mark \default bes,4 bes,4 bes,2 | % 9
  e,2 e,4 e,4 | % 10
  e,4 e,4 e,2 | % 11
  d,2 d,4 d,4 | % 12
  bes,4\< bes,4 bes,2 | % 13
  e,4 e,4 e,2 | % 14
  f,4 f,4 f,2 | % 15
  e,1\! | % 16
  \break
  \mark \default a,4--\f a,4-- a,4-- bes,4-- | % 17
  e,4-- g,4-- g,4-- f,4-- | % 18
  f,4-- a,4-- a,4-- g,4-- | % 19
  bes,4-- d,4-- d,4-- bes,4-- | % 20
  bes,4-- d,4-- f,4-- bes,4-- | % 21
  f,4-- a,4-- a,4-- g,4-- | % 22
  g,4-- bes,4-- d,4-- a,4-- | % 23
  e,4-- g,4-- g,4-- f,4-- | % 24
  \break
  \mark \default f,4-. r4 a,4-. r4 | % 25
  d,4-. r4 a,4-. r4 | % 26
  a,4-. r4 e,4-. r4 | % 27
  a,4-. r4 e,4-. r4 | % 28
  bes,4-.\> r4 f,4-. r4 | % 29
  g,4-. r4 d,4-. r4 | % 30
  e,4-.^\markup { \italic "rit." } r4 g,4-. r4 | % 31
  f,4-.\!\mp r4 a,4-. r4 | % 32
 \bar "|." } >>
\new StaffGroup << \new Staff \with { instrumentName = "Tpt. 1" } { \clef "treble" \time 4/4 \key f \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default d''4\mp d''4 d''2 | % 9
  c''2 c''4 c''4 | % 10
  c''4 c''4 c''2 | % 11
  d''2 d''4 d''4 | % 12
  d''4\< d''4 d''2 | % 13
  c''4 c''4 c''2 | % 14
  c''4 c''4 c''2 | % 15
  c''1\! | % 16
  \break
  \mark \default f'4\f e'4 f'2 | % 17
  e'2 g'4 a'4 | % 18
  a'4 g'4 a'2 | % 19
  g'2 bes'4 c''4 | % 20
  bes'4 a'4 bes'2 | % 21
  a'2 c''4 d''4 | % 22
  d'4 g'4 bes'2 | % 23
  c''1 | % 24
  \break
  \mark \default r4 c''4-. r4 c''4-. | % 25
  r4 d''4-. r4 d''4-. | % 26
  r4 c''4-. r4 c''4-. | % 27
  r4 c''4-. r4 c''4-. | % 28
  r4 d''4-.\> r4 d''4-. | % 29
  r4 d''4-. r4 d''4-. | % 30
  r4 c''4-.^\markup { \italic "rit." } r4 c''4-. | % 31
  r4 c''4-.\!\mp r4 c''4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tpt. 2" } { \clef "treble" \time 4/4 \key f \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default bes'4\mp bes'4 bes'2 | % 9
  g'2 g'4 g'4 | % 10
  g'4 g'4 g'2 | % 11
  a'2 a'4 a'4 | % 12
  bes'4\< bes'4 bes'2 | % 13
  g'4 g'4 g'2 | % 14
  f'4 f'4 f'2 | % 15
  g'1\! | % 16
  \break
  \mark \default c'1--\f | % 17
  c'1-- | % 18
  c'1-- | % 19
  d'1-- | % 20
  d'1-- | % 21
  f'1-- | % 22
  d'1-- | % 23
  c'1-- | % 24
  \break
  \mark \default r4 a'4-. r4 a'4-. | % 25
  r4 a'4-. r4 a'4-. | % 26
  r4 a'4-. r4 a'4-. | % 27
  r4 a'4-. r4 a'4-. | % 28
  r4 f'4-.\> r4 f'4-. | % 29
  r4 g'4-. r4 g'4-. | % 30
  r4 g'4-.^\markup { \italic "rit." } r4 g'4-. | % 31
  r4 a'4-.\!\mp r4 a'4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tpt. 3" } { \clef "treble" \time 4/4 \key f \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default f'4\mp g'4 f'2 | % 9
  g'2 e'4 d'4 | % 10
  e'4 f'4 e'2 | % 11
  f'2 d'4 c'4 | % 12
  f'4\< e'4 f'2 | % 13
  g'4 f'4 g'2 | % 14
  a'4 bes'4 bes'2 | % 15
  g'1\! | % 16
  \break
  \mark \default f'1--\f | % 17
  g'1-- | % 18
  a'1-- | % 19
  bes'1-- | % 20
  bes'1-- | % 21
  c''1-- | % 22
  bes'1-- | % 23
  g'1-- | % 24
  \break
  \mark \default f'2 e'2 | % 25
  f'1 | % 26
  e'2 d'2 | % 27
  e'1 | % 28
  d'4\> g'4 c''2 | % 29
  bes'4 a'4 g'2 | % 30
  c''2^\markup { \italic "rit." } g'2 | % 31
  f'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Hn. 1" } { \clef "treble" \time 4/4 \key f \major \mark \default c'4--\mp c'2-- c'4-- | % 1
  c'4-- c'2-- c'4-- | % 2
  c'4-- c'2-- c'4-- | % 3
  d'4-- d'2-- d'4-- | % 4
  d'4-- d'2-- d'4-- | % 5
  c'4-- c'2-- c'4-- | % 6
  c'4-- c'2-- c'4-- | % 7
  c'4-- c'2-- c'4-- | % 8
  \break
  \mark \default bes4 bes4 bes2 | % 9
  g2 g4 g4 | % 10
  g4 g4 g2 | % 11
  a2 a4 a4 | % 12
  bes4\< bes4 bes2 | % 13
  g4 g4 g2 | % 14
  f4 f4 f2 | % 15
  g1\! | % 16
  \break
  \mark \default c'1--\f | % 17
  c'1-- | % 18
  c'1-- | % 19
  d'1-- | % 20
  d'1-- | % 21
  f'1-- | % 22
  d'1-- | % 23
  c'1-- | % 24
  \break
  \mark \default r4 a4-. r4 a4-. | % 25
  r4 a4-. r4 a4-. | % 26
  r4 a4-. r4 a4-. | % 27
  r4 a4-. r4 a4-. | % 28
  r4 f4-.\> r4 f4-. | % 29
  r4 g4-. r4 g4-. | % 30
  r4 g4-.^\markup { \italic "rit." } r4 g4-. | % 31
  r4 a4-.\!\mp r4 a4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Hn. 2" } { \clef "treble" \time 4/4 \key f \major \mark \default f4--\mp f2-- f4-- | % 1
  g4-- g2-- g4-- | % 2
  g4-- g2-- g4-- | % 3
  f4-- f2-- f4-- | % 4
  f4-- f2-- f4-- | % 5
  g4-- g2-- g4-- | % 6
  g4-- g2-- g4-- | % 7
  a4-- a2-- a4-- | % 8
  \break
  \mark \default d'4 d'4 d'2 | % 9
  c'2 c'4 c'4 | % 10
  c'4 c'4 c'2 | % 11
  d'2 d'4 d'4 | % 12
  d'4\< d'4 d'2 | % 13
  c'4 c'4 c'2 | % 14
  c'4 c'4 c'2 | % 15
  c'1\! | % 16
  \break
  \mark \default f1--\f | % 17
  g1-- | % 18
  a1-- | % 19
  bes1-- | % 20
  bes1-- | % 21
  c'1-- | % 22
  bes1-- | % 23
  g1-- | % 24
  \break
  \mark \default r4 c'4-. r4 c'4-. | % 25
  r4 d'4-. r4 d'4-. | % 26
  r4 c'4-. r4 c'4-. | % 27
  r4 c'4-. r4 c'4-. | % 28
  r4 d'4-.\> r4 d'4-. | % 29
  r4 d'4-. r4 d'4-. | % 30
  r4 c'4-.^\markup { \italic "rit." } r4 c'4-. | % 31
  r4 c'4-.\!\mp r4 c'4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 1" } { \clef "bass" \time 4/4 \key f \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default d4\mp d4 d2 | % 9
  c2 c4 c4 | % 10
  c4 c4 c2 | % 11
  d2 d4 d4 | % 12
  d4\< d4 d2 | % 13
  c4 c4 c2 | % 14
  c4 c4 c2 | % 15
  c1\! | % 16
  \break
  \mark \default a2--\f a2-- | % 17
  g1-- | % 18
  f2-- f4 f4 | % 19
  bes4 bes4 g2-- | % 20
  f1-- | % 21
  f2-- a4 a4 | % 22
  bes4 bes4 g2-- | % 23
  e2-- e4 e4 | % 24
  \break
  \mark \default a4 a4 f4 f4 | % 25
  a4 a4 a2-- | % 26
  a2-- a4 a4 | % 27
  a4 a4 a4 a4 | % 28
  bes1--\> | % 29
  g2-- bes4 bes4 | % 30
  e4^\markup { \italic "rit." } e4 e2-- | % 31
  a2--\!\mp a4 a4 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 2" } { \clef "bass" \time 4/4 \key f \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default bes4\mp bes4 bes2 | % 9
  g2 g4 g4 | % 10
  g4 g4 g2 | % 11
  a2 a4 a4 | % 12
  bes4\< bes4 bes2 | % 13
  g4 g4 g2 | % 14
  f4 f4 f2 | % 15
  g1\! | % 16
  \break
  \mark \default f,1--\f | % 17
  g,1-- | % 18
  a,1-- | % 19
  bes,1-- | % 20
  bes,1-- | % 21
  c1-- | % 22
  bes,1-- | % 23
  g,1-- | % 24
  \break
  \mark \default r4 a4-. r4 a4-. | % 25
  r4 a4-. r4 a4-. | % 26
  r4 a4-. r4 a4-. | % 27
  r4 a4-. r4 a4-. | % 28
  r4 f4-.\> r4 f4-. | % 29
  r4 g4-. r4 g4-. | % 30
  r4 g4-.^\markup { \italic "rit." } r4 g4-. | % 31
  r4 a4-.\!\mp r4 a4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 3" } { \clef "bass" \time 4/4 \key f \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default bes4\mp bes4 bes2 | % 9
  e2 e4 e4 | % 10
  e4 e4 e2 | % 11
  d2 d4 d4 | % 12
  bes4\< bes4 bes2 | % 13
  e4 e4 e2 | % 14
  f4 f4 f2 | % 15
  e1\! | % 16
  \break
  \mark \default a4--\f a4-- a4-- bes4-- | % 17
  e4-- g4-- g4-- f4-- | % 18
  f4-- a4-- a4-- g4-- | % 19
  bes4-- d4-- d4-- bes4-- | % 20
  bes4-- d4-- f4-- bes4-- | % 21
  f4-- a4-- a4-- g4-- | % 22
  g4-- bes4-- d4-- a4-- | % 23
  e4-- g4-- g4-- f4-- | % 24
  \break
  \mark \default f4-. r4 a4-. r4 | % 25
  d4-. r4 a4-. r4 | % 26
  a4-. r4 e4-. r4 | % 27
  a4-. r4 e4-. r4 | % 28
  bes4-.\> r4 f4-. r4 | % 29
  g4-. r4 d4-. r4 | % 30
  e4-.^\markup { \italic "rit." } r4 g4-. r4 | % 31
  f4-.\!\mp r4 a4-. r4 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Euph." } { \clef "bass" \time 4/4 \key f \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default bes4\mp bes4 bes2 | % 9
  g2 g4 g4 | % 10
  g4 g4 g2 | % 11
  a2 a4 a4 | % 12
  bes4\< bes4 bes2 | % 13
  g4 g4 g2 | % 14
  f4 f4 f2 | % 15
  g1\! | % 16
  \break
  \mark \default a2--\f a2-- | % 17
  g1-- | % 18
  f2-- f4 f4 | % 19
  bes4 bes4 g2-- | % 20
  f1-- | % 21
  f2-- a4 a4 | % 22
  bes4 bes4 g2-- | % 23
  e2-- e4 e4 | % 24
  \break
  \mark \default a4 a4 f4 f4 | % 25
  a4 a4 a2-- | % 26
  a2-- a4 a4 | % 27
  a4 a4 a4 a4 | % 28
  bes1--\> | % 29
  g2-- bes4 bes4 | % 30
  e4^\markup { \italic "rit." } e4 e2-- | % 31
  a2--\!\mp a4 a4 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Euph. TC" } { \clef "bass" \time 4/4 \key f \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default bes4\mp bes4 bes2 | % 9
  g2 g4 g4 | % 10
  g4 g4 g2 | % 11
  a2 a4 a4 | % 12
  bes4\< bes4 bes2 | % 13
  g4 g4 g2 | % 14
  f4 f4 f2 | % 15
  g1\! | % 16
  \break
  \mark \default a2--\f a2-- | % 17
  g1-- | % 18
  f2-- f4 f4 | % 19
  bes4 bes4 g2-- | % 20
  f1-- | % 21
  f2-- a4 a4 | % 22
  bes4 bes4 g2-- | % 23
  e2-- e4 e4 | % 24
  \break
  \mark \default a4 a4 f4 f4 | % 25
  a4 a4 a2-- | % 26
  a2-- a4 a4 | % 27
  a4 a4 a4 a4 | % 28
  bes1--\> | % 29
  g2-- bes4 bes4 | % 30
  e4^\markup { \italic "rit." } e4 e2-- | % 31
  a2--\!\mp a4 a4 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tuba" } { \clef "bass" \time 4/4 \key f \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default bes,4\mp bes,4 bes,2 | % 9
  e,2 e,4 e,4 | % 10
  e,4 e,4 e,2 | % 11
  d,2 d,4 d,4 | % 12
  bes,4\< bes,4 bes,2 | % 13
  e,4 e,4 e,2 | % 14
  f,4 f,4 f,2 | % 15
  e,1\! | % 16
  \break
  \mark \default a,4--\f a,4-- a,4-- bes,4-- | % 17
  e,4-- g,4-- g,4-- f,4-- | % 18
  f,4-- a,4-- a,4-- g,4-- | % 19
  bes,4-- d,4-- d,4-- bes,4-- | % 20
  bes,4-- d,4-- f,4-- bes,4-- | % 21
  f,4-- a,4-- a,4-- g,4-- | % 22
  g,4-- bes,4-- d,4-- a,4-- | % 23
  e,4-- g,4-- g,4-- f,4-- | % 24
  \break
  \mark \default f,4-. r4 a,4-. r4 | % 25
  d,4-. r4 a,4-. r4 | % 26
  a,4-. r4 e,4-. r4 | % 27
  a,4-. r4 e,4-. r4 | % 28
  bes,4-.\> r4 f,4-. r4 | % 29
  g,4-. r4 d,4-. r4 | % 30
  e,4-.^\markup { \italic "rit." } r4 g,4-. r4 | % 31
  f,4-.\!\mp r4 a,4-. r4 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bass" } { \clef "bass" \time 4/4 \key f \major \mark \default a,2--\mp a,2-- | % 1
  e,2-- g,2-- | % 2
  e,2-- g,2-- | % 3
  f,2-- a,2-- | % 4
  bes,2-- f,2-- | % 5
  e,2-- g,2-- | % 6
  e,2-- g,2-- | % 7
  f,2-- a,2-- | % 8
  \break
  \mark \default bes,4 bes,4 bes,2 | % 9
  e,2 e,4 e,4 | % 10
  e,4 e,4 e,2 | % 11
  d,2 d,4 d,4 | % 12
  bes,4\< bes,4 bes,2 | % 13
  e,4 e,4 e,2 | % 14
  f,4 f,4 f,2 | % 15
  e,1\! | % 16
  \break
  \mark \default a,4--\f a,4-- a,4-- bes,4-- | % 17
  e,4-- g,4-- g,4-- f,4-- | % 18
  f,4-- a,4-- a,4-- g,4-- | % 19
  bes,4-- d,4-- d,4-- bes,4-- | % 20
  bes,4-- d,4-- f,4-- bes,4-- | % 21
  f,4-- a,4-- a,4-- g,4-- | % 22
  g,4-- bes,4-- d,4-- a,4-- | % 23
  e,4-- g,4-- g,4-- f,4-- | % 24
  \break
  \mark \default f,4-. r4 a,4-. r4 | % 25
  d,4-. r4 a,4-. r4 | % 26
  a,4-. r4 e,4-. r4 | % 27
  a,4-. r4 e,4-. r4 | % 28
  bes,4-.\> r4 f,4-. r4 | % 29
  g,4-. r4 d,4-. r4 | % 30
  e,4-.^\markup { \italic "rit." } r4 g,4-. r4 | % 31
  f,4-.\!\mp r4 a,4-. r4 | % 32
 \bar "|." } >>
\new StaffGroup << \new Staff \with { instrumentName = "Timp." } { \clef "bass" \time 4/4 \mark \default f,1--\mp | % 1
  R1*4/4 | % 2
  c1-- | % 3
  R1*4/4 | % 4
  f,1-- | % 5
  R1*4/4 | % 6
  c1-- | % 7
  f,1-- | % 8
  \break
  \mark \default f,1-- | % 9
  R1*4/4 | % 10
  c1-- | % 11
  R1*4/4 | % 12
  f,1--\< | % 13
  R1*4/4 | % 14
  f,1-- | % 15
  c1--\! | % 16
  \break
  \mark \default f,1--\f | % 17
  R1*4/4 | % 18
  f,1-- | % 19
  R1*4/4 | % 20
  f,1-- | % 21
  R1*4/4 | % 22
  f,1-- | % 23
  c1-- | % 24
  \break
  \mark \default f,1-- | % 25
  R1*4/4 | % 26
  c1-- | % 27
  R1*4/4 | % 28
  f,1--\> | % 29
  R1*4/4 | % 30
  c1--^\markup { \italic "rit." } | % 31
  f,1--\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Mal." } { \clef "treble" \time 4/4 \key f \major \mark \default a''4-.\mp f''2-- a'4-. | % 1
  g''4-. e''2-- g'4-. | % 2
  g''4-. e''2-- g'4-. | % 3
  a''4-. f''2-- a'4-. | % 4
  bes'4-. f''2-- d''4-. | % 5
  g''4-. e''2-- g'4-. | % 6
  g''4-. e''2-- g'4-. | % 7
  a''4-. f''2-- a'4-. | % 8
  \break
  \mark \default bes'4-- r4 f''4-- r4 | % 9
  g'4-- r4 g''4-- r4 | % 10
  g''4-- r4 e''4-- r4 | % 11
  a'4-- r4 a''4-- r4 | % 12
  bes'4--\< r4 f''4-- r4 | % 13
  g'4-- r4 g''4-- r4 | % 14
  a''4-- r4 f''4-- r4 | % 15
  g'4--\! r4 g''4-- r4 | % 16
  \break
  \mark \default a'4--\f c''4-- f''4-- a''4-- | % 17
  g''4-- e''4-- c''4-- g'4-- | % 18
  a'4-- c''4-- f''4-- a''4-- | % 19
  g''4-- d''4-- bes'4-- g'4-- | % 20
  bes'4-- d''4-- f''4-- bes'4-- | % 21
  a''4-- f''4-- c''4-- a'4-- | % 22
  g'4-- bes'4-- d''4-- g''4-- | % 23
  g''4-- e''4-- c''4-- g'4-- | % 24
  \break
  \mark \default r4 f''4-. r4 a''4-. | % 25
  r4 a''4-. r4 f''4-. | % 26
  r4 e''4-. r4 a''4-. | % 27
  r4 a''4-. r4 e''4-. | % 28
  r4 f''4-.\> r4 bes'4-. | % 29
  r4 g''4-. r4 d''4-. | % 30
  r4 e''4-.^\markup { \italic "rit." } r4 g''4-. | % 31
  r4 a''4-.\!\mp r4 f''4-. | % 32
 \bar "|." }
\new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = "S.D./B.D./Aux" } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\f sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4 r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8 sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4 r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >> >> >> } }

\bookpart { \header { title = "No. 4"  footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \header { piece = "No. 4" opus = "Play the long notes full and connected and keep the half-note pulse steady. The opening idea comes back in every phrase, so listen for it in the other parts and match its shape." } << \new StaffGroup << \new Staff \with { instrumentName = "Fl. 1" } { \clef "treble" \time 4/4 \key bes \major \tempo "Andante" 4 = 80 \mark \default d'2\mp f'2 | % 1
  ees'4 c'4 d'2 | % 2
  ees'2 g'2 | % 3
  f'4 d'4 ees'2 | % 4
  d'4 d'4 f'2 | % 5
  ees'4 c'4 d'2 | % 6
  f'2 c''2 | % 7
  bes'1 | % 8
  \break
  \mark \default d''2 bes'2 | % 9
  c''4 ees''4 d''2 | % 10
  c''2 a'2 | % 11
  bes'4 d''4 c''2 | % 12
  d'2\< f'2 | % 13
  ees'2 g'2 | % 14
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
  d''1 | % 26
  ees''1 | % 27
  ees''1 | % 28
  ees''2\> ees''2 | % 29
  c''2 c''2 | % 30
  c''2^\markup { \italic "rit." } c''2 | % 31
  d''1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Fl. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default f''1--\mp | % 1
  ees''1-- | % 2
  c''1-- | % 3
  c''1-- | % 4
  d''1-- | % 5
  c''1-- | % 6
  c''1-- | % 7
  d''1-- | % 8
  \break
  \mark \default g''2-- g''2-- | % 9
  g''2-- g''2-- | % 10
  f''2-- f''2-- | % 11
  d''2-- d''2-- | % 12
  f''2--\< f''2-- | % 13
  ees''2-- ees''2-- | % 14
  c''2-- c''2-- | % 15
  c''2--\! c''2-- | % 16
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
  \mark \default d'1\f | % 25
  f'1 | % 26
  c'1 | % 27
  ees'1 | % 28
  g'2\> f'2 | % 29
  ees'2 c''2 | % 30
  f'2^\markup { \italic "rit." } c''2 | % 31
  bes'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Ob. 1" } { \clef "treble" \time 4/4 \key bes \major \mark \default f'1--\mp | % 1
  ees'1-- | % 2
  c'1-- | % 3
  c'1-- | % 4
  d'1-- | % 5
  c'1-- | % 6
  c'1-- | % 7
  d'1-- | % 8
  \break
  \mark \default g'2-- g'2-- | % 9
  g'2-- g'2-- | % 10
  f'2-- f'2-- | % 11
  d'2-- d'2-- | % 12
  f'2--\< f'2-- | % 13
  ees'2-- ees'2-- | % 14
  c'2-- c'2-- | % 15
  c'2--\! c'2-- | % 16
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
  \mark \default f'1\f | % 25
  f'1 | % 26
  g'1 | % 27
  g'1 | % 28
  g'2\> g'2 | % 29
  g'2 g'2 | % 30
  f'2^\markup { \italic "rit." } f'2 | % 31
  f'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Ob. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default f'1--\mp | % 1
  g'1-- | % 2
  g'1-- | % 3
  f'1-- | % 4
  f'1-- | % 5
  g'1-- | % 6
  f'1-- | % 7
  f'1-- | % 8
  \break
  \mark \default r4 bes'2-- bes'4-- | % 9
  r4 c''2-- c''4-- | % 10
  r4 a'2-- a'4-- | % 11
  r4 bes'2-- bes'4-- | % 12
  r4 bes'2--\< bes'4-- | % 13
  r4 g'2-- g'4-- | % 14
  r4 g'2-- g'4-- | % 15
  r4 a'2--\! a'4-- | % 16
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
  \mark \default d'1\f | % 25
  d'1 | % 26
  ees'1 | % 27
  ees'1 | % 28
  ees'2\> ees'2 | % 29
  c'2 c'2 | % 30
  c'2^\markup { \italic "rit." } c'2 | % 31
  d'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bsn. 1" } { \clef "bass" \time 4/4 \key bes \major \mark \default f1--\mp | % 1
  g1-- | % 2
  g1-- | % 3
  f1-- | % 4
  f1-- | % 5
  g1-- | % 6
  f1-- | % 7
  f1-- | % 8
  \break
  \mark \default r4 bes2-- bes4-- | % 9
  r4 c'2-- c'4-- | % 10
  r4 a2-- a4-- | % 11
  r4 bes2-- bes4-- | % 12
  r4 bes2--\< bes4-- | % 13
  r4 g2-- g4-- | % 14
  r4 g2-- g4-- | % 15
  r4 a2--\! a4-- | % 16
  \break
  \mark \default r4 f4-.\f r4 f4-. | % 17
  r4 g4-. r4 g4-. | % 18
  r4 f4-. r4 f4-. | % 19
  r4 bes4-. r4 bes4-. | % 20
  r4 g4-. r4 g4-. | % 21
  r4 f4-. r4 f4-. | % 22
  r4 g4-. r4 g4-. | % 23
  r4 a4-. r4 a4-. | % 24
  \break
  \mark \default f1 | % 25
  f1 | % 26
  g1 | % 27
  g1 | % 28
  g2\> g2 | % 29
  g2 g2 | % 30
  f2^\markup { \italic "rit." } f2 | % 31
  f1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bsn. 2" } { \clef "bass" \time 4/4 \key bes \major \mark \default bes,4--\mp d,4-- f,4-- bes,4-- | % 1
  ees,4-- bes,4-- bes,4-- f,4-- | % 2
  ees,4-- ees,4-- g,4-- f,4-- | % 3
  a,4-- a,4-- a,4-- bes,4-- | % 4
  bes,4-- d,4-- f,4-- bes,4-- | % 5
  ees,4-- g,4-- g,4-- f,4-- | % 6
  a,4-- a,4-- a,4-- bes,4-- | % 7
  bes,4-- f,4-- f,4-- bes,4-- | % 8
  \break
  \mark \default g,1-- | % 9
  ees,1-- | % 10
  f,1-- | % 11
  bes,1-- | % 12
  bes,1--\< | % 13
  ees,1-- | % 14
  ees,1-- | % 15
  f,1--\! | % 16
  \break
  \mark \default bes,4-.\f r4 f,4-. r4 | % 17
  ees,4-. r4 g,4-. r4 | % 18
  a,4-. r4 a,4-. r4 | % 19
  g,4-. r4 d,4-. r4 | % 20
  ees,4-. r4 bes,4-. r4 | % 21
  d,4-. r4 a,4-. r4 | % 22
  ees,4-. r4 g,4-. r4 | % 23
  f,4-. r4 a,4-. r4 | % 24
  \break
  \mark \default bes,1 | % 25
  bes,1 | % 26
  ees,1 | % 27
  ees,1 | % 28
  ees,2\> ees,2 | % 29
  ees,2 ees,2 | % 30
  a,2^\markup { \italic "rit." } a,2 | % 31
  bes,1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 1" } { \clef "treble" \time 4/4 \key bes \major \mark \default d'2\mp f'2 | % 1
  ees'4 c'4 d'2 | % 2
  ees'2 g'2 | % 3
  f'4 d'4 ees'2 | % 4
  d'4 d'4 f'2 | % 5
  ees'4 c'4 d'2 | % 6
  f'2 c''2 | % 7
  bes'1 | % 8
  \break
  \mark \default d''2 bes'2 | % 9
  c''4 ees''4 d''2 | % 10
  c''2 a'2 | % 11
  bes'4 d''4 c''2 | % 12
  d'2\< f'2 | % 13
  ees'2 g'2 | % 14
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
  d''1 | % 26
  ees''1 | % 27
  ees''1 | % 28
  ees''2\> ees''2 | % 29
  c''2 c''2 | % 30
  c''2^\markup { \italic "rit." } c''2 | % 31
  d''1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default f''1--\mp | % 1
  ees''1-- | % 2
  c''1-- | % 3
  c''1-- | % 4
  d''1-- | % 5
  c''1-- | % 6
  c''1-- | % 7
  d''1-- | % 8
  \break
  \mark \default g'2-- g'2-- | % 9
  g'2-- g'2-- | % 10
  f'2-- f'2-- | % 11
  d'2-- d'2-- | % 12
  f'2--\< f'2-- | % 13
  ees'2-- ees'2-- | % 14
  c'2-- c'2-- | % 15
  c'2--\! c'2-- | % 16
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
  \mark \default f'1\f | % 25
  f'1 | % 26
  g'1 | % 27
  g'1 | % 28
  g'2\> g'2 | % 29
  g'2 g'2 | % 30
  f'2^\markup { \italic "rit." } f'2 | % 31
  f'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 3" } { \clef "treble" \time 4/4 \key bes \major \mark \default f'1--\mp | % 1
  g'1-- | % 2
  g'1-- | % 3
  f'1-- | % 4
  f'1-- | % 5
  g'1-- | % 6
  f'1-- | % 7
  f'1-- | % 8
  \break
  \mark \default r4 bes2-- bes4-- | % 9
  r4 c'2-- c'4-- | % 10
  r4 a2-- a4-- | % 11
  r4 bes2-- bes4-- | % 12
  r4 bes2--\< bes4-- | % 13
  r4 g2-- g4-- | % 14
  r4 g2-- g4-- | % 15
  r4 a2--\! a4-- | % 16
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
  \mark \default d'1\f | % 25
  f'1 | % 26
  c'1 | % 27
  ees'1 | % 28
  g'2\> f'2 | % 29
  ees'2 c''2 | % 30
  f'2^\markup { \italic "rit." } c''2 | % 31
  bes'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "B. Cl." } { \clef "bass" \time 4/4 \key bes \major \mark \default f1--\mp | % 1
  g1-- | % 2
  g1-- | % 3
  f1-- | % 4
  f1-- | % 5
  g1-- | % 6
  f1-- | % 7
  f1-- | % 8
  \break
  \mark \default r4 bes,2-- bes,4-- | % 9
  r4 c2-- c4-- | % 10
  r4 a,2-- a,4-- | % 11
  r4 bes,2-- bes,4-- | % 12
  r4 bes,2--\< bes,4-- | % 13
  r4 g,2-- g,4-- | % 14
  r4 g,2-- g,4-- | % 15
  r4 a,2--\! a,4-- | % 16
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
  \mark \default f1\f | % 25
  f1 | % 26
  g1 | % 27
  g1 | % 28
  g2\> g2 | % 29
  g2 g2 | % 30
  f2^\markup { \italic "rit." } f2 | % 31
  f1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "A. Sx. 1" } { \clef "treble" \time 4/4 \key bes \major \mark \default f'1--\mp | % 1
  ees'1-- | % 2
  c'1-- | % 3
  c'1-- | % 4
  d'1-- | % 5
  c'1-- | % 6
  c'1-- | % 7
  d'1-- | % 8
  \break
  \mark \default bes'4 bes'4 g'4 g'4 | % 9
  g'1-- | % 10
  a'2-- f'4 f'4 | % 11
  f'4 f'4 bes'2-- | % 12
  bes'2--\< bes'4 bes'4 | % 13
  g'4 g'4 bes'4 bes'4 | % 14
  ees'4 ees'4 g'2-- | % 15
  a'2--\! a'4 a'4 | % 16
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
  \mark \default f'1\f | % 25
  f'1 | % 26
  g'1 | % 27
  g'1 | % 28
  g'2\> g'2 | % 29
  g'2 g'2 | % 30
  f'2^\markup { \italic "rit." } f'2 | % 31
  f'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "A. Sx. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default f'1--\mp | % 1
  g'1-- | % 2
  g'1-- | % 3
  f'1-- | % 4
  f'1-- | % 5
  g'1-- | % 6
  f'1-- | % 7
  f'1-- | % 8
  \break
  \mark \default r4 bes2-- bes4-- | % 9
  r4 c'2-- c'4-- | % 10
  r4 a2-- a4-- | % 11
  r4 bes2-- bes4-- | % 12
  r4 bes2--\< bes4-- | % 13
  r4 g2-- g4-- | % 14
  r4 g2-- g4-- | % 15
  r4 a2--\! a4-- | % 16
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
  \mark \default f'4\f f'4 f'4 f'4 | % 25
  f'4 f'4 f'2-- | % 26
  ees'2-- ees'4 ees'4 | % 27
  g'4 g'4 g'4 g'4 | % 28
  bes'2--\> g'4 g'4 | % 29
  g'4 g'4 g'4 g'4 | % 30
  a'4^\markup { \italic "rit." } a'4 a'2-- | % 31
  f'2--\!\mp f'4 f'4 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "T. Sx." } { \clef "treble_8" \time 4/4 \key bes \major \mark \default f1--\mp | % 1
  g1-- | % 2
  g1-- | % 3
  f1-- | % 4
  f1-- | % 5
  g1-- | % 6
  f1-- | % 7
  f1-- | % 8
  \break
  \mark \default r4 bes2-- bes4-- | % 9
  r4 c'2-- c'4-- | % 10
  r4 a2-- a4-- | % 11
  r4 bes2-- bes4-- | % 12
  r4 bes2--\< bes4-- | % 13
  r4 g2-- g4-- | % 14
  r4 g2-- g4-- | % 15
  r4 a2--\! a4-- | % 16
  \break
  \mark \default r4 f4-.\f r4 f4-. | % 17
  r4 g4-. r4 g4-. | % 18
  r4 f4-. r4 f4-. | % 19
  r4 bes4-. r4 bes4-. | % 20
  r4 g4-. r4 g4-. | % 21
  r4 f4-. r4 f4-. | % 22
  r4 g4-. r4 g4-. | % 23
  r4 a4-. r4 a4-. | % 24
  \break
  \mark \default f1 | % 25
  f1 | % 26
  g1 | % 27
  g1 | % 28
  g2\> g2 | % 29
  g2 g2 | % 30
  f2^\markup { \italic "rit." } f2 | % 31
  f1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "B. Sx." } { \clef "bass" \time 4/4 \key bes \major \mark \default bes,4--\mp d,4-- f,4-- bes,4-- | % 1
  ees,4-- bes,4-- bes,4-- f,4-- | % 2
  ees,4-- ees,4-- g,4-- f,4-- | % 3
  a,4-- a,4-- a,4-- bes,4-- | % 4
  bes,4-- d,4-- f,4-- bes,4-- | % 5
  ees,4-- g,4-- g,4-- f,4-- | % 6
  a,4-- a,4-- a,4-- bes,4-- | % 7
  bes,4-- f,4-- f,4-- bes,4-- | % 8
  \break
  \mark \default g,1-- | % 9
  ees,1-- | % 10
  f,1-- | % 11
  bes,1-- | % 12
  bes,1--\< | % 13
  ees,1-- | % 14
  ees,1-- | % 15
  f,1--\! | % 16
  \break
  \mark \default bes,4-.\f r4 f,4-. r4 | % 17
  ees,4-. r4 g,4-. r4 | % 18
  a,4-. r4 a,4-. r4 | % 19
  g,4-. r4 d,4-. r4 | % 20
  ees,4-. r4 bes,4-. r4 | % 21
  d,4-. r4 a,4-. r4 | % 22
  ees,4-. r4 g,4-. r4 | % 23
  f,4-. r4 a,4-. r4 | % 24
  \break
  \mark \default bes,1 | % 25
  bes,1 | % 26
  ees,1 | % 27
  ees,1 | % 28
  ees,2\> ees,2 | % 29
  ees,2 ees,2 | % 30
  a,2^\markup { \italic "rit." } a,2 | % 31
  bes,1\!\mp | % 32
 \bar "|." } >>
\new StaffGroup << \new Staff \with { instrumentName = "Tpt. 1" } { \clef "treble" \time 4/4 \key bes \major \mark \default d'2\mp f'2 | % 1
  ees'4 c'4 d'2 | % 2
  ees'2 g'2 | % 3
  f'4 d'4 ees'2 | % 4
  d'4 d'4 f'2 | % 5
  ees'4 c'4 d'2 | % 6
  f'2 c''2 | % 7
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
  \mark \default d'2\f f'2 | % 17
  ees'4 c'4 d'2 | % 18
  f'2 a'2 | % 19
  g'4 ees'4 f'2 | % 20
  g'2 bes'2 | % 21
  a'4 f'4 g'2 | % 22
  g'2 ees'2 | % 23
  f'1 | % 24
  \break
  \mark \default d''1 | % 25
  d''1 | % 26
  ees''1 | % 27
  ees''1 | % 28
  ees''2\> ees''2 | % 29
  c''2 c''2 | % 30
  c''2^\markup { \italic "rit." } c''2 | % 31
  d''1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tpt. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default f'1--\mp | % 1
  ees'1-- | % 2
  c'1-- | % 3
  c'1-- | % 4
  d'1-- | % 5
  c'1-- | % 6
  c'1-- | % 7
  d'1-- | % 8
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
  \mark \default r4 d'4-.\f r4 d'4-. | % 17
  r4 c'4-. r4 c'4-. | % 18
  r4 c'4-. r4 c'4-. | % 19
  r4 d'4-. r4 d'4-. | % 20
  r4 ees'4-. r4 ees'4-. | % 21
  r4 f'4-. r4 f'4-. | % 22
  r4 c'4-. r4 c'4-. | % 23
  r4 c'4-. r4 c'4-. | % 24
  \break
  \mark \default f'1 | % 25
  f'1 | % 26
  g'1 | % 27
  g'1 | % 28
  g'2\> g'2 | % 29
  g'2 g'2 | % 30
  f'2^\markup { \italic "rit." } f'2 | % 31
  f'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tpt. 3" } { \clef "treble" \time 4/4 \key bes \major \mark \default f'1--\mp | % 1
  g'1-- | % 2
  g'1-- | % 3
  f'1-- | % 4
  f'1-- | % 5
  g'1-- | % 6
  f'1-- | % 7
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
  \mark \default r4 f'4-.\f r4 f'4-. | % 17
  r4 g'4-. r4 g'4-. | % 18
  r4 f'4-. r4 f'4-. | % 19
  r4 bes'4-. r4 bes'4-. | % 20
  r4 g'4-. r4 g'4-. | % 21
  r4 f'4-. r4 f'4-. | % 22
  r4 g'4-. r4 g'4-. | % 23
  r4 a'4-. r4 a'4-. | % 24
  \break
  \mark \default d'1 | % 25
  f'1 | % 26
  c'1 | % 27
  ees'1 | % 28
  g'2\> f'2 | % 29
  ees'2 c''2 | % 30
  f'2^\markup { \italic "rit." } c''2 | % 31
  bes'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Hn. 1" } { \clef "treble" \time 4/4 \key bes \major \mark \default f'1--\mp | % 1
  ees'1-- | % 2
  c'1-- | % 3
  c'1-- | % 4
  d'1-- | % 5
  c'1-- | % 6
  c'1-- | % 7
  d'1-- | % 8
  \break
  \mark \default g'2-- g'2-- | % 9
  g'2-- g'2-- | % 10
  f'2-- f'2-- | % 11
  d'2-- d'2-- | % 12
  f'2--\< f'2-- | % 13
  ees'2-- ees'2-- | % 14
  c'2-- c'2-- | % 15
  c'2--\! c'2-- | % 16
  \break
  \mark \default r4 d'4-.\f r4 d'4-. | % 17
  r4 c'4-. r4 c'4-. | % 18
  r4 c'4-. r4 c'4-. | % 19
  r4 d'4-. r4 d'4-. | % 20
  r4 ees'4-. r4 ees'4-. | % 21
  r4 f'4-. r4 f'4-. | % 22
  r4 c'4-. r4 c'4-. | % 23
  r4 c'4-. r4 c'4-. | % 24
  \break
  \mark \default f'1 | % 25
  f'1 | % 26
  g'1 | % 27
  g'1 | % 28
  g'2\> g'2 | % 29
  g'2 g'2 | % 30
  f'2^\markup { \italic "rit." } f'2 | % 31
  f'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Hn. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default f1--\mp | % 1
  g1-- | % 2
  g1-- | % 3
  f1-- | % 4
  f1-- | % 5
  g1-- | % 6
  f1-- | % 7
  f1-- | % 8
  \break
  \mark \default r4 bes2-- bes4-- | % 9
  r4 c'2-- c'4-- | % 10
  r4 a2-- a4-- | % 11
  r4 bes2-- bes4-- | % 12
  r4 bes2--\< bes4-- | % 13
  r4 g2-- g4-- | % 14
  r4 g2-- g4-- | % 15
  r4 a2--\! a4-- | % 16
  \break
  \mark \default r4 f4-.\f r4 f4-. | % 17
  r4 g4-. r4 g4-. | % 18
  r4 f4-. r4 f4-. | % 19
  r4 bes4-. r4 bes4-. | % 20
  r4 g4-. r4 g4-. | % 21
  r4 f4-. r4 f4-. | % 22
  r4 g4-. r4 g4-. | % 23
  r4 a4-. r4 a4-. | % 24
  \break
  \mark \default d'1 | % 25
  d'1 | % 26
  ees'1 | % 27
  ees'1 | % 28
  ees'2\> ees'2 | % 29
  c'2 c'2 | % 30
  c'2^\markup { \italic "rit." } c'2 | % 31
  d'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 1" } { \clef "bass" \time 4/4 \key bes \major \mark \default f1--\mp | % 1
  ees1-- | % 2
  c1-- | % 3
  c1-- | % 4
  d1-- | % 5
  c1-- | % 6
  c1-- | % 7
  d1-- | % 8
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
  \mark \default f4\f f4 f4 f4 | % 17
  g1-- | % 18
  a2-- f4 f4 | % 19
  bes4 g4 g2-- | % 20
  bes2-- g4 g4 | % 21
  f2-- f4 f4 | % 22
  ees4 ees4 g2-- | % 23
  a2-- a4 a4 | % 24
  \break
  \mark \default f4 f4 f4 f4 | % 25
  f4 f4 f2-- | % 26
  ees2-- ees4 ees4 | % 27
  g4 g4 g4 g4 | % 28
  bes2--\> g4 g4 | % 29
  g4 g4 g4 g4 | % 30
  a4^\markup { \italic "rit." } a4 a2-- | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 2" } { \clef "bass" \time 4/4 \key bes \major \mark \default f1--\mp | % 1
  g1-- | % 2
  g1-- | % 3
  f1-- | % 4
  f1-- | % 5
  g1-- | % 6
  f1-- | % 7
  f1-- | % 8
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
  \mark \default r4 f4-.\f r4 f4-. | % 17
  r4 g4-. r4 g4-. | % 18
  r4 f4-. r4 f4-. | % 19
  r4 bes4-. r4 bes4-. | % 20
  r4 g4-. r4 g4-. | % 21
  r4 f4-. r4 f4-. | % 22
  r4 g4-. r4 g4-. | % 23
  r4 a4-. r4 a4-. | % 24
  \break
  \mark \default f1 | % 25
  f1 | % 26
  g1 | % 27
  g1 | % 28
  g2\> g2 | % 29
  g2 g2 | % 30
  f2^\markup { \italic "rit." } f2 | % 31
  f1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 3" } { \clef "bass" \time 4/4 \key bes \major \mark \default bes4--\mp d4-- f4-- bes4-- | % 1
  ees4-- bes4-- bes4-- f4-- | % 2
  ees4-- ees4-- g4-- f4-- | % 3
  a4-- a4-- a4-- bes4-- | % 4
  bes4-- d4-- f4-- bes4-- | % 5
  ees4-- g4-- g4-- f4-- | % 6
  a4-- a4-- a4-- bes4-- | % 7
  bes4-- f4-- f4-- bes4-- | % 8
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
  \mark \default bes4-.\f r4 f4-. r4 | % 17
  ees4-. r4 g4-. r4 | % 18
  a4-. r4 a4-. r4 | % 19
  g4-. r4 d4-. r4 | % 20
  ees4-. r4 bes4-. r4 | % 21
  d4-. r4 a4-. r4 | % 22
  ees4-. r4 g4-. r4 | % 23
  f4-. r4 a4-. r4 | % 24
  \break
  \mark \default bes1 | % 25
  bes1 | % 26
  ees1 | % 27
  ees1 | % 28
  ees2\> ees2 | % 29
  ees2 ees2 | % 30
  a2^\markup { \italic "rit." } a2 | % 31
  bes1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Euph." } { \clef "bass" \time 4/4 \key bes \major \mark \default f1--\mp | % 1
  g1-- | % 2
  g1-- | % 3
  f1-- | % 4
  f1-- | % 5
  g1-- | % 6
  f1-- | % 7
  f1-- | % 8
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
  \mark \default f4\f f4 f4 f4 | % 17
  g1-- | % 18
  a2-- f4 f4 | % 19
  bes4 g4 g2-- | % 20
  bes2-- g4 g4 | % 21
  f2-- f4 f4 | % 22
  ees4 ees4 g2-- | % 23
  a2-- a4 a4 | % 24
  \break
  \mark \default f4 f4 f4 f4 | % 25
  f4 f4 f2-- | % 26
  ees2-- ees4 ees4 | % 27
  g4 g4 g4 g4 | % 28
  bes2--\> g4 g4 | % 29
  g4 g4 g4 g4 | % 30
  a4^\markup { \italic "rit." } a4 a2-- | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Euph. TC" } { \clef "bass" \time 4/4 \key bes \major \mark \default f1--\mp | % 1
  g1-- | % 2
  g1-- | % 3
  f1-- | % 4
  f1-- | % 5
  g1-- | % 6
  f1-- | % 7
  f1-- | % 8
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
  \mark \default f4\f f4 f4 f4 | % 17
  g1-- | % 18
  a2-- f4 f4 | % 19
  bes4 g4 g2-- | % 20
  bes2-- g4 g4 | % 21
  f2-- f4 f4 | % 22
  ees4 ees4 g2-- | % 23
  a2-- a4 a4 | % 24
  \break
  \mark \default f4 f4 f4 f4 | % 25
  f4 f4 f2-- | % 26
  ees2-- ees4 ees4 | % 27
  g4 g4 g4 g4 | % 28
  bes2--\> g4 g4 | % 29
  g4 g4 g4 g4 | % 30
  a4^\markup { \italic "rit." } a4 a2-- | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tuba" } { \clef "bass" \time 4/4 \key bes \major \mark \default bes,4--\mp d,4-- f,4-- bes,4-- | % 1
  ees,4-- bes,4-- bes,4-- f,4-- | % 2
  ees,4-- ees,4-- g,4-- f,4-- | % 3
  a,4-- a,4-- a,4-- bes,4-- | % 4
  bes,4-- d,4-- f,4-- bes,4-- | % 5
  ees,4-- g,4-- g,4-- f,4-- | % 6
  a,4-- a,4-- a,4-- bes,4-- | % 7
  bes,4-- f,4-- f,4-- bes,4-- | % 8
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
  \mark \default bes,4-.\f r4 f,4-. r4 | % 17
  ees,4-. r4 g,4-. r4 | % 18
  a,4-. r4 a,4-. r4 | % 19
  g,4-. r4 d,4-. r4 | % 20
  ees,4-. r4 bes,4-. r4 | % 21
  d,4-. r4 a,4-. r4 | % 22
  ees,4-. r4 g,4-. r4 | % 23
  f,4-. r4 a,4-. r4 | % 24
  \break
  \mark \default bes,1 | % 25
  bes,1 | % 26
  ees,1 | % 27
  ees,1 | % 28
  ees,2\> ees,2 | % 29
  ees,2 ees,2 | % 30
  a,2^\markup { \italic "rit." } a,2 | % 31
  bes,1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bass" } { \clef "bass" \time 4/4 \key bes \major \mark \default bes,4--\mp d,4-- f,4-- bes,4-- | % 1
  ees,4-- bes,4-- bes,4-- f,4-- | % 2
  ees,4-- ees,4-- g,4-- f,4-- | % 3
  a,4-- a,4-- a,4-- bes,4-- | % 4
  bes,4-- d,4-- f,4-- bes,4-- | % 5
  ees,4-- g,4-- g,4-- f,4-- | % 6
  a,4-- a,4-- a,4-- bes,4-- | % 7
  bes,4-- f,4-- f,4-- bes,4-- | % 8
  \break
  \mark \default g,1-- | % 9
  ees,1-- | % 10
  f,1-- | % 11
  bes,1-- | % 12
  bes,1--\< | % 13
  ees,1-- | % 14
  ees,1-- | % 15
  f,1--\! | % 16
  \break
  \mark \default bes,4-.\f r4 f,4-. r4 | % 17
  ees,4-. r4 g,4-. r4 | % 18
  a,4-. r4 a,4-. r4 | % 19
  g,4-. r4 d,4-. r4 | % 20
  ees,4-. r4 bes,4-. r4 | % 21
  d,4-. r4 a,4-. r4 | % 22
  ees,4-. r4 g,4-. r4 | % 23
  f,4-. r4 a,4-. r4 | % 24
  \break
  \mark \default bes,1 | % 25
  bes,1 | % 26
  ees,1 | % 27
  ees,1 | % 28
  ees,2\> ees,2 | % 29
  ees,2 ees,2 | % 30
  a,2^\markup { \italic "rit." } a,2 | % 31
  bes,1\!\mp | % 32
 \bar "|." } >>
\new StaffGroup << \new Staff \with { instrumentName = "Timp." } { \clef "bass" \time 4/4 \mark \default bes,1--\mp | % 1
  R1*4/4 | % 2
  bes,1-- | % 3
  R1*4/4 | % 4
  bes,1-- | % 5
  R1*4/4 | % 6
  f,1-- | % 7
  bes,1-- | % 8
  \break
  \mark \default bes,1-- | % 9
  R1*4/4 | % 10
  f,1-- | % 11
  R1*4/4 | % 12
  bes,1--\< | % 13
  R1*4/4 | % 14
  bes,1-- | % 15
  f,1--\! | % 16
  \break
  \mark \default bes,1--\f | % 17
  R1*4/4 | % 18
  f,1-- | % 19
  R1*4/4 | % 20
  bes,1-- | % 21
  R1*4/4 | % 22
  bes,1-- | % 23
  f,1-- | % 24
  \break
  \mark \default bes,1-- | % 25
  R1*4/4 | % 26
  bes,1-- | % 27
  R1*4/4 | % 28
  bes,1--\> | % 29
  R1*4/4 | % 30
  f,1--^\markup { \italic "rit." } | % 31
  bes,1--\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Mal." } { \clef "treble" \time 4/4 \key bes \major \mark \default bes'4--\mp d''4-- f''4-- bes'4-- | % 1
  g''4-- ees''4-- bes'4-- g'4-- | % 2
  g'4-- c''4-- ees''4-- g''4-- | % 3
  a''4-- f''4-- c''4-- a'4-- | % 4
  bes'4-- d''4-- f''4-- bes'4-- | % 5
  g''4-- ees''4-- c''4-- g'4-- | % 6
  a'4-- c''4-- f''4-- a''4-- | % 7
  bes'4-- f''4-- d''4-- bes'4-- | % 8
  \break
  \mark \default g''2-- d''2-- | % 9
  g''2-- g'2-- | % 10
  a''2-- f''2-- | % 11
  bes'2-- d''2-- | % 12
  bes'2--\< f''2-- | % 13
  g''2-- g'2-- | % 14
  g''2-- ees''2-- | % 15
  a''2--\! a'2-- | % 16
  \break
  \mark \default r4 f''4-.\f r4 bes'4-. | % 17
  r4 g''4-. r4 ees''4-. | % 18
  r4 f''4-. r4 a''4-. | % 19
  r4 g''4-. r4 d''4-. | % 20
  r4 ees''4-. r4 g''4-. | % 21
  r4 a''4-. r4 f''4-. | % 22
  r4 ees''4-. r4 g''4-. | % 23
  r4 a''4-. r4 f''4-. | % 24
  \break
  \mark \default bes'4-- r4 f''4-- r4 | % 25
  d''4-- r4 bes'4-- r4 | % 26
  g''4-- r4 ees''4-- r4 | % 27
  g'4-- r4 g''4-- r4 | % 28
  g''4--\> r4 ees''4-- r4 | % 29
  g'4-- r4 g''4-- r4 | % 30
  a''4--^\markup { \italic "rit." } r4 f''4-- r4 | % 31
  d''4--\!\mp r4 bes'4-- r4 | % 32
 \bar "|." }
\new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = "S.D./B.D./Aux" } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\f sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4 r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8 sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4 r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >> >> >> } }

\bookpart { \header { title = "No. 5"  footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \header { piece = "No. 5" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } << \new StaffGroup << \new Staff \with { instrumentName = "Fl. 1" } { \clef "treble" \time 4/4 \key ees \major \tempo "Moderato" 4 = 92 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g'2\mp g'4 aes'4 | % 9
  bes'2 g'2 | % 10
  f'2 f'4 g'4 | % 11
  aes'2 f'2 | % 12
  g'2\< g'4 f'4 | % 13
  aes'2 aes'4 g'4 | % 14
  g'2 aes'4 aes'4 | % 15
  f'1\! | % 16
  \break
  \mark \default g''1--\f | % 17
  g''1-- | % 18
  f''1-- | % 19
  ees''1-- | % 20
  c''1-- | % 21
  c''1-- | % 22
  c''1-- | % 23
  d''1-- | % 24
  \break
  \mark \default g'1 | % 25
  g'2 f'2 | % 26
  f'1 | % 27
  f'2 ees'2 | % 28
  c''2\> c''4 bes'4 | % 29
  aes'2 g'4 f'4 | % 30
  bes'2^\markup { \italic "rit." } f'2 | % 31
  ees'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Fl. 2" } { \clef "treble" \time 4/4 \key ees \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default c''4--\mp c''2-- c''4-- | % 9
  d''4-- d''2-- d''4-- | % 10
  f''4-- f''2-- f''4-- | % 11
  f''4-- f''2-- f''4-- | % 12
  g''4--\< g''2-- g''4-- | % 13
  ees''4-- ees''2-- ees''4-- | % 14
  ees''4-- ees''2-- ees''4-- | % 15
  d''4--\! d''2-- d''4-- | % 16
  \break
  \mark \default g'2\f g'4 f'4 | % 17
  ees'2 g'2 | % 18
  bes'2 bes'4 aes'4 | % 19
  g'2 bes'2 | % 20
  c''2 c''4 bes'4 | % 21
  aes'2 c''2 | % 22
  c''2 bes'4 aes'4 | % 23
  bes'1 | % 24
  \break
  \mark \default ees''2-- ees''2-- | % 25
  c''2-- c''2-- | % 26
  c''2-- c''2-- | % 27
  d''2-- d''2-- | % 28
  g''2--\> g''2-- | % 29
  f''2-- f''2-- | % 30
  f''2--^\markup { \italic "rit." } f''2-- | % 31
  g''2--\!\mp g''2-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Ob. 1" } { \clef "treble" \time 4/4 \key ees \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default c'4--\mp c'2-- c'4-- | % 9
  d'4-- d'2-- d'4-- | % 10
  f'4-- f'2-- f'4-- | % 11
  f'4-- f'2-- f'4-- | % 12
  g'4--\< g'2-- g'4-- | % 13
  ees'4-- ees'2-- ees'4-- | % 14
  ees'4-- ees'2-- ees'4-- | % 15
  d'4--\! d'2-- d'4-- | % 16
  \break
  \mark \default bes'1--\f | % 17
  bes'1-- | % 18
  bes'1-- | % 19
  bes'1-- | % 20
  g'1-- | % 21
  aes'1-- | % 22
  aes'1-- | % 23
  bes'1-- | % 24
  \break
  \mark \default ees'2-- ees'2-- | % 25
  c'2-- c'2-- | % 26
  c'2-- c'2-- | % 27
  d'2-- d'2-- | % 28
  g'2--\> g'2-- | % 29
  f'2-- f'2-- | % 30
  f'2--^\markup { \italic "rit." } f'2-- | % 31
  g'2--\!\mp g'2-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Ob. 2" } { \clef "treble" \time 4/4 \key ees \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g'4--\mp g'2-- g'4-- | % 9
  g'4-- g'2-- g'4-- | % 10
  aes'4-- aes'2-- aes'4-- | % 11
  aes'4-- aes'2-- aes'4-- | % 12
  c''4--\< c''2-- c''4-- | % 13
  c''4-- c''2-- c''4-- | % 14
  bes'4-- bes'2-- bes'4-- | % 15
  bes'4--\! bes'2-- bes'4-- | % 16
  \break
  \mark \default g'1--\f | % 17
  g'1-- | % 18
  f'1-- | % 19
  ees'1-- | % 20
  c'1-- | % 21
  c'1-- | % 22
  c'1-- | % 23
  d'1-- | % 24
  \break
  \mark \default r4 g'2-- g'4-- | % 25
  r4 g'2-- g'4-- | % 26
  r4 aes'2-- aes'4-- | % 27
  r4 bes'2-- bes'4-- | % 28
  r4 c''2--\> c''4-- | % 29
  r4 c''2-- c''4-- | % 30
  r4 bes'2--^\markup { \italic "rit." } bes'4-- | % 31
  r4 bes'2--\!\mp bes'4-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bsn. 1" } { \clef "bass" \time 4/4 \key ees \major \mark \default r4 bes,4-.\mp r4 bes,4-. | % 1
  r4 bes,4-. r4 bes,4-. | % 2
  r4 bes,4-. r4 bes,4-. | % 3
  r4 bes,4-. r4 bes,4-. | % 4
  r4 bes,4-. r4 bes,4-. | % 5
  r4 bes,4-. r4 bes,4-. | % 6
  r4 bes,4-. r4 bes,4-. | % 7
  r4 bes,4-. r4 bes,4-. | % 8
  \break
  \mark \default g4-- g2-- g4-- | % 9
  g4-- g2-- g4-- | % 10
  aes4-- aes2-- aes4-- | % 11
  aes4-- aes2-- aes4-- | % 12
  c'4--\< c'2-- c'4-- | % 13
  c'4-- c'2-- c'4-- | % 14
  bes4-- bes2-- bes4-- | % 15
  bes4--\! bes2-- bes4-- | % 16
  \break
  \mark \default bes1--\f | % 17
  bes1-- | % 18
  bes1-- | % 19
  bes1-- | % 20
  g1-- | % 21
  aes1-- | % 22
  aes1-- | % 23
  bes1-- | % 24
  \break
  \mark \default r4 g2-- g4-- | % 25
  r4 g2-- g4-- | % 26
  r4 aes2-- aes4-- | % 27
  r4 bes2-- bes4-- | % 28
  r4 c'2--\> c'4-- | % 29
  r4 c'2-- c'4-- | % 30
  r4 bes2--^\markup { \italic "rit." } bes4-- | % 31
  r4 bes2--\!\mp bes4-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bsn. 2" } { \clef "bass" \time 4/4 \key ees \major \mark \default ees,4-.\mp r4 bes,4-. r4 | % 1
  ees,4-. r4 bes,4-. r4 | % 2
  d,4-. r4 f,4-. r4 | % 3
  ees,4-. r4 bes,4-. r4 | % 4
  ees,4-. r4 bes,4-. r4 | % 5
  ees,4-. r4 bes,4-. r4 | % 6
  d,4-. r4 f,4-. r4 | % 7
  ees,4-. r4 bes,4-. r4 | % 8
  \break
  \mark \default ees,2-- g,2-- | % 9
  g,2-- d,2-- | % 10
  f,2-- aes,2-- | % 11
  f,2-- aes,2-- | % 12
  ees,2--\< g,2-- | % 13
  aes,2-- ees,2-- | % 14
  ees,2-- bes,2-- | % 15
  bes,2--\! f,2-- | % 16
  \break
  \mark \default ees,4--\f g,4-- bes,4-- f,4-- | % 17
  ees,4-- bes,4-- bes,4-- f,4-- | % 18
  d,4-- d,4-- f,4-- ees,4-- | % 19
  ees,4-- bes,4-- bes,4-- f,4-- | % 20
  ees,4-- ees,4-- g,4-- f,4-- | % 21
  aes,4-- ees,4-- ees,4-- bes,4-- | % 22
  f,4-- aes,4-- aes,4-- g,4-- | % 23
  bes,4-- f,4-- f,4-- bes,4-- | % 24
  \break
  \mark \default ees,1-- | % 25
  ees,1-- | % 26
  f,1-- | % 27
  bes,1-- | % 28
  ees,1--\> | % 29
  f,1-- | % 30
  d,1--^\markup { \italic "rit." } | % 31
  ees,1--\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 1" } { \clef "treble" \time 4/4 \key ees \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g'2\mp g'4 aes'4 | % 9
  bes'2 g'2 | % 10
  f'2 f'4 g'4 | % 11
  aes'2 f'2 | % 12
  g'2\< g'4 f'4 | % 13
  aes'2 aes'4 g'4 | % 14
  g'2 aes'4 aes'4 | % 15
  f'1\! | % 16
  \break
  \mark \default g'1--\f | % 17
  g'1-- | % 18
  f'1-- | % 19
  ees'1-- | % 20
  c'1-- | % 21
  c'1-- | % 22
  c'1-- | % 23
  d'1-- | % 24
  \break
  \mark \default g'1 | % 25
  g'2 f'2 | % 26
  f'1 | % 27
  f'2 ees'2 | % 28
  c''2\> c''4 bes'4 | % 29
  aes'2 g'4 f'4 | % 30
  bes'2^\markup { \italic "rit." } f'2 | % 31
  ees'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 2" } { \clef "treble" \time 4/4 \key ees \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default c'4--\mp c'2-- c'4-- | % 9
  d'4-- d'2-- d'4-- | % 10
  f'4-- f'2-- f'4-- | % 11
  f'4-- f'2-- f'4-- | % 12
  g'4--\< g'2-- g'4-- | % 13
  ees'4-- ees'2-- ees'4-- | % 14
  ees'4-- ees'2-- ees'4-- | % 15
  d'4--\! d'2-- d'4-- | % 16
  \break
  \mark \default bes'1--\f | % 17
  bes'1-- | % 18
  bes'1-- | % 19
  bes'1-- | % 20
  g'1-- | % 21
  aes'1-- | % 22
  aes'1-- | % 23
  bes'1-- | % 24
  \break
  \mark \default ees'2-- ees'2-- | % 25
  c'2-- c'2-- | % 26
  c'2-- c'2-- | % 27
  d'2-- d'2-- | % 28
  g'2--\> g'2-- | % 29
  f'2-- f'2-- | % 30
  f'2--^\markup { \italic "rit." } f'2-- | % 31
  g'2--\!\mp g'2-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 3" } { \clef "treble" \time 4/4 \key ees \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g4--\mp g2-- g4-- | % 9
  g4-- g2-- g4-- | % 10
  aes4-- aes2-- aes4-- | % 11
  aes4-- aes2-- aes4-- | % 12
  c'4--\< c'2-- c'4-- | % 13
  c'4-- c'2-- c'4-- | % 14
  bes4-- bes2-- bes4-- | % 15
  bes4--\! bes2-- bes4-- | % 16
  \break
  \mark \default g2\f g4 f4 | % 17
  ees2 g2 | % 18
  bes2 bes4 aes4 | % 19
  g2 bes2 | % 20
  c'2 c'4 bes4 | % 21
  aes2 c'2 | % 22
  c'2 bes4 aes4 | % 23
  bes1 | % 24
  \break
  \mark \default r4 g2-- g4-- | % 25
  r4 g2-- g4-- | % 26
  r4 aes2-- aes4-- | % 27
  r4 bes2-- bes4-- | % 28
  r4 c'2--\> c'4-- | % 29
  r4 c'2-- c'4-- | % 30
  r4 bes2--^\markup { \italic "rit." } bes4-- | % 31
  r4 bes2--\!\mp bes4-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "B. Cl." } { \clef "bass" \time 4/4 \key ees \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g,4--\mp g,2-- g,4-- | % 9
  g,4-- g,2-- g,4-- | % 10
  aes,4-- aes,2-- aes,4-- | % 11
  aes,4-- aes,2-- aes,4-- | % 12
  c4--\< c2-- c4-- | % 13
  c4-- c2-- c4-- | % 14
  bes,4-- bes,2-- bes,4-- | % 15
  bes,4--\! bes,2-- bes,4-- | % 16
  \break
  \mark \default bes1--\f | % 17
  bes1-- | % 18
  bes1-- | % 19
  bes1-- | % 20
  g1-- | % 21
  aes1-- | % 22
  aes1-- | % 23
  bes1-- | % 24
  \break
  \mark \default r4 g,2-- g,4-- | % 25
  r4 g,2-- g,4-- | % 26
  r4 aes,2-- aes,4-- | % 27
  r4 bes,2-- bes,4-- | % 28
  r4 c2--\> c4-- | % 29
  r4 c2-- c4-- | % 30
  r4 bes,2--^\markup { \italic "rit." } bes,4-- | % 31
  r4 bes,2--\!\mp bes,4-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "A. Sx. 1" } { \clef "treble" \time 4/4 \key ees \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default ees'2--\mp ees'2-- | % 9
  g'4 g'4 bes'2-- | % 10
  aes'2-- aes'4 aes'4 | % 11
  f'4 f'4 aes'4 aes'4 | % 12
  ees'1--\< | % 13
  ees'2-- ees'4 ees'4 | % 14
  ees'4 ees'4 ees'2-- | % 15
  f'2--\! f'4 f'4 | % 16
  \break
  \mark \default bes'1--\f | % 17
  bes'1-- | % 18
  bes'1-- | % 19
  bes'1-- | % 20
  g'1-- | % 21
  aes'1-- | % 22
  aes'1-- | % 23
  bes'1-- | % 24
  \break
  \mark \default ees'2-- ees'2-- | % 25
  c'2-- c'2-- | % 26
  c'2-- c'2-- | % 27
  d'2-- d'2-- | % 28
  g'2--\> g'2-- | % 29
  f'2-- f'2-- | % 30
  f'2--^\markup { \italic "rit." } f'2-- | % 31
  g'2--\!\mp g'2-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "A. Sx. 2" } { \clef "treble" \time 4/4 \key ees \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g4--\mp g2-- g4-- | % 9
  g4-- g2-- g4-- | % 10
  aes4-- aes2-- aes4-- | % 11
  aes4-- aes2-- aes4-- | % 12
  c'4--\< c'2-- c'4-- | % 13
  c'4-- c'2-- c'4-- | % 14
  bes4-- bes2-- bes4-- | % 15
  bes4--\! bes2-- bes4-- | % 16
  \break
  \mark \default ees'2--\f ees'2-- | % 17
  g'4 g'4 bes'2-- | % 18
  f'2-- f'4 f'4 | % 19
  ees'4 ees'4 g'4 g'4 | % 20
  g'1-- | % 21
  ees'4 ees'4 ees'4 ees'4 | % 22
  aes'4 aes'4 aes'2-- | % 23
  f'2-- f'4 f'4 | % 24
  \break
  \mark \default r4 g2-- g4-- | % 25
  r4 g2-- g4-- | % 26
  r4 aes2-- aes4-- | % 27
  r4 bes2-- bes4-- | % 28
  r4 c'2--\> c'4-- | % 29
  r4 c'2-- c'4-- | % 30
  r4 bes2--^\markup { \italic "rit." } bes4-- | % 31
  r4 bes2--\!\mp bes4-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "T. Sx." } { \clef "treble_8" \time 4/4 \key ees \major \mark \default r4 bes4-.\mp r4 bes4-. | % 1
  r4 bes4-. r4 bes4-. | % 2
  r4 bes4-. r4 bes4-. | % 3
  r4 bes4-. r4 bes4-. | % 4
  r4 bes4-. r4 bes4-. | % 5
  r4 bes4-. r4 bes4-. | % 6
  r4 bes4-. r4 bes4-. | % 7
  r4 bes4-. r4 bes4-. | % 8
  \break
  \mark \default g4-- g2-- g4-- | % 9
  g4-- g2-- g4-- | % 10
  aes4-- aes2-- aes4-- | % 11
  aes4-- aes2-- aes4-- | % 12
  c'4--\< c'2-- c'4-- | % 13
  c'4-- c'2-- c'4-- | % 14
  bes4-- bes2-- bes4-- | % 15
  bes4--\! bes2-- bes4-- | % 16
  \break
  \mark \default bes1--\f | % 17
  bes1-- | % 18
  bes1-- | % 19
  bes1-- | % 20
  g1-- | % 21
  aes1-- | % 22
  aes1-- | % 23
  bes1-- | % 24
  \break
  \mark \default r4 g2-- g4-- | % 25
  r4 g2-- g4-- | % 26
  r4 aes2-- aes4-- | % 27
  r4 bes2-- bes4-- | % 28
  r4 c'2--\> c'4-- | % 29
  r4 c'2-- c'4-- | % 30
  r4 bes2--^\markup { \italic "rit." } bes4-- | % 31
  r4 bes2--\!\mp bes4-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "B. Sx." } { \clef "bass" \time 4/4 \key ees \major \mark \default ees,4-.\mp r4 bes,4-. r4 | % 1
  ees,4-. r4 bes,4-. r4 | % 2
  d,4-. r4 f,4-. r4 | % 3
  ees,4-. r4 bes,4-. r4 | % 4
  ees,4-. r4 bes,4-. r4 | % 5
  ees,4-. r4 bes,4-. r4 | % 6
  d,4-. r4 f,4-. r4 | % 7
  ees,4-. r4 bes,4-. r4 | % 8
  \break
  \mark \default ees,2-- g,2-- | % 9
  g,2-- d,2-- | % 10
  f,2-- aes,2-- | % 11
  f,2-- aes,2-- | % 12
  ees,2--\< g,2-- | % 13
  aes,2-- ees,2-- | % 14
  ees,2-- bes,2-- | % 15
  bes,2--\! f,2-- | % 16
  \break
  \mark \default ees,4--\f g,4-- bes,4-- f,4-- | % 17
  ees,4-- bes,4-- bes,4-- f,4-- | % 18
  d,4-- d,4-- f,4-- ees,4-- | % 19
  ees,4-- bes,4-- bes,4-- f,4-- | % 20
  ees,4-- ees,4-- g,4-- f,4-- | % 21
  aes,4-- ees,4-- ees,4-- bes,4-- | % 22
  f,4-- aes,4-- aes,4-- g,4-- | % 23
  bes,4-- f,4-- f,4-- bes,4-- | % 24
  \break
  \mark \default ees,1-- | % 25
  ees,1-- | % 26
  f,1-- | % 27
  bes,1-- | % 28
  ees,1--\> | % 29
  f,1-- | % 30
  d,1--^\markup { \italic "rit." } | % 31
  ees,1--\!\mp | % 32
 \bar "|." } >>
\new StaffGroup << \new Staff \with { instrumentName = "Tpt. 1" } { \clef "treble" \time 4/4 \key ees \major \mark \default g'2\mp g'4 f'4 | % 1
  ees'2 g'2 | % 2
  bes'2 bes'4 aes'4 | % 3
  g'2 bes'2 | % 4
  g'4 g'4 g'4 f'4 | % 5
  ees'2 g'2 | % 6
  bes'2 aes'4 f'4 | % 7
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
  \mark \default g'1--\f | % 17
  g'1-- | % 18
  f'1-- | % 19
  ees'1-- | % 20
  c'1-- | % 21
  c'1-- | % 22
  c'1-- | % 23
  d'1-- | % 24
  \break
  \mark \default g'1 | % 25
  g'2 f'2 | % 26
  f'1 | % 27
  f'2 ees'2 | % 28
  c''2\> c''4 bes'4 | % 29
  aes'2 g'4 f'4 | % 30
  bes'2^\markup { \italic "rit." } f'2 | % 31
  ees'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tpt. 2" } { \clef "treble" \time 4/4 \key ees \major \mark \default r4 g'4-.\mp r4 g'4-. | % 1
  r4 g'4-. r4 g'4-. | % 2
  r4 f'4-. r4 f'4-. | % 3
  r4 g'4-. r4 g'4-. | % 4
  r4 g'4-. r4 g'4-. | % 5
  r4 g'4-. r4 g'4-. | % 6
  r4 f'4-. r4 f'4-. | % 7
  r4 g'4-. r4 g'4-. | % 8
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
  \mark \default bes'1--\f | % 17
  bes'1-- | % 18
  bes'1-- | % 19
  bes'1-- | % 20
  g'1-- | % 21
  aes'1-- | % 22
  aes'1-- | % 23
  bes'1-- | % 24
  \break
  \mark \default ees'2-- ees'2-- | % 25
  c'2-- c'2-- | % 26
  c'2-- c'2-- | % 27
  d'2-- d'2-- | % 28
  g'2--\> g'2-- | % 29
  f'2-- f'2-- | % 30
  f'2--^\markup { \italic "rit." } f'2-- | % 31
  g'2--\!\mp g'2-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tpt. 3" } { \clef "treble" \time 4/4 \key ees \major \mark \default r4 bes4-.\mp r4 bes4-. | % 1
  r4 bes4-. r4 bes4-. | % 2
  r4 bes4-. r4 bes4-. | % 3
  r4 bes4-. r4 bes4-. | % 4
  r4 bes4-. r4 bes4-. | % 5
  r4 bes4-. r4 bes4-. | % 6
  r4 bes4-. r4 bes4-. | % 7
  r4 bes4-. r4 bes4-. | % 8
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
  \mark \default g'2\f g'4 f'4 | % 17
  ees'2 g'2 | % 18
  bes'2 bes'4 aes'4 | % 19
  g'2 bes'2 | % 20
  c''2 c''4 bes'4 | % 21
  aes'2 c''2 | % 22
  c''2 bes'4 aes'4 | % 23
  bes'1 | % 24
  \break
  \mark \default r4 g'2-- g'4-- | % 25
  r4 g'2-- g'4-- | % 26
  r4 aes'2-- aes'4-- | % 27
  r4 bes'2-- bes'4-- | % 28
  r4 c''2--\> c''4-- | % 29
  r4 c''2-- c''4-- | % 30
  r4 bes'2--^\markup { \italic "rit." } bes'4-- | % 31
  r4 bes'2--\!\mp bes'4-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Hn. 1" } { \clef "treble" \time 4/4 \key ees \major \mark \default r4 g'4-.\mp r4 g'4-. | % 1
  r4 g'4-. r4 g'4-. | % 2
  r4 f'4-. r4 f'4-. | % 3
  r4 g'4-. r4 g'4-. | % 4
  r4 g'4-. r4 g'4-. | % 5
  r4 g'4-. r4 g'4-. | % 6
  r4 f'4-. r4 f'4-. | % 7
  r4 g'4-. r4 g'4-. | % 8
  \break
  \mark \default c'4-- c'2-- c'4-- | % 9
  d'4-- d'2-- d'4-- | % 10
  f'4-- f'2-- f'4-- | % 11
  f'4-- f'2-- f'4-- | % 12
  g'4--\< g'2-- g'4-- | % 13
  ees'4-- ees'2-- ees'4-- | % 14
  ees'4-- ees'2-- ees'4-- | % 15
  d'4--\! d'2-- d'4-- | % 16
  \break
  \mark \default bes1--\f | % 17
  bes1-- | % 18
  bes1-- | % 19
  bes1-- | % 20
  g1-- | % 21
  aes1-- | % 22
  aes1-- | % 23
  bes1-- | % 24
  \break
  \mark \default ees'2-- ees'2-- | % 25
  c'2-- c'2-- | % 26
  c'2-- c'2-- | % 27
  d'2-- d'2-- | % 28
  g'2--\> g'2-- | % 29
  f'2-- f'2-- | % 30
  f'2--^\markup { \italic "rit." } f'2-- | % 31
  g'2--\!\mp g'2-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Hn. 2" } { \clef "treble" \time 4/4 \key ees \major \mark \default r4 bes4-.\mp r4 bes4-. | % 1
  r4 bes4-. r4 bes4-. | % 2
  r4 bes4-. r4 bes4-. | % 3
  r4 bes4-. r4 bes4-. | % 4
  r4 bes4-. r4 bes4-. | % 5
  r4 bes4-. r4 bes4-. | % 6
  r4 bes4-. r4 bes4-. | % 7
  r4 bes4-. r4 bes4-. | % 8
  \break
  \mark \default g4-- g2-- g4-- | % 9
  g4-- g2-- g4-- | % 10
  aes4-- aes2-- aes4-- | % 11
  aes4-- aes2-- aes4-- | % 12
  c'4--\< c'2-- c'4-- | % 13
  c'4-- c'2-- c'4-- | % 14
  bes4-- bes2-- bes4-- | % 15
  bes4--\! bes2-- bes4-- | % 16
  \break
  \mark \default g'1--\f | % 17
  g'1-- | % 18
  f'1-- | % 19
  ees'1-- | % 20
  c'1-- | % 21
  c'1-- | % 22
  c'1-- | % 23
  d'1-- | % 24
  \break
  \mark \default r4 g2-- g4-- | % 25
  r4 g2-- g4-- | % 26
  r4 aes2-- aes4-- | % 27
  r4 bes2-- bes4-- | % 28
  r4 c'2--\> c'4-- | % 29
  r4 c'2-- c'4-- | % 30
  r4 bes2--^\markup { \italic "rit." } bes4-- | % 31
  r4 bes2--\!\mp bes4-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 1" } { \clef "bass" \time 4/4 \key ees \major \mark \default r4 g4-.\mp r4 g4-. | % 1
  r4 g4-. r4 g4-. | % 2
  r4 f4-. r4 f4-. | % 3
  r4 g4-. r4 g4-. | % 4
  r4 g4-. r4 g4-. | % 5
  r4 g4-. r4 g4-. | % 6
  r4 f4-. r4 f4-. | % 7
  r4 g4-. r4 g4-. | % 8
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
  \mark \default ees2--\f ees2-- | % 17
  g4 g4 bes2-- | % 18
  f2-- f4 f4 | % 19
  ees4 ees4 g4 g4 | % 20
  g1-- | % 21
  ees4 ees4 ees4 ees4 | % 22
  aes4 aes4 aes2-- | % 23
  f2-- f4 f4 | % 24
  \break
  \mark \default ees2-- ees2-- | % 25
  c2-- c2-- | % 26
  c2-- c2-- | % 27
  d2-- d2-- | % 28
  g2--\> g2-- | % 29
  f2-- f2-- | % 30
  f2--^\markup { \italic "rit." } f2-- | % 31
  g2--\!\mp g2-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 2" } { \clef "bass" \time 4/4 \key ees \major \mark \default r4 bes,4-.\mp r4 bes,4-. | % 1
  r4 bes,4-. r4 bes,4-. | % 2
  r4 bes,4-. r4 bes,4-. | % 3
  r4 bes,4-. r4 bes,4-. | % 4
  r4 bes,4-. r4 bes,4-. | % 5
  r4 bes,4-. r4 bes,4-. | % 6
  r4 bes,4-. r4 bes,4-. | % 7
  r4 bes,4-. r4 bes,4-. | % 8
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
  \mark \default bes1--\f | % 17
  bes1-- | % 18
  bes1-- | % 19
  bes1-- | % 20
  g1-- | % 21
  aes1-- | % 22
  aes1-- | % 23
  bes1-- | % 24
  \break
  \mark \default r4 g,2-- g,4-- | % 25
  r4 g,2-- g,4-- | % 26
  r4 aes,2-- aes,4-- | % 27
  r4 bes,2-- bes,4-- | % 28
  r4 c2--\> c4-- | % 29
  r4 c2-- c4-- | % 30
  r4 bes,2--^\markup { \italic "rit." } bes,4-- | % 31
  r4 bes,2--\!\mp bes,4-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 3" } { \clef "bass" \time 4/4 \key ees \major \mark \default ees4-.\mp r4 bes4-. r4 | % 1
  ees4-. r4 bes4-. r4 | % 2
  d4-. r4 f4-. r4 | % 3
  ees4-. r4 bes4-. r4 | % 4
  ees4-. r4 bes4-. r4 | % 5
  ees4-. r4 bes4-. r4 | % 6
  d4-. r4 f4-. r4 | % 7
  ees4-. r4 bes4-. r4 | % 8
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
  \mark \default ees4--\f g4-- bes4-- f4-- | % 17
  ees4-- bes4-- bes4-- f4-- | % 18
  d4-- d4-- f4-- ees4-- | % 19
  ees4-- bes4-- bes4-- f4-- | % 20
  ees4-- ees4-- g4-- f4-- | % 21
  aes4-- ees4-- ees4-- bes4-- | % 22
  f4-- aes4-- aes4-- g4-- | % 23
  bes4-- f4-- f4-- bes4-- | % 24
  \break
  \mark \default ees1-- | % 25
  ees1-- | % 26
  f1-- | % 27
  bes1-- | % 28
  ees1--\> | % 29
  f1-- | % 30
  d1--^\markup { \italic "rit." } | % 31
  ees1--\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Euph." } { \clef "bass" \time 4/4 \key ees \major \mark \default r4 bes,4-.\mp r4 bes,4-. | % 1
  r4 bes,4-. r4 bes,4-. | % 2
  r4 bes,4-. r4 bes,4-. | % 3
  r4 bes,4-. r4 bes,4-. | % 4
  r4 bes,4-. r4 bes,4-. | % 5
  r4 bes,4-. r4 bes,4-. | % 6
  r4 bes,4-. r4 bes,4-. | % 7
  r4 bes,4-. r4 bes,4-. | % 8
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
  \mark \default ees2--\f ees2-- | % 17
  g4 g4 bes2-- | % 18
  f2-- f4 f4 | % 19
  ees4 ees4 g4 g4 | % 20
  g1-- | % 21
  ees4 ees4 ees4 ees4 | % 22
  aes4 aes4 aes2-- | % 23
  f2-- f4 f4 | % 24
  \break
  \mark \default r4 g,2-- g,4-- | % 25
  r4 g,2-- g,4-- | % 26
  r4 aes,2-- aes,4-- | % 27
  r4 bes,2-- bes,4-- | % 28
  r4 c2--\> c4-- | % 29
  r4 c2-- c4-- | % 30
  r4 bes,2--^\markup { \italic "rit." } bes,4-- | % 31
  r4 bes,2--\!\mp bes,4-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Euph. TC" } { \clef "bass" \time 4/4 \key ees \major \mark \default r4 bes,4-.\mp r4 bes,4-. | % 1
  r4 bes,4-. r4 bes,4-. | % 2
  r4 bes,4-. r4 bes,4-. | % 3
  r4 bes,4-. r4 bes,4-. | % 4
  r4 bes,4-. r4 bes,4-. | % 5
  r4 bes,4-. r4 bes,4-. | % 6
  r4 bes,4-. r4 bes,4-. | % 7
  r4 bes,4-. r4 bes,4-. | % 8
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
  \mark \default ees2--\f ees2-- | % 17
  g4 g4 bes2-- | % 18
  f2-- f4 f4 | % 19
  ees4 ees4 g4 g4 | % 20
  g1-- | % 21
  ees4 ees4 ees4 ees4 | % 22
  aes4 aes4 aes2-- | % 23
  f2-- f4 f4 | % 24
  \break
  \mark \default r4 g,2-- g,4-- | % 25
  r4 g,2-- g,4-- | % 26
  r4 aes,2-- aes,4-- | % 27
  r4 bes,2-- bes,4-- | % 28
  r4 c2--\> c4-- | % 29
  r4 c2-- c4-- | % 30
  r4 bes,2--^\markup { \italic "rit." } bes,4-- | % 31
  r4 bes,2--\!\mp bes,4-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tuba" } { \clef "bass" \time 4/4 \key ees \major \mark \default ees,4-.\mp r4 bes,4-. r4 | % 1
  ees,4-. r4 bes,4-. r4 | % 2
  d,4-. r4 f,4-. r4 | % 3
  ees,4-. r4 bes,4-. r4 | % 4
  ees,4-. r4 bes,4-. r4 | % 5
  ees,4-. r4 bes,4-. r4 | % 6
  d,4-. r4 f,4-. r4 | % 7
  ees,4-. r4 bes,4-. r4 | % 8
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
  \mark \default ees,4--\f g,4-- bes,4-- f,4-- | % 17
  ees,4-- bes,4-- bes,4-- f,4-- | % 18
  d,4-- d,4-- f,4-- ees,4-- | % 19
  ees,4-- bes,4-- bes,4-- f,4-- | % 20
  ees,4-- ees,4-- g,4-- f,4-- | % 21
  aes,4-- ees,4-- ees,4-- bes,4-- | % 22
  f,4-- aes,4-- aes,4-- g,4-- | % 23
  bes,4-- f,4-- f,4-- bes,4-- | % 24
  \break
  \mark \default ees,1-- | % 25
  ees,1-- | % 26
  f,1-- | % 27
  bes,1-- | % 28
  ees,1--\> | % 29
  f,1-- | % 30
  d,1--^\markup { \italic "rit." } | % 31
  ees,1--\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bass" } { \clef "bass" \time 4/4 \key ees \major \mark \default ees,4-.\mp r4 bes,4-. r4 | % 1
  ees,4-. r4 bes,4-. r4 | % 2
  d,4-. r4 f,4-. r4 | % 3
  ees,4-. r4 bes,4-. r4 | % 4
  ees,4-. r4 bes,4-. r4 | % 5
  ees,4-. r4 bes,4-. r4 | % 6
  d,4-. r4 f,4-. r4 | % 7
  ees,4-. r4 bes,4-. r4 | % 8
  \break
  \mark \default ees,2-- g,2-- | % 9
  g,2-- d,2-- | % 10
  f,2-- aes,2-- | % 11
  f,2-- aes,2-- | % 12
  ees,2--\< g,2-- | % 13
  aes,2-- ees,2-- | % 14
  ees,2-- bes,2-- | % 15
  bes,2--\! f,2-- | % 16
  \break
  \mark \default ees,4--\f g,4-- bes,4-- f,4-- | % 17
  ees,4-- bes,4-- bes,4-- f,4-- | % 18
  d,4-- d,4-- f,4-- ees,4-- | % 19
  ees,4-- bes,4-- bes,4-- f,4-- | % 20
  ees,4-- ees,4-- g,4-- f,4-- | % 21
  aes,4-- ees,4-- ees,4-- bes,4-- | % 22
  f,4-- aes,4-- aes,4-- g,4-- | % 23
  bes,4-- f,4-- f,4-- bes,4-- | % 24
  \break
  \mark \default ees,1-- | % 25
  ees,1-- | % 26
  f,1-- | % 27
  bes,1-- | % 28
  ees,1--\> | % 29
  f,1-- | % 30
  d,1--^\markup { \italic "rit." } | % 31
  ees,1--\!\mp | % 32
 \bar "|." } >>
\new StaffGroup << \new Staff \with { instrumentName = "Timp." } { \clef "bass" \time 4/4 \mark \default ees1--\mp | % 1
  R1*4/4 | % 2
  bes,1-- | % 3
  R1*4/4 | % 4
  ees1-- | % 5
  R1*4/4 | % 6
  bes,1-- | % 7
  ees1-- | % 8
  \break
  \mark \default ees1-- | % 9
  R1*4/4 | % 10
  ees1-- | % 11
  R1*4/4 | % 12
  ees1--\< | % 13
  R1*4/4 | % 14
  ees1-- | % 15
  bes,1--\! | % 16
  \break
  \mark \default ees1--\f | % 17
  R1*4/4 | % 18
  bes,1-- | % 19
  R1*4/4 | % 20
  ees1-- | % 21
  R1*4/4 | % 22
  ees1-- | % 23
  bes,1-- | % 24
  \break
  \mark \default ees1-- | % 25
  R1*4/4 | % 26
  ees1-- | % 27
  R1*4/4 | % 28
  ees1--\> | % 29
  R1*4/4 | % 30
  bes,1--^\markup { \italic "rit." } | % 31
  ees1--\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Mal." } { \clef "treble" \time 4/4 \key ees \major \mark \default r4 ees''4-.\mp r4 g''4-. | % 1
  r4 g''4-. r4 ees''4-. | % 2
  r4 f''4-. r4 bes'4-. | % 3
  r4 g''4-. r4 ees''4-. | % 4
  r4 ees''4-. r4 g''4-. | % 5
  r4 g''4-. r4 ees''4-. | % 6
  r4 f''4-. r4 bes'4-. | % 7
  r4 g''4-. r4 ees''4-. | % 8
  \break
  \mark \default g''4-. ees''2-- g'4-. | % 9
  g''4-. d''2-- g'4-. | % 10
  aes''4-. f''2-- aes'4-. | % 11
  aes''4-. f''2-- aes'4-. | % 12
  g''4-.\< ees''2-- g'4-. | % 13
  aes''4-. ees''2-- aes'4-. | % 14
  g''4-. ees''2-- g'4-. | % 15
  bes'4-.\! f''2-- d''4-. | % 16
  \break
  \mark \default g'4--\f bes'4-- ees''4-- g''4-- | % 17
  g''4-- ees''4-- bes'4-- g'4-- | % 18
  bes'4-- d''4-- f''4-- bes'4-- | % 19
  g''4-- ees''4-- bes'4-- g'4-- | % 20
  g'4-- c''4-- ees''4-- g''4-- | % 21
  aes''4-- ees''4-- c''4-- aes'4-- | % 22
  aes'4-- c''4-- f''4-- aes''4-- | % 23
  bes'4-- f''4-- d''4-- bes'4-- | % 24
  \break
  \mark \default g''2-- ees''2-- | % 25
  g''2-- g'2-- | % 26
  aes''2-- f''2-- | % 27
  bes'2-- d''2-- | % 28
  g''2--\> ees''2-- | % 29
  aes''2-- aes'2-- | % 30
  bes'2--^\markup { \italic "rit." } f''2-- | % 31
  g''2--\!\mp g'2-- | % 32
 \bar "|." }
\new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = "S.D./B.D./Aux" } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\f sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4 r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8 sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4 r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >> >> >> } }

\bookpart { \header { title = "No. 6"  footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \header { piece = "No. 6" opus = "Aim each short note at the long note it leads to, and let the long note sing. The music grows to its loudest point in the third phrase and then settles into the ending: pace your volume." } << \new StaffGroup << \new Staff \with { instrumentName = "Fl. 1" } { \clef "treble" \time 4/4 \key f \major \tempo "Andante" 4 = 76 \mark \default c''2--\mp c''2-- | % 1
  c''2-- c''2-- | % 2
  c''2-- c''2-- | % 3
  c''2-- c''2-- | % 4
  c''2-- c''2-- | % 5
  c''2-- c''2-- | % 6
  c''2-- c''2-- | % 7
  c''2-- c''2-- | % 8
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
  \mark \default a'4\f g'4 f'4 f'4 | % 17
  a'1 | % 18
  c''4 bes'4 a'4 a'4 | % 19
  c''1 | % 20
  d''4 c''4 bes'4 bes'4 | % 21
  d''1 | % 22
  d'4 f'4 g'4 bes'4 | % 23
  c''1 | % 24
  \break
  \mark \default r4 c''4-. r4 c''4-. | % 25
  r4 d''4-. r4 d''4-. | % 26
  r4 d''4-. r4 d''4-. | % 27
  r4 c''4-. r4 c''4-. | % 28
  r4 d''4-.\> r4 d''4-. | % 29
  r4 d''4-. r4 d''4-. | % 30
  r4 c''4-.^\markup { \italic "rit." } r4 c''4-. | % 31
  r4 c''4-.\!\mp r4 c''4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Fl. 2" } { \clef "treble" \time 4/4 \key f \major \mark \default a'4\mp g'4 f'4 f'4 | % 1
  a'1 | % 2
  c''4 bes'4 a'4 a'4 | % 3
  c''1 | % 4
  a'2 f'4 f'4 | % 5
  a'1 | % 6
  c''4 bes'4 a'4 g'4 | % 7
  f'1 | % 8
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
  \mark \default f''4--\f f''2-- f''4-- | % 17
  f''4-- f''2-- f''4-- | % 18
  f''4-- f''2-- f''4-- | % 19
  f''4-- f''2-- f''4-- | % 20
  f''4-- f''2-- f''4-- | % 21
  f''4-- f''2-- f''4-- | % 22
  g''4-- g''2-- g''4-- | % 23
  g''4-- g''2-- g''4-- | % 24
  \break
  \mark \default a'2 g'2 | % 25
  f'2 f'2 | % 26
  g'2 f'2 | % 27
  e'2 e'2 | % 28
  d'4\> f'4 a'4 c''4 | % 29
  bes'4 a'4 a'4 g'4 | % 30
  c''2^\markup { \italic "rit." } g'2 | % 31
  f'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Ob. 1" } { \clef "treble" \time 4/4 \key f \major \mark \default r4 a'2--\mp a'4-- | % 1
  r4 a'2-- a'4-- | % 2
  r4 a'2-- a'4-- | % 3
  r4 g'2-- g'4-- | % 4
  r4 f'2-- f'4-- | % 5
  r4 f'2-- f'4-- | % 6
  r4 g'2-- g'4-- | % 7
  r4 a'2-- a'4-- | % 8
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
  \mark \default f'4--\f f'2-- f'4-- | % 17
  f'4-- f'2-- f'4-- | % 18
  f'4-- f'2-- f'4-- | % 19
  f'4-- f'2-- f'4-- | % 20
  f'4-- f'2-- f'4-- | % 21
  f'4-- f'2-- f'4-- | % 22
  g'4-- g'2-- g'4-- | % 23
  g'4-- g'2-- g'4-- | % 24
  \break
  \mark \default r4 a'4-. r4 a'4-. | % 25
  r4 bes'4-. r4 bes'4-. | % 26
  r4 g'4-. r4 g'4-. | % 27
  r4 g'4-. r4 g'4-. | % 28
  r4 a'4-.\> r4 a'4-. | % 29
  r4 g'4-. r4 g'4-. | % 30
  r4 g'4-.^\markup { \italic "rit." } r4 g'4-. | % 31
  r4 a'4-.\!\mp r4 a'4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Ob. 2" } { \clef "treble" \time 4/4 \key f \major \mark \default c''2--\mp c''2-- | % 1
  c''2-- c''2-- | % 2
  c''2-- c''2-- | % 3
  c''2-- c''2-- | % 4
  c''2-- c''2-- | % 5
  c''2-- c''2-- | % 6
  c''2-- c''2-- | % 7
  c''2-- c''2-- | % 8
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
  \mark \default a'4--\f a'2-- a'4-- | % 17
  a'4-- a'2-- a'4-- | % 18
  a'4-- a'2-- a'4-- | % 19
  a'4-- a'2-- a'4-- | % 20
  bes'4-- bes'2-- bes'4-- | % 21
  bes'4-- bes'2-- bes'4-- | % 22
  bes'4-- bes'2-- bes'4-- | % 23
  c''4-- c''2-- c''4-- | % 24
  \break
  \mark \default r4 c'4-. r4 c'4-. | % 25
  r4 d'4-. r4 d'4-. | % 26
  r4 d'4-. r4 d'4-. | % 27
  r4 c'4-. r4 c'4-. | % 28
  r4 d'4-.\> r4 d'4-. | % 29
  r4 d'4-. r4 d'4-. | % 30
  r4 c'4-.^\markup { \italic "rit." } r4 c'4-. | % 31
  r4 c'4-.\!\mp r4 c'4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bsn. 1" } { \clef "bass" \time 4/4 \key f \major \mark \default r4 a2--\mp a4-- | % 1
  r4 a2-- a4-- | % 2
  r4 a2-- a4-- | % 3
  r4 g2-- g4-- | % 4
  r4 f2-- f4-- | % 5
  r4 f2-- f4-- | % 6
  r4 g2-- g4-- | % 7
  r4 a2-- a4-- | % 8
  \break
  \mark \default a1-- | % 9
  a1-- | % 10
  bes1-- | % 11
  c'1-- | % 12
  c'1--\< | % 13
  bes1-- | % 14
  bes1-- | % 15
  g1--\! | % 16
  \break
  \mark \default a4--\f a2-- a4-- | % 17
  a4-- a2-- a4-- | % 18
  a4-- a2-- a4-- | % 19
  a4-- a2-- a4-- | % 20
  bes4-- bes2-- bes4-- | % 21
  bes4-- bes2-- bes4-- | % 22
  bes4-- bes2-- bes4-- | % 23
  c'4-- c'2-- c'4-- | % 24
  \break
  \mark \default r4 a4-. r4 a4-. | % 25
  r4 bes4-. r4 bes4-. | % 26
  r4 g4-. r4 g4-. | % 27
  r4 g4-. r4 g4-. | % 28
  r4 a4-.\> r4 a4-. | % 29
  r4 g4-. r4 g4-. | % 30
  r4 g4-.^\markup { \italic "rit." } r4 g4-. | % 31
  r4 a4-.\!\mp r4 a4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bsn. 2" } { \clef "bass" \time 4/4 \key f \major \mark \default f,1--\mp | % 1
  f,1-- | % 2
  f,1-- | % 3
  e,1-- | % 4
  f,1-- | % 5
  f,1-- | % 6
  e,1-- | % 7
  f,1-- | % 8
  \break
  \mark \default f,4-- a,4-- a,4-- g,4-- | % 9
  d,4-- a,4-- a,4-- e,4-- | % 10
  g,4-- bes,4-- d,4-- a,4-- | % 11
  e,4-- g,4-- g,4-- f,4-- | % 12
  f,4--\< a,4-- a,4-- g,4-- | % 13
  g,4-- d,4-- d,4-- a,4-- | % 14
  g,4-- bes,4-- d,4-- a,4-- | % 15
  e,4--\! g,4-- g,4-- f,4-- | % 16
  \break
  \mark \default f,2--\f a,2-- | % 17
  f,2-- a,2-- | % 18
  f,2-- a,2-- | % 19
  f,2-- a,2-- | % 20
  bes,2-- f,2-- | % 21
  bes,2-- f,2-- | % 22
  g,2-- d,2-- | % 23
  e,2-- g,2-- | % 24
  \break
  \mark \default f,4-. r4 a,4-. r4 | % 25
  bes,4-. r4 f,4-. r4 | % 26
  bes,4-. r4 d,4-. r4 | % 27
  e,4-. r4 g,4-. r4 | % 28
  f,4-.\> r4 a,4-. r4 | % 29
  g,4-. r4 d,4-. r4 | % 30
  e,4-.^\markup { \italic "rit." } r4 g,4-. r4 | % 31
  f,4-.\!\mp r4 a,4-. r4 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 1" } { \clef "treble" \time 4/4 \key f \major \mark \default c''2--\mp c''2-- | % 1
  c''2-- c''2-- | % 2
  c''2-- c''2-- | % 3
  c''2-- c''2-- | % 4
  c''2-- c''2-- | % 5
  c''2-- c''2-- | % 6
  c''2-- c''2-- | % 7
  c''2-- c''2-- | % 8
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
  \mark \default a'4\f g'4 f'4 f'4 | % 17
  a'1 | % 18
  c''4 bes'4 a'4 a'4 | % 19
  c''1 | % 20
  d''4 c''4 bes'4 bes'4 | % 21
  d''1 | % 22
  d'4 f'4 g'4 bes'4 | % 23
  c''1 | % 24
  \break
  \mark \default r4 c''4-. r4 c''4-. | % 25
  r4 d''4-. r4 d''4-. | % 26
  r4 d''4-. r4 d''4-. | % 27
  r4 c''4-. r4 c''4-. | % 28
  r4 d''4-.\> r4 d''4-. | % 29
  r4 d''4-. r4 d''4-. | % 30
  r4 c''4-.^\markup { \italic "rit." } r4 c''4-. | % 31
  r4 c''4-.\!\mp r4 c''4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 2" } { \clef "treble" \time 4/4 \key f \major \mark \default r4 a'2--\mp a'4-- | % 1
  r4 a'2-- a'4-- | % 2
  r4 a'2-- a'4-- | % 3
  r4 g'2-- g'4-- | % 4
  r4 f'2-- f'4-- | % 5
  r4 f'2-- f'4-- | % 6
  r4 g'2-- g'4-- | % 7
  r4 a'2-- a'4-- | % 8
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
  \mark \default f'4--\f f'2-- f'4-- | % 17
  f'4-- f'2-- f'4-- | % 18
  f'4-- f'2-- f'4-- | % 19
  f'4-- f'2-- f'4-- | % 20
  f'4-- f'2-- f'4-- | % 21
  f'4-- f'2-- f'4-- | % 22
  g'4-- g'2-- g'4-- | % 23
  g'4-- g'2-- g'4-- | % 24
  \break
  \mark \default r4 a'4-. r4 a'4-. | % 25
  r4 bes'4-. r4 bes'4-. | % 26
  r4 g'4-. r4 g'4-. | % 27
  r4 g'4-. r4 g'4-. | % 28
  r4 a'4-.\> r4 a'4-. | % 29
  r4 g'4-. r4 g'4-. | % 30
  r4 g'4-.^\markup { \italic "rit." } r4 g'4-. | % 31
  r4 a'4-.\!\mp r4 a'4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 3" } { \clef "treble" \time 4/4 \key f \major \mark \default a4\mp g4 f4 f4 | % 1
  a1 | % 2
  c'4 bes4 a4 a4 | % 3
  c'1 | % 4
  a2 f4 f4 | % 5
  a1 | % 6
  c'4 bes4 a4 g4 | % 7
  f1 | % 8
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
  \mark \default a4--\f a2-- a4-- | % 17
  a4-- a2-- a4-- | % 18
  a4-- a2-- a4-- | % 19
  a4-- a2-- a4-- | % 20
  bes4-- bes2-- bes4-- | % 21
  bes4-- bes2-- bes4-- | % 22
  bes4-- bes2-- bes4-- | % 23
  c'4-- c'2-- c'4-- | % 24
  \break
  \mark \default a2 g2 | % 25
  f2 f2 | % 26
  g2 f2 | % 27
  e2 e2 | % 28
  d4\> f4 a4 c'4 | % 29
  bes4 a4 a4 g4 | % 30
  c'2^\markup { \italic "rit." } g2 | % 31
  f1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "B. Cl." } { \clef "bass" \time 4/4 \key f \major \mark \default r4 a2--\mp a4-- | % 1
  r4 a2-- a4-- | % 2
  r4 a2-- a4-- | % 3
  r4 g2-- g4-- | % 4
  r4 f2-- f4-- | % 5
  r4 f2-- f4-- | % 6
  r4 g2-- g4-- | % 7
  r4 a2-- a4-- | % 8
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
  \mark \default a,4--\f a,2-- a,4-- | % 17
  a,4-- a,2-- a,4-- | % 18
  a,4-- a,2-- a,4-- | % 19
  a,4-- a,2-- a,4-- | % 20
  bes,4-- bes,2-- bes,4-- | % 21
  bes,4-- bes,2-- bes,4-- | % 22
  bes,4-- bes,2-- bes,4-- | % 23
  c4-- c2-- c4-- | % 24
  \break
  \mark \default r4 a4-. r4 a4-. | % 25
  r4 bes4-. r4 bes4-. | % 26
  r4 g4-. r4 g4-. | % 27
  r4 g4-. r4 g4-. | % 28
  r4 a4-.\> r4 a4-. | % 29
  r4 g4-. r4 g4-. | % 30
  r4 g4-.^\markup { \italic "rit." } r4 g4-. | % 31
  r4 a4-.\!\mp r4 a4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "A. Sx. 1" } { \clef "treble" \time 4/4 \key f \major \mark \default r4 a'2--\mp a'4-- | % 1
  r4 a'2-- a'4-- | % 2
  r4 a'2-- a'4-- | % 3
  r4 g'2-- g'4-- | % 4
  r4 f'2-- f'4-- | % 5
  r4 f'2-- f'4-- | % 6
  r4 g'2-- g'4-- | % 7
  r4 a'2-- a'4-- | % 8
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
  \mark \default f'2--\f a'2-- | % 17
  f'4 f'4 f'2-- | % 18
  a'2-- f'4 f'4 | % 19
  a'4 a'4 a'4 a'4 | % 20
  bes'1-- | % 21
  bes'4 bes'4 bes'4 bes'4 | % 22
  bes'4 g'4 bes'2-- | % 23
  e'2-- e'4 e'4 | % 24
  \break
  \mark \default r4 a'4-. r4 a'4-. | % 25
  r4 bes'4-. r4 bes'4-. | % 26
  r4 g'4-. r4 g'4-. | % 27
  r4 g'4-. r4 g'4-. | % 28
  r4 a'4-.\> r4 a'4-. | % 29
  r4 g'4-. r4 g'4-. | % 30
  r4 g'4-.^\markup { \italic "rit." } r4 g'4-. | % 31
  r4 a'4-.\!\mp r4 a'4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "A. Sx. 2" } { \clef "treble" \time 4/4 \key f \major \mark \default c'2--\mp c'2-- | % 1
  c'2-- c'2-- | % 2
  c'2-- c'2-- | % 3
  c'2-- c'2-- | % 4
  c'2-- c'2-- | % 5
  c'2-- c'2-- | % 6
  c'2-- c'2-- | % 7
  c'2-- c'2-- | % 8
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
  \mark \default a4--\f a2-- a4-- | % 17
  a4-- a2-- a4-- | % 18
  a4-- a2-- a4-- | % 19
  a4-- a2-- a4-- | % 20
  bes4-- bes2-- bes4-- | % 21
  bes4-- bes2-- bes4-- | % 22
  bes4-- bes2-- bes4-- | % 23
  c'4-- c'2-- c'4-- | % 24
  \break
  \mark \default r4 c'4-. r4 c'4-. | % 25
  r4 d'4-. r4 d'4-. | % 26
  r4 d'4-. r4 d'4-. | % 27
  r4 c'4-. r4 c'4-. | % 28
  r4 d'4-.\> r4 d'4-. | % 29
  r4 d'4-. r4 d'4-. | % 30
  r4 c'4-.^\markup { \italic "rit." } r4 c'4-. | % 31
  r4 c'4-.\!\mp r4 c'4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "T. Sx." } { \clef "treble_8" \time 4/4 \key f \major \mark \default r4 a2--\mp a4-- | % 1
  r4 a2-- a4-- | % 2
  r4 a2-- a4-- | % 3
  r4 g2-- g4-- | % 4
  r4 f2-- f4-- | % 5
  r4 f2-- f4-- | % 6
  r4 g2-- g4-- | % 7
  r4 a2-- a4-- | % 8
  \break
  \mark \default a1-- | % 9
  a1-- | % 10
  bes1-- | % 11
  c'1-- | % 12
  c'1--\< | % 13
  bes1-- | % 14
  bes1-- | % 15
  g1--\! | % 16
  \break
  \mark \default a4--\f a2-- a4-- | % 17
  a4-- a2-- a4-- | % 18
  a4-- a2-- a4-- | % 19
  a4-- a2-- a4-- | % 20
  bes4-- bes2-- bes4-- | % 21
  bes4-- bes2-- bes4-- | % 22
  bes4-- bes2-- bes4-- | % 23
  c'4-- c'2-- c'4-- | % 24
  \break
  \mark \default r4 a4-. r4 a4-. | % 25
  r4 bes4-. r4 bes4-. | % 26
  r4 g4-. r4 g4-. | % 27
  r4 g4-. r4 g4-. | % 28
  r4 a4-.\> r4 a4-. | % 29
  r4 g4-. r4 g4-. | % 30
  r4 g4-.^\markup { \italic "rit." } r4 g4-. | % 31
  r4 a4-.\!\mp r4 a4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "B. Sx." } { \clef "bass" \time 4/4 \key f \major \mark \default f,1--\mp | % 1
  f,1-- | % 2
  f,1-- | % 3
  e,1-- | % 4
  f,1-- | % 5
  f,1-- | % 6
  e,1-- | % 7
  f,1-- | % 8
  \break
  \mark \default f,4-- a,4-- a,4-- g,4-- | % 9
  d,4-- a,4-- a,4-- e,4-- | % 10
  g,4-- bes,4-- d,4-- a,4-- | % 11
  e,4-- g,4-- g,4-- f,4-- | % 12
  f,4--\< a,4-- a,4-- g,4-- | % 13
  g,4-- d,4-- d,4-- a,4-- | % 14
  g,4-- bes,4-- d,4-- a,4-- | % 15
  e,4--\! g,4-- g,4-- f,4-- | % 16
  \break
  \mark \default f,2--\f a,2-- | % 17
  f,2-- a,2-- | % 18
  f,2-- a,2-- | % 19
  f,2-- a,2-- | % 20
  bes,2-- f,2-- | % 21
  bes,2-- f,2-- | % 22
  g,2-- d,2-- | % 23
  e,2-- g,2-- | % 24
  \break
  \mark \default f,4-. r4 a,4-. r4 | % 25
  bes,4-. r4 f,4-. r4 | % 26
  bes,4-. r4 d,4-. r4 | % 27
  e,4-. r4 g,4-. r4 | % 28
  f,4-.\> r4 a,4-. r4 | % 29
  g,4-. r4 d,4-. r4 | % 30
  e,4-.^\markup { \italic "rit." } r4 g,4-. r4 | % 31
  f,4-.\!\mp r4 a,4-. r4 | % 32
 \bar "|." } >>
\new StaffGroup << \new Staff \with { instrumentName = "Tpt. 1" } { \clef "treble" \time 4/4 \key f \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default a'4\mp bes'4 c''4 c''4 | % 9
  a'1 | % 10
  g'4 a'4 bes'4 bes'4 | % 11
  g'1 | % 12
  a'4\< g'4 f'4 f'4 | % 13
  bes'4 a'4 g'4 g'4 | % 14
  d'4 f'4 g'4 bes'4 | % 15
  g'1\! | % 16
  \break
  \mark \default a'4\f g'4 f'4 f'4 | % 17
  a'1 | % 18
  c''4 bes'4 a'4 a'4 | % 19
  c''1 | % 20
  d''4 c''4 bes'4 bes'4 | % 21
  d''1 | % 22
  d'4 f'4 g'4 bes'4 | % 23
  c''1 | % 24
  \break
  \mark \default r4 c''4-. r4 c''4-. | % 25
  r4 d''4-. r4 d''4-. | % 26
  r4 d''4-. r4 d''4-. | % 27
  r4 c''4-. r4 c''4-. | % 28
  r4 d''4-.\> r4 d''4-. | % 29
  r4 d''4-. r4 d''4-. | % 30
  r4 c''4-.^\markup { \italic "rit." } r4 c''4-. | % 31
  r4 c''4-.\!\mp r4 c''4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tpt. 2" } { \clef "treble" \time 4/4 \key f \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default f'1--\mp | % 9
  f'1-- | % 10
  g'1-- | % 11
  g'1-- | % 12
  f'1--\< | % 13
  d'1-- | % 14
  d'1-- | % 15
  c'1--\! | % 16
  \break
  \mark \default f'4--\f f'2-- f'4-- | % 17
  f'4-- f'2-- f'4-- | % 18
  f'4-- f'2-- f'4-- | % 19
  f'4-- f'2-- f'4-- | % 20
  f'4-- f'2-- f'4-- | % 21
  f'4-- f'2-- f'4-- | % 22
  g'4-- g'2-- g'4-- | % 23
  g'4-- g'2-- g'4-- | % 24
  \break
  \mark \default r4 a'4-. r4 a'4-. | % 25
  r4 bes'4-. r4 bes'4-. | % 26
  r4 g'4-. r4 g'4-. | % 27
  r4 g'4-. r4 g'4-. | % 28
  r4 a'4-.\> r4 a'4-. | % 29
  r4 g'4-. r4 g'4-. | % 30
  r4 g'4-.^\markup { \italic "rit." } r4 g'4-. | % 31
  r4 a'4-.\!\mp r4 a'4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tpt. 3" } { \clef "treble" \time 4/4 \key f \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default a'1--\mp | % 9
  a'1-- | % 10
  bes'1-- | % 11
  c''1-- | % 12
  c''1--\< | % 13
  bes'1-- | % 14
  bes'1-- | % 15
  g'1--\! | % 16
  \break
  \mark \default a'4--\f a'2-- a'4-- | % 17
  a'4-- a'2-- a'4-- | % 18
  a'4-- a'2-- a'4-- | % 19
  a'4-- a'2-- a'4-- | % 20
  bes'4-- bes'2-- bes'4-- | % 21
  bes'4-- bes'2-- bes'4-- | % 22
  bes'4-- bes'2-- bes'4-- | % 23
  c''4-- c''2-- c''4-- | % 24
  \break
  \mark \default a'2 g'2 | % 25
  f'2 f'2 | % 26
  g'2 f'2 | % 27
  e'2 e'2 | % 28
  d'4\> f'4 a'4 c''4 | % 29
  bes'4 a'4 a'4 g'4 | % 30
  c''2^\markup { \italic "rit." } g'2 | % 31
  f'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Hn. 1" } { \clef "treble" \time 4/4 \key f \major \mark \default r4 a2--\mp a4-- | % 1
  r4 a2-- a4-- | % 2
  r4 a2-- a4-- | % 3
  r4 g2-- g4-- | % 4
  r4 f2-- f4-- | % 5
  r4 f2-- f4-- | % 6
  r4 g2-- g4-- | % 7
  r4 a2-- a4-- | % 8
  \break
  \mark \default f'1-- | % 9
  f'1-- | % 10
  g'1-- | % 11
  g'1-- | % 12
  f'1--\< | % 13
  d'1-- | % 14
  d'1-- | % 15
  c'1--\! | % 16
  \break
  \mark \default f'4--\f f'2-- f'4-- | % 17
  f'4-- f'2-- f'4-- | % 18
  f'4-- f'2-- f'4-- | % 19
  f'4-- f'2-- f'4-- | % 20
  f'4-- f'2-- f'4-- | % 21
  f'4-- f'2-- f'4-- | % 22
  g'4-- g'2-- g'4-- | % 23
  g'4-- g'2-- g'4-- | % 24
  \break
  \mark \default r4 a4-. r4 a4-. | % 25
  r4 bes4-. r4 bes4-. | % 26
  r4 g4-. r4 g4-. | % 27
  r4 g4-. r4 g4-. | % 28
  r4 a4-.\> r4 a4-. | % 29
  r4 g4-. r4 g4-. | % 30
  r4 g4-.^\markup { \italic "rit." } r4 g4-. | % 31
  r4 a4-.\!\mp r4 a4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Hn. 2" } { \clef "treble" \time 4/4 \key f \major \mark \default c'2--\mp c'2-- | % 1
  c'2-- c'2-- | % 2
  c'2-- c'2-- | % 3
  c'2-- c'2-- | % 4
  c'2-- c'2-- | % 5
  c'2-- c'2-- | % 6
  c'2-- c'2-- | % 7
  c'2-- c'2-- | % 8
  \break
  \mark \default a1-- | % 9
  a1-- | % 10
  bes1-- | % 11
  c'1-- | % 12
  c'1--\< | % 13
  bes1-- | % 14
  bes1-- | % 15
  g1--\! | % 16
  \break
  \mark \default a4--\f a2-- a4-- | % 17
  a4-- a2-- a4-- | % 18
  a4-- a2-- a4-- | % 19
  a4-- a2-- a4-- | % 20
  bes4-- bes2-- bes4-- | % 21
  bes4-- bes2-- bes4-- | % 22
  bes4-- bes2-- bes4-- | % 23
  c'4-- c'2-- c'4-- | % 24
  \break
  \mark \default r4 c'4-. r4 c'4-. | % 25
  r4 d'4-. r4 d'4-. | % 26
  r4 d'4-. r4 d'4-. | % 27
  r4 c'4-. r4 c'4-. | % 28
  r4 d'4-.\> r4 d'4-. | % 29
  r4 d'4-. r4 d'4-. | % 30
  r4 c'4-.^\markup { \italic "rit." } r4 c'4-. | % 31
  r4 c'4-.\!\mp r4 c'4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 1" } { \clef "bass" \time 4/4 \key f \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default f2--\mp a2-- | % 9
  f4 f4 f2-- | % 10
  bes2-- g4 g4 | % 11
  e4 e4 e4 e4 | % 12
  f1--\< | % 13
  g2-- bes4 bes4 | % 14
  bes4 g4 bes2-- | % 15
  e2--\! e4 e4 | % 16
  \break
  \mark \default f2--\f a2-- | % 17
  f4 f4 f2-- | % 18
  a2-- f4 f4 | % 19
  a4 a4 a4 a4 | % 20
  bes1-- | % 21
  bes4 bes4 bes4 bes4 | % 22
  bes4 g4 bes2-- | % 23
  e2-- e4 e4 | % 24
  \break
  \mark \default r4 c4-. r4 c4-. | % 25
  r4 d4-. r4 d4-. | % 26
  r4 d4-. r4 d4-. | % 27
  r4 c4-. r4 c4-. | % 28
  r4 d4-.\> r4 d4-. | % 29
  r4 d4-. r4 d4-. | % 30
  r4 c4-.^\markup { \italic "rit." } r4 c4-. | % 31
  r4 c4-.\!\mp r4 c4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 2" } { \clef "bass" \time 4/4 \key f \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default a,1--\mp | % 9
  a,1-- | % 10
  bes,1-- | % 11
  c1-- | % 12
  c1--\< | % 13
  bes,1-- | % 14
  bes,1-- | % 15
  g,1--\! | % 16
  \break
  \mark \default a,4--\f a,2-- a,4-- | % 17
  a,4-- a,2-- a,4-- | % 18
  a,4-- a,2-- a,4-- | % 19
  a,4-- a,2-- a,4-- | % 20
  bes,4-- bes,2-- bes,4-- | % 21
  bes,4-- bes,2-- bes,4-- | % 22
  bes,4-- bes,2-- bes,4-- | % 23
  c4-- c2-- c4-- | % 24
  \break
  \mark \default r4 a4-. r4 a4-. | % 25
  r4 bes4-. r4 bes4-. | % 26
  r4 g4-. r4 g4-. | % 27
  r4 g4-. r4 g4-. | % 28
  r4 a4-.\> r4 a4-. | % 29
  r4 g4-. r4 g4-. | % 30
  r4 g4-.^\markup { \italic "rit." } r4 g4-. | % 31
  r4 a4-.\!\mp r4 a4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 3" } { \clef "bass" \time 4/4 \key f \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default f4--\mp a4-- a4-- g4-- | % 9
  d4-- a4-- a4-- e4-- | % 10
  g4-- bes4-- d4-- a4-- | % 11
  e4-- g4-- g4-- f4-- | % 12
  f4--\< a4-- a4-- g4-- | % 13
  g4-- d4-- d4-- a4-- | % 14
  g4-- bes4-- d4-- a4-- | % 15
  e4--\! g4-- g4-- f4-- | % 16
  \break
  \mark \default f2--\f a2-- | % 17
  f2-- a2-- | % 18
  f2-- a2-- | % 19
  f2-- a2-- | % 20
  bes2-- f2-- | % 21
  bes2-- f2-- | % 22
  g2-- d2-- | % 23
  e2-- g2-- | % 24
  \break
  \mark \default f4-. r4 a4-. r4 | % 25
  bes4-. r4 f4-. r4 | % 26
  bes4-. r4 d4-. r4 | % 27
  e4-. r4 g4-. r4 | % 28
  f4-.\> r4 a4-. r4 | % 29
  g4-. r4 d4-. r4 | % 30
  e4-.^\markup { \italic "rit." } r4 g4-. r4 | % 31
  f4-.\!\mp r4 a4-. r4 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Euph." } { \clef "bass" \time 4/4 \key f \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default f2--\mp a2-- | % 9
  f4 f4 f2-- | % 10
  bes2-- g4 g4 | % 11
  e4 e4 e4 e4 | % 12
  f1--\< | % 13
  g2-- bes4 bes4 | % 14
  bes4 g4 bes2-- | % 15
  e2--\! e4 e4 | % 16
  \break
  \mark \default f2--\f a2-- | % 17
  f4 f4 f2-- | % 18
  a2-- f4 f4 | % 19
  a4 a4 a4 a4 | % 20
  bes1-- | % 21
  bes4 bes4 bes4 bes4 | % 22
  bes4 g4 bes2-- | % 23
  e2-- e4 e4 | % 24
  \break
  \mark \default r4 a4-. r4 a4-. | % 25
  r4 bes4-. r4 bes4-. | % 26
  r4 g4-. r4 g4-. | % 27
  r4 g4-. r4 g4-. | % 28
  r4 a4-.\> r4 a4-. | % 29
  r4 g4-. r4 g4-. | % 30
  r4 g4-.^\markup { \italic "rit." } r4 g4-. | % 31
  r4 a4-.\!\mp r4 a4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Euph. TC" } { \clef "bass" \time 4/4 \key f \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default f2--\mp a2-- | % 9
  f4 f4 f2-- | % 10
  bes2-- g4 g4 | % 11
  e4 e4 e4 e4 | % 12
  f1--\< | % 13
  g2-- bes4 bes4 | % 14
  bes4 g4 bes2-- | % 15
  e2--\! e4 e4 | % 16
  \break
  \mark \default f2--\f a2-- | % 17
  f4 f4 f2-- | % 18
  a2-- f4 f4 | % 19
  a4 a4 a4 a4 | % 20
  bes1-- | % 21
  bes4 bes4 bes4 bes4 | % 22
  bes4 g4 bes2-- | % 23
  e2-- e4 e4 | % 24
  \break
  \mark \default r4 a4-. r4 a4-. | % 25
  r4 bes4-. r4 bes4-. | % 26
  r4 g4-. r4 g4-. | % 27
  r4 g4-. r4 g4-. | % 28
  r4 a4-.\> r4 a4-. | % 29
  r4 g4-. r4 g4-. | % 30
  r4 g4-.^\markup { \italic "rit." } r4 g4-. | % 31
  r4 a4-.\!\mp r4 a4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tuba" } { \clef "bass" \time 4/4 \key f \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default f,4--\mp a,4-- a,4-- g,4-- | % 9
  d,4-- a,4-- a,4-- e,4-- | % 10
  g,4-- bes,4-- d,4-- a,4-- | % 11
  e,4-- g,4-- g,4-- f,4-- | % 12
  f,4--\< a,4-- a,4-- g,4-- | % 13
  g,4-- d,4-- d,4-- a,4-- | % 14
  g,4-- bes,4-- d,4-- a,4-- | % 15
  e,4--\! g,4-- g,4-- f,4-- | % 16
  \break
  \mark \default f,2--\f a,2-- | % 17
  f,2-- a,2-- | % 18
  f,2-- a,2-- | % 19
  f,2-- a,2-- | % 20
  bes,2-- f,2-- | % 21
  bes,2-- f,2-- | % 22
  g,2-- d,2-- | % 23
  e,2-- g,2-- | % 24
  \break
  \mark \default f,4-. r4 a,4-. r4 | % 25
  bes,4-. r4 f,4-. r4 | % 26
  bes,4-. r4 d,4-. r4 | % 27
  e,4-. r4 g,4-. r4 | % 28
  f,4-.\> r4 a,4-. r4 | % 29
  g,4-. r4 d,4-. r4 | % 30
  e,4-.^\markup { \italic "rit." } r4 g,4-. r4 | % 31
  f,4-.\!\mp r4 a,4-. r4 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bass" } { \clef "bass" \time 4/4 \key f \major \mark \default f,1--\mp | % 1
  f,1-- | % 2
  f,1-- | % 3
  e,1-- | % 4
  f,1-- | % 5
  f,1-- | % 6
  e,1-- | % 7
  f,1-- | % 8
  \break
  \mark \default f,4-- a,4-- a,4-- g,4-- | % 9
  d,4-- a,4-- a,4-- e,4-- | % 10
  g,4-- bes,4-- d,4-- a,4-- | % 11
  e,4-- g,4-- g,4-- f,4-- | % 12
  f,4--\< a,4-- a,4-- g,4-- | % 13
  g,4-- d,4-- d,4-- a,4-- | % 14
  g,4-- bes,4-- d,4-- a,4-- | % 15
  e,4--\! g,4-- g,4-- f,4-- | % 16
  \break
  \mark \default f,2--\f a,2-- | % 17
  f,2-- a,2-- | % 18
  f,2-- a,2-- | % 19
  f,2-- a,2-- | % 20
  bes,2-- f,2-- | % 21
  bes,2-- f,2-- | % 22
  g,2-- d,2-- | % 23
  e,2-- g,2-- | % 24
  \break
  \mark \default f,4-. r4 a,4-. r4 | % 25
  bes,4-. r4 f,4-. r4 | % 26
  bes,4-. r4 d,4-. r4 | % 27
  e,4-. r4 g,4-. r4 | % 28
  f,4-.\> r4 a,4-. r4 | % 29
  g,4-. r4 d,4-. r4 | % 30
  e,4-.^\markup { \italic "rit." } r4 g,4-. r4 | % 31
  f,4-.\!\mp r4 a,4-. r4 | % 32
 \bar "|." } >>
\new StaffGroup << \new Staff \with { instrumentName = "Timp." } { \clef "bass" \time 4/4 \mark \default f,1--\mp | % 1
  R1*4/4 | % 2
  f,1-- | % 3
  R1*4/4 | % 4
  f,1-- | % 5
  R1*4/4 | % 6
  c1-- | % 7
  f,1-- | % 8
  \break
  \mark \default f,1-- | % 9
  R1*4/4 | % 10
  f,1-- | % 11
  R1*4/4 | % 12
  f,1--\< | % 13
  R1*4/4 | % 14
  f,1-- | % 15
  c1--\! | % 16
  \break
  \mark \default f,1--\f | % 17
  R1*4/4 | % 18
  f,1-- | % 19
  R1*4/4 | % 20
  f,1-- | % 21
  R1*4/4 | % 22
  f,1-- | % 23
  c1-- | % 24
  \break
  \mark \default f,1-- | % 25
  R1*4/4 | % 26
  f,1-- | % 27
  R1*4/4 | % 28
  f,1--\> | % 29
  R1*4/4 | % 30
  c1--^\markup { \italic "rit." } | % 31
  f,1--\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Mal." } { \clef "treble" \time 4/4 \key f \major \mark \default a''2--\mp f''2-- | % 1
  a''2-- a'2-- | % 2
  a''2-- f''2-- | % 3
  g''2-- g'2-- | % 4
  a''2-- f''2-- | % 5
  a''2-- a'2-- | % 6
  g''2-- e''2-- | % 7
  a''2-- a'2-- | % 8
  \break
  \mark \default a'4-- c''4-- f''4-- a''4-- | % 9
  a''4-- f''4-- d''4-- a'4-- | % 10
  g'4-- bes'4-- d''4-- g''4-- | % 11
  g''4-- e''4-- c''4-- g'4-- | % 12
  a'4--\< c''4-- f''4-- a''4-- | % 13
  g''4-- d''4-- bes'4-- g'4-- | % 14
  g'4-- bes'4-- d''4-- g''4-- | % 15
  g''4--\! e''4-- c''4-- g'4-- | % 16
  \break
  \mark \default a''4-.\f f''2-- a'4-. | % 17
  a''4-. f''2-- a'4-. | % 18
  a''4-. f''2-- a'4-. | % 19
  a''4-. f''2-- a'4-. | % 20
  bes'4-. f''2-- d''4-. | % 21
  bes'4-. f''2-- d''4-. | % 22
  g''4-. d''2-- g'4-. | % 23
  g''4-. e''2-- g'4-. | % 24
  \break
  \mark \default r4 f''4-. r4 a''4-. | % 25
  r4 bes'4-. r4 f''4-. | % 26
  r4 d''4-. r4 g''4-. | % 27
  r4 g''4-. r4 e''4-. | % 28
  r4 f''4-.\> r4 a''4-. | % 29
  r4 g''4-. r4 d''4-. | % 30
  r4 e''4-.^\markup { \italic "rit." } r4 g''4-. | % 31
  r4 a''4-.\!\mp r4 f''4-. | % 32
 \bar "|." }
\new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = "S.D./B.D./Aux" } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\f sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4 r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8 sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4 r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >> >> >> } }

\bookpart { \header { title = "No. 7"  footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \header { piece = "No. 7" opus = "Aim each short note at the long note it leads to, and let the long note sing. Notice how the tune turns upside down in the second phrase, then returns; keep your tone even through the change." } << \new StaffGroup << \new Staff \with { instrumentName = "Fl. 1" } { \clef "treble" \time 4/4 \key bes \major \tempo "Adagio" 4 = 66 \mark \default f'4\mp g'4 a'2 | % 1
  f'1 | % 2
  a'4 bes'4 c''2 | % 3
  a'1 | % 4
  f'2 a'2 | % 5
  f'1 | % 6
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
  f'1 | % 18
  a'4 bes'4 c''2 | % 19
  a'1 | % 20
  bes'4 c''4 d''2 | % 21
  bes'1 | % 22
  g'4 f'4 ees'2 | % 23
  f'1 | % 24
  \break
  \mark \default d''2 d''2 | % 25
  f''1 | % 26
  ees''2 ees''2 | % 27
  c''1 | % 28
  ees''4\> ees''4 ees''2 | % 29
  c''4 c''4 c''2 | % 30
  c''2^\markup { \italic "rit." } c''2 | % 31
  d''1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Fl. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default r4 d''4-.\mp r4 d''4-. | % 1
  r4 d''4-. r4 d''4-. | % 2
  r4 c''4-. r4 c''4-. | % 3
  r4 c''4-. r4 c''4-. | % 4
  r4 c''4-. r4 c''4-. | % 5
  r4 d''4-. r4 d''4-. | % 6
  r4 c''4-. r4 c''4-. | % 7
  r4 d''4-. r4 d''4-. | % 8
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
  \mark \default c''4--\f c''2-- c''4-- | % 17
  d''4-- d''2-- d''4-- | % 18
  c''4-- c''2-- c''4-- | % 19
  c''4-- c''2-- c''4-- | % 20
  d''4-- d''2-- d''4-- | % 21
  ees''4-- ees''2-- ees''4-- | % 22
  ees''4-- ees''2-- ees''4-- | % 23
  c''4-- c''2-- c''4-- | % 24
  \break
  \mark \default f'2 g'2 | % 25
  a'1 | % 26
  ees'2 f'2 | % 27
  g'1 | % 28
  g'4\> g'4 f'2 | % 29
  ees'4 g'4 c''2 | % 30
  f'2^\markup { \italic "rit." } c''2 | % 31
  bes'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Ob. 1" } { \clef "treble" \time 4/4 \key bes \major \mark \default r4 d''4-.\mp r4 d''4-. | % 1
  r4 d''4-. r4 d''4-. | % 2
  r4 c''4-. r4 c''4-. | % 3
  r4 c''4-. r4 c''4-. | % 4
  r4 c''4-. r4 c''4-. | % 5
  r4 d''4-. r4 d''4-. | % 6
  r4 c''4-. r4 c''4-. | % 7
  r4 d''4-. r4 d''4-. | % 8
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
  \mark \default c''4--\f c''2-- c''4-- | % 17
  d''4-- d''2-- d''4-- | % 18
  c''4-- c''2-- c''4-- | % 19
  c''4-- c''2-- c''4-- | % 20
  d''4-- d''2-- d''4-- | % 21
  ees''4-- ees''2-- ees''4-- | % 22
  ees''4-- ees''2-- ees''4-- | % 23
  c''4-- c''2-- c''4-- | % 24
  \break
  \mark \default f'2 f'2 | % 25
  f'1 | % 26
  g'2 g'2 | % 27
  g'1 | % 28
  g'4\> g'4 g'2 | % 29
  g'4 g'4 g'2 | % 30
  f'2^\markup { \italic "rit." } f'2 | % 31
  f'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Ob. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default r4 f'4-.\mp r4 f'4-. | % 1
  r4 f'4-. r4 f'4-. | % 2
  r4 f'4-. r4 f'4-. | % 3
  r4 f'4-. r4 f'4-. | % 4
  r4 f'4-. r4 f'4-. | % 5
  r4 f'4-. r4 f'4-. | % 6
  r4 f'4-. r4 f'4-. | % 7
  r4 f'4-. r4 f'4-. | % 8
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
  \mark \default a'4--\f a'2-- a'4-- | % 17
  f'4-- f'2-- f'4-- | % 18
  f'4-- f'2-- f'4-- | % 19
  f'4-- f'2-- f'4-- | % 20
  f'4-- f'2-- f'4-- | % 21
  g'4-- g'2-- g'4-- | % 22
  c''4-- c''2-- c''4-- | % 23
  a'4-- a'2-- a'4-- | % 24
  \break
  \mark \default d'2 d'2 | % 25
  f'1 | % 26
  ees'2 ees'2 | % 27
  c'1 | % 28
  ees'4\> ees'4 ees'2 | % 29
  c'4 c'4 c'2 | % 30
  c'2^\markup { \italic "rit." } c'2 | % 31
  d'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bsn. 1" } { \clef "bass" \time 4/4 \key bes \major \mark \default r4 f4-.\mp r4 f4-. | % 1
  r4 f4-. r4 f4-. | % 2
  r4 f4-. r4 f4-. | % 3
  r4 f4-. r4 f4-. | % 4
  r4 f4-. r4 f4-. | % 5
  r4 f4-. r4 f4-. | % 6
  r4 f4-. r4 f4-. | % 7
  r4 f4-. r4 f4-. | % 8
  \break
  \mark \default f1-- | % 9
  f1-- | % 10
  g1-- | % 11
  g1-- | % 12
  f1--\< | % 13
  bes1-- | % 14
  g1-- | % 15
  a1--\! | % 16
  \break
  \mark \default a4--\f a2-- a4-- | % 17
  f4-- f2-- f4-- | % 18
  f4-- f2-- f4-- | % 19
  f4-- f2-- f4-- | % 20
  f4-- f2-- f4-- | % 21
  g4-- g2-- g4-- | % 22
  c'4-- c'2-- c'4-- | % 23
  a4-- a2-- a4-- | % 24
  \break
  \mark \default f2 f2 | % 25
  f1 | % 26
  g2 g2 | % 27
  g1 | % 28
  g4\> g4 g2 | % 29
  g4 g4 g2 | % 30
  f2^\markup { \italic "rit." } f2 | % 31
  f1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bsn. 2" } { \clef "bass" \time 4/4 \key bes \major \mark \default bes,4-.\mp r4 f,4-. r4 | % 1
  bes,4-. r4 f,4-. r4 | % 2
  f,4-. r4 a,4-. r4 | % 3
  f,4-. r4 a,4-. r4 | % 4
  a,4-. r4 a,4-. r4 | % 5
  bes,4-. r4 f,4-. r4 | % 6
  a,4-. r4 a,4-. r4 | % 7
  bes,4-. r4 f,4-. r4 | % 8
  \break
  \mark \default bes,4-- d,4-- f,4-- bes,4-- | % 9
  bes,4-- f,4-- f,4-- bes,4-- | % 10
  ees,4-- ees,4-- g,4-- f,4-- | % 11
  ees,4-- g,4-- g,4-- f,4-- | % 12
  a,4--\< a,4-- a,4-- bes,4-- | % 13
  g,4-- d,4-- d,4-- a,4-- | % 14
  ees,4-- ees,4-- g,4-- f,4-- | % 15
  f,4--\! a,4-- a,4-- g,4-- | % 16
  \break
  \mark \default f,2--\f a,2-- | % 17
  bes,2-- f,2-- | % 18
  f,2-- a,2-- | % 19
  f,2-- a,2-- | % 20
  bes,2-- f,2-- | % 21
  ees,2-- bes,2-- | % 22
  ees,2-- g,2-- | % 23
  f,2-- a,2-- | % 24
  \break
  \mark \default bes,2 bes,2 | % 25
  d,1 | % 26
  ees,2 ees,2 | % 27
  ees,1 | % 28
  ees,4\> ees,4 ees,2 | % 29
  ees,4 ees,4 ees,2 | % 30
  a,2^\markup { \italic "rit." } a,2 | % 31
  bes,1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 1" } { \clef "treble" \time 4/4 \key bes \major \mark \default f'4\mp g'4 a'2 | % 1
  f'1 | % 2
  a'4 bes'4 c''2 | % 3
  a'1 | % 4
  f'2 a'2 | % 5
  f'1 | % 6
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
  f'1 | % 18
  a'4 bes'4 c''2 | % 19
  a'1 | % 20
  bes'4 c''4 d''2 | % 21
  bes'1 | % 22
  g'4 f'4 ees'2 | % 23
  f'1 | % 24
  \break
  \mark \default d''2 d''2 | % 25
  f''1 | % 26
  ees''2 ees''2 | % 27
  c''1 | % 28
  ees''4\> ees''4 ees''2 | % 29
  c''4 c''4 c''2 | % 30
  c''2^\markup { \italic "rit." } c''2 | % 31
  d''1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default r4 d''4-.\mp r4 d''4-. | % 1
  r4 d''4-. r4 d''4-. | % 2
  r4 c''4-. r4 c''4-. | % 3
  r4 c''4-. r4 c''4-. | % 4
  r4 c''4-. r4 c''4-. | % 5
  r4 d''4-. r4 d''4-. | % 6
  r4 c''4-. r4 c''4-. | % 7
  r4 d''4-. r4 d''4-. | % 8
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
  \mark \default c''4--\f c''2-- c''4-- | % 17
  d''4-- d''2-- d''4-- | % 18
  c''4-- c''2-- c''4-- | % 19
  c''4-- c''2-- c''4-- | % 20
  d''4-- d''2-- d''4-- | % 21
  ees''4-- ees''2-- ees''4-- | % 22
  ees''4-- ees''2-- ees''4-- | % 23
  c''4-- c''2-- c''4-- | % 24
  \break
  \mark \default f'2 f'2 | % 25
  f'1 | % 26
  g'2 g'2 | % 27
  g'1 | % 28
  g'4\> g'4 g'2 | % 29
  g'4 g'4 g'2 | % 30
  f'2^\markup { \italic "rit." } f'2 | % 31
  f'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 3" } { \clef "treble" \time 4/4 \key bes \major \mark \default r4 f'4-.\mp r4 f'4-. | % 1
  r4 f'4-. r4 f'4-. | % 2
  r4 f'4-. r4 f'4-. | % 3
  r4 f'4-. r4 f'4-. | % 4
  r4 f'4-. r4 f'4-. | % 5
  r4 f'4-. r4 f'4-. | % 6
  r4 f'4-. r4 f'4-. | % 7
  r4 f'4-. r4 f'4-. | % 8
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
  \mark \default a4--\f a2-- a4-- | % 17
  f4-- f2-- f4-- | % 18
  f4-- f2-- f4-- | % 19
  f4-- f2-- f4-- | % 20
  f4-- f2-- f4-- | % 21
  g4-- g2-- g4-- | % 22
  c'4-- c'2-- c'4-- | % 23
  a4-- a2-- a4-- | % 24
  \break
  \mark \default f2 g2 | % 25
  a1 | % 26
  ees2 f2 | % 27
  g1 | % 28
  g4\> g4 f2 | % 29
  ees4 g4 c'2 | % 30
  f2^\markup { \italic "rit." } c'2 | % 31
  bes1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "B. Cl." } { \clef "bass" \time 4/4 \key bes \major \mark \default r4 f4-.\mp r4 f4-. | % 1
  r4 f4-. r4 f4-. | % 2
  r4 f4-. r4 f4-. | % 3
  r4 f4-. r4 f4-. | % 4
  r4 f4-. r4 f4-. | % 5
  r4 f4-. r4 f4-. | % 6
  r4 f4-. r4 f4-. | % 7
  r4 f4-. r4 f4-. | % 8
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
  \mark \default a,4--\f a,2-- a,4-- | % 17
  f,4-- f,2-- f,4-- | % 18
  f,4-- f,2-- f,4-- | % 19
  f,4-- f,2-- f,4-- | % 20
  f,4-- f,2-- f,4-- | % 21
  g,4-- g,2-- g,4-- | % 22
  c4-- c2-- c4-- | % 23
  a,4-- a,2-- a,4-- | % 24
  \break
  \mark \default f2 f2 | % 25
  f1 | % 26
  g2 g2 | % 27
  g1 | % 28
  g4\> g4 g2 | % 29
  g4 g4 g2 | % 30
  f2^\markup { \italic "rit." } f2 | % 31
  f1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "A. Sx. 1" } { \clef "treble" \time 4/4 \key bes \major \mark \default r4 d'4-.\mp r4 d'4-. | % 1
  r4 d'4-. r4 d'4-. | % 2
  r4 c'4-. r4 c'4-. | % 3
  r4 c'4-. r4 c'4-. | % 4
  r4 c'4-. r4 c'4-. | % 5
  r4 d'4-. r4 d'4-. | % 6
  r4 c'4-. r4 c'4-. | % 7
  r4 d'4-. r4 d'4-. | % 8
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
  \mark \default a'2--\f f'2-- | % 17
  f'4 f'4 f'2-- | % 18
  f'2-- a'4 a'4 | % 19
  f'4 f'4 f'4 f'4 | % 20
  f'1-- | % 21
  g'4 g'4 g'4 g'4 | % 22
  ees'4 ees'4 g'2-- | % 23
  a'2-- a'4 a'4 | % 24
  \break
  \mark \default f'2 f'2 | % 25
  f'1 | % 26
  g'2 g'2 | % 27
  g'1 | % 28
  g'4\> g'4 g'2 | % 29
  g'4 g'4 g'2 | % 30
  f'2^\markup { \italic "rit." } f'2 | % 31
  f'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "A. Sx. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default r4 f'4-.\mp r4 f'4-. | % 1
  r4 f'4-. r4 f'4-. | % 2
  r4 f'4-. r4 f'4-. | % 3
  r4 f'4-. r4 f'4-. | % 4
  r4 f'4-. r4 f'4-. | % 5
  r4 f'4-. r4 f'4-. | % 6
  r4 f'4-. r4 f'4-. | % 7
  r4 f'4-. r4 f'4-. | % 8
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
  \mark \default a4--\f a2-- a4-- | % 17
  f4-- f2-- f4-- | % 18
  f4-- f2-- f4-- | % 19
  f4-- f2-- f4-- | % 20
  f4-- f2-- f4-- | % 21
  g4-- g2-- g4-- | % 22
  c'4-- c'2-- c'4-- | % 23
  a4-- a2-- a4-- | % 24
  \break
  \mark \default d'2 d'2 | % 25
  f'1 | % 26
  ees'2 ees'2 | % 27
  c'1 | % 28
  ees'4\> ees'4 ees'2 | % 29
  c'4 c'4 c'2 | % 30
  c'2^\markup { \italic "rit." } c'2 | % 31
  d'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "T. Sx." } { \clef "treble_8" \time 4/4 \key bes \major \mark \default r4 f4-.\mp r4 f4-. | % 1
  r4 f4-. r4 f4-. | % 2
  r4 f4-. r4 f4-. | % 3
  r4 f4-. r4 f4-. | % 4
  r4 f4-. r4 f4-. | % 5
  r4 f4-. r4 f4-. | % 6
  r4 f4-. r4 f4-. | % 7
  r4 f4-. r4 f4-. | % 8
  \break
  \mark \default f1-- | % 9
  f1-- | % 10
  g1-- | % 11
  g1-- | % 12
  f1--\< | % 13
  bes1-- | % 14
  g1-- | % 15
  a1--\! | % 16
  \break
  \mark \default a4--\f a2-- a4-- | % 17
  f4-- f2-- f4-- | % 18
  f4-- f2-- f4-- | % 19
  f4-- f2-- f4-- | % 20
  f4-- f2-- f4-- | % 21
  g4-- g2-- g4-- | % 22
  c'4-- c'2-- c'4-- | % 23
  a4-- a2-- a4-- | % 24
  \break
  \mark \default f2 f2 | % 25
  f1 | % 26
  g2 g2 | % 27
  g1 | % 28
  g4\> g4 g2 | % 29
  g4 g4 g2 | % 30
  f2^\markup { \italic "rit." } f2 | % 31
  f1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "B. Sx." } { \clef "bass" \time 4/4 \key bes \major \mark \default bes,4-.\mp r4 f,4-. r4 | % 1
  bes,4-. r4 f,4-. r4 | % 2
  f,4-. r4 a,4-. r4 | % 3
  f,4-. r4 a,4-. r4 | % 4
  a,4-. r4 a,4-. r4 | % 5
  bes,4-. r4 f,4-. r4 | % 6
  a,4-. r4 a,4-. r4 | % 7
  bes,4-. r4 f,4-. r4 | % 8
  \break
  \mark \default bes,4-- d,4-- f,4-- bes,4-- | % 9
  bes,4-- f,4-- f,4-- bes,4-- | % 10
  ees,4-- ees,4-- g,4-- f,4-- | % 11
  ees,4-- g,4-- g,4-- f,4-- | % 12
  a,4--\< a,4-- a,4-- bes,4-- | % 13
  g,4-- d,4-- d,4-- a,4-- | % 14
  ees,4-- ees,4-- g,4-- f,4-- | % 15
  f,4--\! a,4-- a,4-- g,4-- | % 16
  \break
  \mark \default f,2--\f a,2-- | % 17
  bes,2-- f,2-- | % 18
  f,2-- a,2-- | % 19
  f,2-- a,2-- | % 20
  bes,2-- f,2-- | % 21
  ees,2-- bes,2-- | % 22
  ees,2-- g,2-- | % 23
  f,2-- a,2-- | % 24
  \break
  \mark \default bes,2 bes,2 | % 25
  d,1 | % 26
  ees,2 ees,2 | % 27
  ees,1 | % 28
  ees,4\> ees,4 ees,2 | % 29
  ees,4 ees,4 ees,2 | % 30
  a,2^\markup { \italic "rit." } a,2 | % 31
  bes,1\!\mp | % 32
 \bar "|." } >>
\new StaffGroup << \new Staff \with { instrumentName = "Tpt. 1" } { \clef "treble" \time 4/4 \key bes \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default f'4\mp ees'4 d'2 | % 9
  f'1 | % 10
  ees'4 d'4 c'2 | % 11
  ees'1 | % 12
  f'4\< g'4 a'2 | % 13
  g'4 a'4 bes'2 | % 14
  g'4 f'4 ees'2 | % 15
  f'1\! | % 16
  \break
  \mark \default f'4\f g'4 a'2 | % 17
  f'1 | % 18
  a'4 bes'4 c''2 | % 19
  a'1 | % 20
  bes'4 c''4 d''2 | % 21
  bes'1 | % 22
  g'4 f'4 ees'2 | % 23
  f'1 | % 24
  \break
  \mark \default d'2 d'2 | % 25
  f'1 | % 26
  ees'2 ees'2 | % 27
  c'1 | % 28
  ees'4\> ees'4 ees'2 | % 29
  c'4 c'4 c'2 | % 30
  c'2^\markup { \italic "rit." } c'2 | % 31
  d'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tpt. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default d''1--\mp | % 9
  d''1-- | % 10
  c''1-- | % 11
  c''1-- | % 12
  c''1--\< | % 13
  d''1-- | % 14
  c''1-- | % 15
  c''1--\! | % 16
  \break
  \mark \default c''4--\f c''2-- c''4-- | % 17
  d''4-- d''2-- d''4-- | % 18
  c''4-- c''2-- c''4-- | % 19
  c''4-- c''2-- c''4-- | % 20
  d''4-- d''2-- d''4-- | % 21
  ees''4-- ees''2-- ees''4-- | % 22
  ees''4-- ees''2-- ees''4-- | % 23
  c''4-- c''2-- c''4-- | % 24
  \break
  \mark \default f'2 f'2 | % 25
  f'1 | % 26
  g'2 g'2 | % 27
  g'1 | % 28
  g'4\> g'4 g'2 | % 29
  g'4 g'4 g'2 | % 30
  f'2^\markup { \italic "rit." } f'2 | % 31
  f'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tpt. 3" } { \clef "treble" \time 4/4 \key bes \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default f'1--\mp | % 9
  f'1-- | % 10
  g'1-- | % 11
  g'1-- | % 12
  f'1--\< | % 13
  bes'1-- | % 14
  g'1-- | % 15
  a'1--\! | % 16
  \break
  \mark \default a'4--\f a'2-- a'4-- | % 17
  f'4-- f'2-- f'4-- | % 18
  f'4-- f'2-- f'4-- | % 19
  f'4-- f'2-- f'4-- | % 20
  f'4-- f'2-- f'4-- | % 21
  g'4-- g'2-- g'4-- | % 22
  c''4-- c''2-- c''4-- | % 23
  a'4-- a'2-- a'4-- | % 24
  \break
  \mark \default f'2 g'2 | % 25
  a'1 | % 26
  ees'2 f'2 | % 27
  g'1 | % 28
  g'4\> g'4 f'2 | % 29
  ees'4 g'4 c''2 | % 30
  f'2^\markup { \italic "rit." } c''2 | % 31
  bes'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Hn. 1" } { \clef "treble" \time 4/4 \key bes \major \mark \default r4 d'4-.\mp r4 d'4-. | % 1
  r4 d'4-. r4 d'4-. | % 2
  r4 c'4-. r4 c'4-. | % 3
  r4 c'4-. r4 c'4-. | % 4
  r4 c'4-. r4 c'4-. | % 5
  r4 d'4-. r4 d'4-. | % 6
  r4 c'4-. r4 c'4-. | % 7
  r4 d'4-. r4 d'4-. | % 8
  \break
  \mark \default d'1-- | % 9
  d'1-- | % 10
  c'1-- | % 11
  c'1-- | % 12
  c'1--\< | % 13
  d'1-- | % 14
  c'1-- | % 15
  c'1--\! | % 16
  \break
  \mark \default c'4--\f c'2-- c'4-- | % 17
  d'4-- d'2-- d'4-- | % 18
  c'4-- c'2-- c'4-- | % 19
  c'4-- c'2-- c'4-- | % 20
  d'4-- d'2-- d'4-- | % 21
  ees'4-- ees'2-- ees'4-- | % 22
  ees'4-- ees'2-- ees'4-- | % 23
  c'4-- c'2-- c'4-- | % 24
  \break
  \mark \default f'2 f'2 | % 25
  f'1 | % 26
  g'2 g'2 | % 27
  g'1 | % 28
  g'4\> g'4 g'2 | % 29
  g'4 g'4 g'2 | % 30
  f'2^\markup { \italic "rit." } f'2 | % 31
  f'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Hn. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default r4 f4-.\mp r4 f4-. | % 1
  r4 f4-. r4 f4-. | % 2
  r4 f4-. r4 f4-. | % 3
  r4 f4-. r4 f4-. | % 4
  r4 f4-. r4 f4-. | % 5
  r4 f4-. r4 f4-. | % 6
  r4 f4-. r4 f4-. | % 7
  r4 f4-. r4 f4-. | % 8
  \break
  \mark \default f1-- | % 9
  f1-- | % 10
  g1-- | % 11
  g1-- | % 12
  f1--\< | % 13
  bes1-- | % 14
  g1-- | % 15
  a1--\! | % 16
  \break
  \mark \default a4--\f a2-- a4-- | % 17
  f4-- f2-- f4-- | % 18
  f4-- f2-- f4-- | % 19
  f4-- f2-- f4-- | % 20
  f4-- f2-- f4-- | % 21
  g4-- g2-- g4-- | % 22
  c'4-- c'2-- c'4-- | % 23
  a4-- a2-- a4-- | % 24
  \break
  \mark \default d'2 d'2 | % 25
  f'1 | % 26
  ees'2 ees'2 | % 27
  c'1 | % 28
  ees'4\> ees'4 ees'2 | % 29
  c'4 c'4 c'2 | % 30
  c'2^\markup { \italic "rit." } c'2 | % 31
  d'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 1" } { \clef "bass" \time 4/4 \key bes \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default f2--\mp f2-- | % 9
  f4 f4 f2-- | % 10
  g2-- g4 g4 | % 11
  g4 g4 g4 g4 | % 12
  a1--\< | % 13
  bes2-- g4 g4 | % 14
  ees4 ees4 g2-- | % 15
  a2--\! a4 a4 | % 16
  \break
  \mark \default a2--\f f2-- | % 17
  f4 f4 f2-- | % 18
  f2-- a4 a4 | % 19
  f4 f4 f4 f4 | % 20
  f1-- | % 21
  g4 g4 g4 g4 | % 22
  ees4 ees4 g2-- | % 23
  a2-- a4 a4 | % 24
  \break
  \mark \default d2 d2 | % 25
  f1 | % 26
  ees2 ees2 | % 27
  c1 | % 28
  ees4\> ees4 ees2 | % 29
  c4 c4 c2 | % 30
  c2^\markup { \italic "rit." } c2 | % 31
  d1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 2" } { \clef "bass" \time 4/4 \key bes \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default f1--\mp | % 9
  f1-- | % 10
  g1-- | % 11
  g1-- | % 12
  f1--\< | % 13
  bes1-- | % 14
  g1-- | % 15
  a1--\! | % 16
  \break
  \mark \default a,4--\f a,2-- a,4-- | % 17
  f,4-- f,2-- f,4-- | % 18
  f,4-- f,2-- f,4-- | % 19
  f,4-- f,2-- f,4-- | % 20
  f,4-- f,2-- f,4-- | % 21
  g,4-- g,2-- g,4-- | % 22
  c4-- c2-- c4-- | % 23
  a,4-- a,2-- a,4-- | % 24
  \break
  \mark \default f2 f2 | % 25
  f1 | % 26
  g2 g2 | % 27
  g1 | % 28
  g4\> g4 g2 | % 29
  g4 g4 g2 | % 30
  f2^\markup { \italic "rit." } f2 | % 31
  f1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 3" } { \clef "bass" \time 4/4 \key bes \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default bes4--\mp d4-- f4-- bes4-- | % 9
  bes4-- f4-- f4-- bes4-- | % 10
  ees4-- ees4-- g4-- f4-- | % 11
  ees4-- g4-- g4-- f4-- | % 12
  a4--\< a4-- a4-- bes4-- | % 13
  g4-- d4-- d4-- a4-- | % 14
  ees4-- ees4-- g4-- f4-- | % 15
  f4--\! a4-- a4-- g4-- | % 16
  \break
  \mark \default f2--\f a2-- | % 17
  bes2-- f2-- | % 18
  f2-- a2-- | % 19
  f2-- a2-- | % 20
  bes2-- f2-- | % 21
  ees2-- bes2-- | % 22
  ees2-- g2-- | % 23
  f2-- a2-- | % 24
  \break
  \mark \default bes2 bes2 | % 25
  d1 | % 26
  ees2 ees2 | % 27
  ees1 | % 28
  ees4\> ees4 ees2 | % 29
  ees4 ees4 ees2 | % 30
  a2^\markup { \italic "rit." } a2 | % 31
  bes1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Euph." } { \clef "bass" \time 4/4 \key bes \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default f2--\mp f2-- | % 9
  f4 f4 f2-- | % 10
  g2-- g4 g4 | % 11
  g4 g4 g4 g4 | % 12
  a1--\< | % 13
  bes2-- g4 g4 | % 14
  ees4 ees4 g2-- | % 15
  a2--\! a4 a4 | % 16
  \break
  \mark \default a2--\f f2-- | % 17
  f4 f4 f2-- | % 18
  f2-- a4 a4 | % 19
  f4 f4 f4 f4 | % 20
  f1-- | % 21
  g4 g4 g4 g4 | % 22
  ees4 ees4 g2-- | % 23
  a2-- a4 a4 | % 24
  \break
  \mark \default f2 f2 | % 25
  f1 | % 26
  g2 g2 | % 27
  g1 | % 28
  g4\> g4 g2 | % 29
  g4 g4 g2 | % 30
  f2^\markup { \italic "rit." } f2 | % 31
  f1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Euph. TC" } { \clef "bass" \time 4/4 \key bes \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default f2--\mp f2-- | % 9
  f4 f4 f2-- | % 10
  g2-- g4 g4 | % 11
  g4 g4 g4 g4 | % 12
  a1--\< | % 13
  bes2-- g4 g4 | % 14
  ees4 ees4 g2-- | % 15
  a2--\! a4 a4 | % 16
  \break
  \mark \default a2--\f f2-- | % 17
  f4 f4 f2-- | % 18
  f2-- a4 a4 | % 19
  f4 f4 f4 f4 | % 20
  f1-- | % 21
  g4 g4 g4 g4 | % 22
  ees4 ees4 g2-- | % 23
  a2-- a4 a4 | % 24
  \break
  \mark \default f2 f2 | % 25
  f1 | % 26
  g2 g2 | % 27
  g1 | % 28
  g4\> g4 g2 | % 29
  g4 g4 g2 | % 30
  f2^\markup { \italic "rit." } f2 | % 31
  f1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tuba" } { \clef "bass" \time 4/4 \key bes \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default bes,4--\mp d,4-- f,4-- bes,4-- | % 9
  bes,4-- f,4-- f,4-- bes,4-- | % 10
  ees,4-- ees,4-- g,4-- f,4-- | % 11
  ees,4-- g,4-- g,4-- f,4-- | % 12
  a,4--\< a,4-- a,4-- bes,4-- | % 13
  g,4-- d,4-- d,4-- a,4-- | % 14
  ees,4-- ees,4-- g,4-- f,4-- | % 15
  f,4--\! a,4-- a,4-- g,4-- | % 16
  \break
  \mark \default f,2--\f a,2-- | % 17
  bes,2-- f,2-- | % 18
  f,2-- a,2-- | % 19
  f,2-- a,2-- | % 20
  bes,2-- f,2-- | % 21
  ees,2-- bes,2-- | % 22
  ees,2-- g,2-- | % 23
  f,2-- a,2-- | % 24
  \break
  \mark \default bes,2 bes,2 | % 25
  d,1 | % 26
  ees,2 ees,2 | % 27
  ees,1 | % 28
  ees,4\> ees,4 ees,2 | % 29
  ees,4 ees,4 ees,2 | % 30
  a,2^\markup { \italic "rit." } a,2 | % 31
  bes,1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bass" } { \clef "bass" \time 4/4 \key bes \major \mark \default bes,4-.\mp r4 f,4-. r4 | % 1
  bes,4-. r4 f,4-. r4 | % 2
  f,4-. r4 a,4-. r4 | % 3
  f,4-. r4 a,4-. r4 | % 4
  a,4-. r4 a,4-. r4 | % 5
  bes,4-. r4 f,4-. r4 | % 6
  a,4-. r4 a,4-. r4 | % 7
  bes,4-. r4 f,4-. r4 | % 8
  \break
  \mark \default bes,4-- d,4-- f,4-- bes,4-- | % 9
  bes,4-- f,4-- f,4-- bes,4-- | % 10
  ees,4-- ees,4-- g,4-- f,4-- | % 11
  ees,4-- g,4-- g,4-- f,4-- | % 12
  a,4--\< a,4-- a,4-- bes,4-- | % 13
  g,4-- d,4-- d,4-- a,4-- | % 14
  ees,4-- ees,4-- g,4-- f,4-- | % 15
  f,4--\! a,4-- a,4-- g,4-- | % 16
  \break
  \mark \default f,2--\f a,2-- | % 17
  bes,2-- f,2-- | % 18
  f,2-- a,2-- | % 19
  f,2-- a,2-- | % 20
  bes,2-- f,2-- | % 21
  ees,2-- bes,2-- | % 22
  ees,2-- g,2-- | % 23
  f,2-- a,2-- | % 24
  \break
  \mark \default bes,2 bes,2 | % 25
  d,1 | % 26
  ees,2 ees,2 | % 27
  ees,1 | % 28
  ees,4\> ees,4 ees,2 | % 29
  ees,4 ees,4 ees,2 | % 30
  a,2^\markup { \italic "rit." } a,2 | % 31
  bes,1\!\mp | % 32
 \bar "|." } >>
\new StaffGroup << \new Staff \with { instrumentName = "Timp." } { \clef "bass" \time 4/4 \mark \default bes,1--\mp | % 1
  R1*4/4 | % 2
  f,1-- | % 3
  R1*4/4 | % 4
  f,1-- | % 5
  R1*4/4 | % 6
  f,1-- | % 7
  bes,1-- | % 8
  \break
  \mark \default bes,1-- | % 9
  R1*4/4 | % 10
  bes,1-- | % 11
  R1*4/4 | % 12
  f,1--\< | % 13
  R1*4/4 | % 14
  bes,1-- | % 15
  f,1--\! | % 16
  \break
  \mark \default f,1--\f | % 17
  R1*4/4 | % 18
  f,1-- | % 19
  R1*4/4 | % 20
  bes,1-- | % 21
  R1*4/4 | % 22
  bes,1-- | % 23
  f,1-- | % 24
  \break
  \mark \default bes,1-- | % 25
  R1*4/4 | % 26
  bes,1-- | % 27
  R1*4/4 | % 28
  bes,1--\> | % 29
  R1*4/4 | % 30
  f,1--^\markup { \italic "rit." } | % 31
  bes,1--\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Mal." } { \clef "treble" \time 4/4 \key bes \major \mark \default r4 f''4-.\mp r4 bes'4-. | % 1
  r4 bes'4-. r4 f''4-. | % 2
  r4 f''4-. r4 a''4-. | % 3
  r4 a''4-. r4 f''4-. | % 4
  r4 f''4-. r4 a''4-. | % 5
  r4 bes'4-. r4 f''4-. | % 6
  r4 f''4-. r4 a''4-. | % 7
  r4 bes'4-. r4 f''4-. | % 8
  \break
  \mark \default bes'4-- d''4-- f''4-- bes'4-- | % 9
  bes'4-- f''4-- d''4-- bes'4-- | % 10
  g'4-- c''4-- ees''4-- g''4-- | % 11
  g''4-- ees''4-- c''4-- g'4-- | % 12
  a'4--\< c''4-- f''4-- a''4-- | % 13
  g''4-- d''4-- bes'4-- g'4-- | % 14
  g'4-- c''4-- ees''4-- g''4-- | % 15
  a''4--\! f''4-- c''4-- a'4-- | % 16
  \break
  \mark \default a''4-.\f f''2-- a'4-. | % 17
  bes'4-. f''2-- d''4-. | % 18
  a''4-. f''2-- a'4-. | % 19
  a''4-. f''2-- a'4-. | % 20
  bes'4-. f''2-- d''4-. | % 21
  g''4-. ees''2-- g'4-. | % 22
  g''4-. ees''2-- g'4-. | % 23
  a''4-. f''2-- a'4-. | % 24
  \break
  \mark \default bes'4-- r4 f''4-- r4 | % 25
  a'4-- r4 a''4-- r4 | % 26
  g''4-- r4 ees''4-- r4 | % 27
  g'4-- r4 g''4-- r4 | % 28
  g''4--\> r4 ees''4-- r4 | % 29
  g'4-- r4 g''4-- r4 | % 30
  a''4--^\markup { \italic "rit." } r4 f''4-- r4 | % 31
  d''4--\!\mp r4 bes'4-- r4 | % 32
 \bar "|." }
\new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = "S.D./B.D./Aux" } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\f sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4 r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8 sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4 r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >> >> >> } }

\bookpart { \header { title = "No. 8"  footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \header { piece = "No. 8" opus = "Aim each short note at the long note it leads to, and let the long note sing. The opening idea comes back in every phrase, so listen for it in the other parts and match its shape." } << \new StaffGroup << \new Staff \with { instrumentName = "Fl. 1" } { \clef "treble" \time 4/4 \key f \major \tempo "Moderato" 4 = 84 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 f''4-.\mp r4 f''4-. | % 9
  r4 d''4-. r4 d''4-. | % 10
  r4 d''4-. r4 d''4-. | % 11
  r4 e''4-. r4 e''4-. | % 12
  r4 f''4-.\< r4 f''4-. | % 13
  r4 g''4-. r4 g''4-. | % 14
  r4 g''4-. r4 g''4-. | % 15
  r4 g''4-.\! r4 g''4-. | % 16
  \break
  \mark \default a'4\f g'4 f'4 e'4 | % 17
  g'1 | % 18
  c''4 bes'4 a'4 g'4 | % 19
  bes'1 | % 20
  d''4 c''4 bes'4 a'4 | % 21
  c''1 | % 22
  d'4 f'4 g'4 bes'4 | % 23
  c''1 | % 24
  \break
  \mark \default c''4-- c''2-- c''4-- | % 25
  d''4-- d''2-- d''4-- | % 26
  d''4-- d''2-- d''4-- | % 27
  c''4-- c''2-- c''4-- | % 28
  d''4--\> d''2-- d''4-- | % 29
  d''4-- d''2-- d''4-- | % 30
  c''4--^\markup { \italic "rit." } c''2-- c''4-- | % 31
  c''4--\!\mp c''2-- c''4-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Fl. 2" } { \clef "treble" \time 4/4 \key f \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default a'4\mp bes'4 c''4 d''4 | % 9
  bes'1 | % 10
  g'4 a'4 bes'4 c''4 | % 11
  a'1 | % 12
  a'4\< g'4 f'4 e'4 | % 13
  bes'4 a'4 g'4 f'4 | % 14
  d'4 f'4 g'4 bes'4 | % 15
  c''1\! | % 16
  \break
  \mark \default c''1--\f | % 17
  c''1-- | % 18
  c''1-- | % 19
  d''1-- | % 20
  d''1-- | % 21
  f''1-- | % 22
  d''1-- | % 23
  c''1-- | % 24
  \break
  \mark \default a'2 g'2 | % 25
  f'2 e'2 | % 26
  g'2 f'2 | % 27
  e'2 d'2 | % 28
  d'4\> f'4 a'4 c''4 | % 29
  bes'4 a'4 a'4 g'4 | % 30
  c''2^\markup { \italic "rit." } g'2 | % 31
  f'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Ob. 1" } { \clef "treble" \time 4/4 \key f \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 c''4-.\mp r4 c''4-. | % 9
  r4 bes'4-. r4 bes'4-. | % 10
  r4 bes'4-. r4 bes'4-. | % 11
  r4 c''4-. r4 c''4-. | % 12
  r4 a'4-.\< r4 a'4-. | % 13
  r4 g'4-. r4 g'4-. | % 14
  r4 bes'4-. r4 bes'4-. | % 15
  r4 c''4-.\! r4 c''4-. | % 16
  \break
  \mark \default c'1--\f | % 17
  c'1-- | % 18
  c'1-- | % 19
  d'1-- | % 20
  d'1-- | % 21
  f'1-- | % 22
  d'1-- | % 23
  c'1-- | % 24
  \break
  \mark \default a'4-- a'2-- a'4-- | % 25
  bes'4-- bes'2-- bes'4-- | % 26
  g'4-- g'2-- g'4-- | % 27
  g'4-- g'2-- g'4-- | % 28
  a'4--\> a'2-- a'4-- | % 29
  g'4-- g'2-- g'4-- | % 30
  g'4--^\markup { \italic "rit." } g'2-- g'4-- | % 31
  a'4--\!\mp a'2-- a'4-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Ob. 2" } { \clef "treble" \time 4/4 \key f \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 f'4-.\mp r4 f'4-. | % 9
  r4 d'4-. r4 d'4-. | % 10
  r4 d'4-. r4 d'4-. | % 11
  r4 e'4-. r4 e'4-. | % 12
  r4 f'4-.\< r4 f'4-. | % 13
  r4 g'4-. r4 g'4-. | % 14
  r4 g'4-. r4 g'4-. | % 15
  r4 g'4-.\! r4 g'4-. | % 16
  \break
  \mark \default f'1--\f | % 17
  g'1-- | % 18
  a'1-- | % 19
  bes'1-- | % 20
  bes'1-- | % 21
  a'1-- | % 22
  bes'1-- | % 23
  g'1-- | % 24
  \break
  \mark \default c'4-- c'2-- c'4-- | % 25
  d'4-- d'2-- d'4-- | % 26
  d'4-- d'2-- d'4-- | % 27
  c'4-- c'2-- c'4-- | % 28
  d'4--\> d'2-- d'4-- | % 29
  d'4-- d'2-- d'4-- | % 30
  c'4--^\markup { \italic "rit." } c'2-- c'4-- | % 31
  c'4--\!\mp c'2-- c'4-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bsn. 1" } { \clef "bass" \time 4/4 \key f \major \mark \default r4 a2--\mp a4-- | % 1
  r4 bes2-- bes4-- | % 2
  r4 g2-- g4-- | % 3
  r4 a2-- a4-- | % 4
  r4 a2-- a4-- | % 5
  r4 bes2-- bes4-- | % 6
  r4 c'2-- c'4-- | % 7
  r4 a2-- a4-- | % 8
  \break
  \mark \default r4 c4-. r4 c4-. | % 9
  r4 bes,4-. r4 bes,4-. | % 10
  r4 bes,4-. r4 bes,4-. | % 11
  r4 c4-. r4 c4-. | % 12
  r4 a,4-.\< r4 a,4-. | % 13
  r4 g,4-. r4 g,4-. | % 14
  r4 bes,4-. r4 bes,4-. | % 15
  r4 c4-.\! r4 c4-. | % 16
  \break
  \mark \default f1--\f | % 17
  g1-- | % 18
  a1-- | % 19
  bes1-- | % 20
  bes1-- | % 21
  a1-- | % 22
  bes1-- | % 23
  g1-- | % 24
  \break
  \mark \default a4-- a2-- a4-- | % 25
  bes4-- bes2-- bes4-- | % 26
  g4-- g2-- g4-- | % 27
  g4-- g2-- g4-- | % 28
  a4--\> a2-- a4-- | % 29
  g4-- g2-- g4-- | % 30
  g4--^\markup { \italic "rit." } g2-- g4-- | % 31
  a4--\!\mp a2-- a4-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bsn. 2" } { \clef "bass" \time 4/4 \key f \major \mark \default f,1--\mp | % 1
  g,1-- | % 2
  e,1-- | % 3
  f,1-- | % 4
  d,1-- | % 5
  g,1-- | % 6
  e,1-- | % 7
  f,1-- | % 8
  \break
  \mark \default f,4-. r4 a,4-. r4 | % 9
  bes,4-. r4 f,4-. r4 | % 10
  bes,4-. r4 d,4-. r4 | % 11
  a,4-. r4 e,4-. r4 | % 12
  d,4-.\< r4 a,4-. r4 | % 13
  g,4-. r4 d,4-. r4 | % 14
  g,4-. r4 d,4-. r4 | % 15
  e,4-.\! r4 g,4-. r4 | % 16
  \break
  \mark \default f,4--\f a,4-- a,4-- g,4-- | % 17
  e,4-- g,4-- g,4-- f,4-- | % 18
  f,4-- a,4-- a,4-- g,4-- | % 19
  bes,4-- f,4-- f,4-- bes,4-- | % 20
  bes,4-- d,4-- f,4-- bes,4-- | % 21
  f,4-- a,4-- a,4-- g,4-- | % 22
  g,4-- bes,4-- d,4-- a,4-- | % 23
  e,4-- g,4-- g,4-- f,4-- | % 24
  \break
  \mark \default f,2-- a,2-- | % 25
  bes,2-- f,2-- | % 26
  bes,2-- d,2-- | % 27
  e,2-- g,2-- | % 28
  f,2--\> a,2-- | % 29
  g,2-- d,2-- | % 30
  e,2--^\markup { \italic "rit." } g,2-- | % 31
  f,2--\!\mp a,2-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 1" } { \clef "treble" \time 4/4 \key f \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 f'4-.\mp r4 f'4-. | % 9
  r4 d'4-. r4 d'4-. | % 10
  r4 d'4-. r4 d'4-. | % 11
  r4 e'4-. r4 e'4-. | % 12
  r4 f'4-.\< r4 f'4-. | % 13
  r4 g'4-. r4 g'4-. | % 14
  r4 g'4-. r4 g'4-. | % 15
  r4 g'4-.\! r4 g'4-. | % 16
  \break
  \mark \default a'4\f g'4 f'4 e'4 | % 17
  g'1 | % 18
  c''4 bes'4 a'4 g'4 | % 19
  bes'1 | % 20
  d''4 c''4 bes'4 a'4 | % 21
  c''1 | % 22
  d'4 f'4 g'4 bes'4 | % 23
  c''1 | % 24
  \break
  \mark \default c''4-- c''2-- c''4-- | % 25
  d''4-- d''2-- d''4-- | % 26
  d''4-- d''2-- d''4-- | % 27
  c''4-- c''2-- c''4-- | % 28
  d''4--\> d''2-- d''4-- | % 29
  d''4-- d''2-- d''4-- | % 30
  c''4--^\markup { \italic "rit." } c''2-- c''4-- | % 31
  c''4--\!\mp c''2-- c''4-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 2" } { \clef "treble" \time 4/4 \key f \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 c''4-.\mp r4 c''4-. | % 9
  r4 bes'4-. r4 bes'4-. | % 10
  r4 bes'4-. r4 bes'4-. | % 11
  r4 c''4-. r4 c''4-. | % 12
  r4 a'4-.\< r4 a'4-. | % 13
  r4 g'4-. r4 g'4-. | % 14
  r4 bes'4-. r4 bes'4-. | % 15
  r4 c''4-.\! r4 c''4-. | % 16
  \break
  \mark \default c''1--\f | % 17
  c''1-- | % 18
  c''1-- | % 19
  d''1-- | % 20
  d''1-- | % 21
  f''1-- | % 22
  d''1-- | % 23
  c''1-- | % 24
  \break
  \mark \default a'4-- a'2-- a'4-- | % 25
  bes'4-- bes'2-- bes'4-- | % 26
  g'4-- g'2-- g'4-- | % 27
  g'4-- g'2-- g'4-- | % 28
  a'4--\> a'2-- a'4-- | % 29
  g'4-- g'2-- g'4-- | % 30
  g'4--^\markup { \italic "rit." } g'2-- g'4-- | % 31
  a'4--\!\mp a'2-- a'4-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 3" } { \clef "treble" \time 4/4 \key f \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default a4\mp bes4 c'4 d'4 | % 9
  bes1 | % 10
  g4 a4 bes4 c'4 | % 11
  a1 | % 12
  a4\< g4 f4 e4 | % 13
  bes4 a4 g4 f4 | % 14
  d4 f4 g4 bes4 | % 15
  c'1\! | % 16
  \break
  \mark \default f1--\f | % 17
  g1-- | % 18
  a1-- | % 19
  bes1-- | % 20
  bes1-- | % 21
  a1-- | % 22
  bes1-- | % 23
  g1-- | % 24
  \break
  \mark \default a2 g2 | % 25
  f2 e2 | % 26
  g2 f2 | % 27
  e2 d2 | % 28
  d4\> f4 a4 c'4 | % 29
  bes4 a4 a4 g4 | % 30
  c'2^\markup { \italic "rit." } g2 | % 31
  f1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "B. Cl." } { \clef "bass" \time 4/4 \key f \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 c4-.\mp r4 c4-. | % 9
  r4 bes,4-. r4 bes,4-. | % 10
  r4 bes,4-. r4 bes,4-. | % 11
  r4 c4-. r4 c4-. | % 12
  r4 a,4-.\< r4 a,4-. | % 13
  r4 g,4-. r4 g,4-. | % 14
  r4 bes,4-. r4 bes,4-. | % 15
  r4 c4-.\! r4 c4-. | % 16
  \break
  \mark \default f1--\f | % 17
  g1-- | % 18
  a1-- | % 19
  bes1-- | % 20
  bes1-- | % 21
  a1-- | % 22
  bes1-- | % 23
  g1-- | % 24
  \break
  \mark \default a4-- a2-- a4-- | % 25
  bes4-- bes2-- bes4-- | % 26
  g4-- g2-- g4-- | % 27
  g4-- g2-- g4-- | % 28
  a4--\> a2-- a4-- | % 29
  g4-- g2-- g4-- | % 30
  g4--^\markup { \italic "rit." } g2-- g4-- | % 31
  a4--\!\mp a2-- a4-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "A. Sx. 1" } { \clef "treble" \time 4/4 \key f \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 c'4-.\mp r4 c'4-. | % 9
  r4 bes4-. r4 bes4-. | % 10
  r4 bes4-. r4 bes4-. | % 11
  r4 c'4-. r4 c'4-. | % 12
  r4 a4-.\< r4 a4-. | % 13
  r4 g4-. r4 g4-. | % 14
  r4 bes4-. r4 bes4-. | % 15
  r4 c'4-.\! r4 c'4-. | % 16
  \break
  \mark \default f'2--\f a'2-- | % 17
  e'4 e'4 e'2-- | % 18
  a'2-- f'4 f'4 | % 19
  f'4 f'4 f'4 f'4 | % 20
  f'1-- | % 21
  a'4 a'4 a'4 a'4 | % 22
  bes'4 g'4 bes'2-- | % 23
  e'2-- e'4 e'4 | % 24
  \break
  \mark \default a'4-- a'2-- a'4-- | % 25
  bes'4-- bes'2-- bes'4-- | % 26
  g'4-- g'2-- g'4-- | % 27
  g'4-- g'2-- g'4-- | % 28
  a'4--\> a'2-- a'4-- | % 29
  g'4-- g'2-- g'4-- | % 30
  g'4--^\markup { \italic "rit." } g'2-- g'4-- | % 31
  a'4--\!\mp a'2-- a'4-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "A. Sx. 2" } { \clef "treble" \time 4/4 \key f \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default f'2--\mp a'2-- | % 9
  f'4 f'4 f'2-- | % 10
  bes'2-- g'4 g'4 | % 11
  e'4 e'4 e'4 e'4 | % 12
  f'1--\< | % 13
  g'2-- bes'4 g'4 | % 14
  bes'4 g'4 bes'2-- | % 15
  e'2--\! e'4 e'4 | % 16
  \break
  \mark \default f1--\f | % 17
  g1-- | % 18
  a1-- | % 19
  bes1-- | % 20
  bes1-- | % 21
  a1-- | % 22
  bes1-- | % 23
  g1-- | % 24
  \break
  \mark \default f'4 f'4 f'4 f'4 | % 25
  f'4 f'4 f'2-- | % 26
  bes'2-- g'4 g'4 | % 27
  g'4 g'4 e'4 e'4 | % 28
  f'1--\> | % 29
  g'2-- g'4 bes'4 | % 30
  e'4^\markup { \italic "rit." } e'4 e'2-- | % 31
  a'2--\!\mp a'4 a'4 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "T. Sx." } { \clef "treble_8" \time 4/4 \key f \major \mark \default r4 a2--\mp a4-- | % 1
  r4 bes2-- bes4-- | % 2
  r4 g2-- g4-- | % 3
  r4 a2-- a4-- | % 4
  r4 a2-- a4-- | % 5
  r4 bes2-- bes4-- | % 6
  r4 c'2-- c'4-- | % 7
  r4 a2-- a4-- | % 8
  \break
  \mark \default r4 c'4-. r4 c'4-. | % 9
  r4 bes4-. r4 bes4-. | % 10
  r4 bes4-. r4 bes4-. | % 11
  r4 c'4-. r4 c'4-. | % 12
  r4 a4-.\< r4 a4-. | % 13
  r4 g4-. r4 g4-. | % 14
  r4 bes4-. r4 bes4-. | % 15
  r4 c'4-.\! r4 c'4-. | % 16
  \break
  \mark \default f1--\f | % 17
  g1-- | % 18
  a1-- | % 19
  bes1-- | % 20
  bes1-- | % 21
  a1-- | % 22
  bes1-- | % 23
  g1-- | % 24
  \break
  \mark \default a4-- a2-- a4-- | % 25
  bes4-- bes2-- bes4-- | % 26
  g4-- g2-- g4-- | % 27
  g4-- g2-- g4-- | % 28
  a4--\> a2-- a4-- | % 29
  g4-- g2-- g4-- | % 30
  g4--^\markup { \italic "rit." } g2-- g4-- | % 31
  a4--\!\mp a2-- a4-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "B. Sx." } { \clef "bass" \time 4/4 \key f \major \mark \default f,1--\mp | % 1
  g,1-- | % 2
  e,1-- | % 3
  f,1-- | % 4
  d,1-- | % 5
  g,1-- | % 6
  e,1-- | % 7
  f,1-- | % 8
  \break
  \mark \default f,4-. r4 a,4-. r4 | % 9
  bes,4-. r4 f,4-. r4 | % 10
  bes,4-. r4 d,4-. r4 | % 11
  a,4-. r4 e,4-. r4 | % 12
  d,4-.\< r4 a,4-. r4 | % 13
  g,4-. r4 d,4-. r4 | % 14
  g,4-. r4 d,4-. r4 | % 15
  e,4-.\! r4 g,4-. r4 | % 16
  \break
  \mark \default f,4--\f a,4-- a,4-- g,4-- | % 17
  e,4-- g,4-- g,4-- f,4-- | % 18
  f,4-- a,4-- a,4-- g,4-- | % 19
  bes,4-- f,4-- f,4-- bes,4-- | % 20
  bes,4-- d,4-- f,4-- bes,4-- | % 21
  f,4-- a,4-- a,4-- g,4-- | % 22
  g,4-- bes,4-- d,4-- a,4-- | % 23
  e,4-- g,4-- g,4-- f,4-- | % 24
  \break
  \mark \default f,2-- a,2-- | % 25
  bes,2-- f,2-- | % 26
  bes,2-- d,2-- | % 27
  e,2-- g,2-- | % 28
  f,2--\> a,2-- | % 29
  g,2-- d,2-- | % 30
  e,2--^\markup { \italic "rit." } g,2-- | % 31
  f,2--\!\mp a,2-- | % 32
 \bar "|." } >>
\new StaffGroup << \new Staff \with { instrumentName = "Tpt. 1" } { \clef "treble" \time 4/4 \key f \major \mark \default a'4\mp g'4 f'4 e'4 | % 1
  g'1 | % 2
  g'4 f'4 e'4 d'4 | % 3
  f'1 | % 4
  a'2 f'4 e'4 | % 5
  g'1 | % 6
  c''4 bes'4 a'4 g'4 | % 7
  f'1 | % 8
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
  \mark \default a'4\f g'4 f'4 e'4 | % 17
  g'1 | % 18
  c''4 bes'4 a'4 g'4 | % 19
  bes'1 | % 20
  d''4 c''4 bes'4 a'4 | % 21
  c''1 | % 22
  d'4 f'4 g'4 bes'4 | % 23
  c''1 | % 24
  \break
  \mark \default c''4-- c''2-- c''4-- | % 25
  d''4-- d''2-- d''4-- | % 26
  d''4-- d''2-- d''4-- | % 27
  c''4-- c''2-- c''4-- | % 28
  d''4--\> d''2-- d''4-- | % 29
  d''4-- d''2-- d''4-- | % 30
  c''4--^\markup { \italic "rit." } c''2-- c''4-- | % 31
  c''4--\!\mp c''2-- c''4-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tpt. 2" } { \clef "treble" \time 4/4 \key f \major \mark \default f'2--\mp f'2-- | % 1
  d'2-- d'2-- | % 2
  c'2-- c'2-- | % 3
  f'2-- f'2-- | % 4
  f'2-- f'2-- | % 5
  g'2-- g'2-- | % 6
  g'2-- g'2-- | % 7
  f'2-- f'2-- | % 8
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
  \mark \default c'1--\f | % 17
  c'1-- | % 18
  c'1-- | % 19
  d'1-- | % 20
  d'1-- | % 21
  f'1-- | % 22
  d'1-- | % 23
  c'1-- | % 24
  \break
  \mark \default a'4-- a'2-- a'4-- | % 25
  bes'4-- bes'2-- bes'4-- | % 26
  g'4-- g'2-- g'4-- | % 27
  g'4-- g'2-- g'4-- | % 28
  a'4--\> a'2-- a'4-- | % 29
  g'4-- g'2-- g'4-- | % 30
  g'4--^\markup { \italic "rit." } g'2-- g'4-- | % 31
  a'4--\!\mp a'2-- a'4-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tpt. 3" } { \clef "treble" \time 4/4 \key f \major \mark \default r4 a'2--\mp a'4-- | % 1
  r4 bes'2-- bes'4-- | % 2
  r4 g'2-- g'4-- | % 3
  r4 a'2-- a'4-- | % 4
  r4 a'2-- a'4-- | % 5
  r4 bes'2-- bes'4-- | % 6
  r4 c''2-- c''4-- | % 7
  r4 a'2-- a'4-- | % 8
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
  \mark \default f'1--\f | % 17
  g'1-- | % 18
  a'1-- | % 19
  bes'1-- | % 20
  bes'1-- | % 21
  a'1-- | % 22
  bes'1-- | % 23
  g'1-- | % 24
  \break
  \mark \default a'2 g'2 | % 25
  f'2 e'2 | % 26
  g'2 f'2 | % 27
  e'2 d'2 | % 28
  d'4\> f'4 a'4 c''4 | % 29
  bes'4 a'4 a'4 g'4 | % 30
  c''2^\markup { \italic "rit." } g'2 | % 31
  f'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Hn. 1" } { \clef "treble" \time 4/4 \key f \major \mark \default f'2--\mp f'2-- | % 1
  d'2-- d'2-- | % 2
  c'2-- c'2-- | % 3
  f'2-- f'2-- | % 4
  f'2-- f'2-- | % 5
  g'2-- g'2-- | % 6
  g'2-- g'2-- | % 7
  f'2-- f'2-- | % 8
  \break
  \mark \default r4 c'4-. r4 c'4-. | % 9
  r4 bes4-. r4 bes4-. | % 10
  r4 bes4-. r4 bes4-. | % 11
  r4 c'4-. r4 c'4-. | % 12
  r4 a4-.\< r4 a4-. | % 13
  r4 g4-. r4 g4-. | % 14
  r4 bes4-. r4 bes4-. | % 15
  r4 c'4-.\! r4 c'4-. | % 16
  \break
  \mark \default c'1--\f | % 17
  c'1-- | % 18
  c'1-- | % 19
  d'1-- | % 20
  d'1-- | % 21
  f'1-- | % 22
  d'1-- | % 23
  c'1-- | % 24
  \break
  \mark \default a4-- a2-- a4-- | % 25
  bes4-- bes2-- bes4-- | % 26
  g4-- g2-- g4-- | % 27
  g4-- g2-- g4-- | % 28
  a4--\> a2-- a4-- | % 29
  g4-- g2-- g4-- | % 30
  g4--^\markup { \italic "rit." } g2-- g4-- | % 31
  a4--\!\mp a2-- a4-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Hn. 2" } { \clef "treble" \time 4/4 \key f \major \mark \default r4 a2--\mp a4-- | % 1
  r4 bes2-- bes4-- | % 2
  r4 g2-- g4-- | % 3
  r4 a2-- a4-- | % 4
  r4 a2-- a4-- | % 5
  r4 bes2-- bes4-- | % 6
  r4 c'2-- c'4-- | % 7
  r4 a2-- a4-- | % 8
  \break
  \mark \default r4 f'4-. r4 f'4-. | % 9
  r4 d'4-. r4 d'4-. | % 10
  r4 d'4-. r4 d'4-. | % 11
  r4 e'4-. r4 e'4-. | % 12
  r4 f'4-.\< r4 f'4-. | % 13
  r4 g'4-. r4 g'4-. | % 14
  r4 g'4-. r4 g'4-. | % 15
  r4 g'4-.\! r4 g'4-. | % 16
  \break
  \mark \default f1--\f | % 17
  g1-- | % 18
  a1-- | % 19
  bes1-- | % 20
  bes1-- | % 21
  a1-- | % 22
  bes1-- | % 23
  g1-- | % 24
  \break
  \mark \default c'4-- c'2-- c'4-- | % 25
  d'4-- d'2-- d'4-- | % 26
  d'4-- d'2-- d'4-- | % 27
  c'4-- c'2-- c'4-- | % 28
  d'4--\> d'2-- d'4-- | % 29
  d'4-- d'2-- d'4-- | % 30
  c'4--^\markup { \italic "rit." } c'2-- c'4-- | % 31
  c'4--\!\mp c'2-- c'4-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 1" } { \clef "bass" \time 4/4 \key f \major \mark \default f2--\mp f2-- | % 1
  d2-- d2-- | % 2
  c2-- c2-- | % 3
  f2-- f2-- | % 4
  f2-- f2-- | % 5
  g2-- g2-- | % 6
  g2-- g2-- | % 7
  f2-- f2-- | % 8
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
  \mark \default f2--\f a2-- | % 17
  e4 e4 e2-- | % 18
  a2-- f4 f4 | % 19
  f4 f4 f4 f4 | % 20
  f1-- | % 21
  a4 a4 a4 a4 | % 22
  bes4 g4 bes2-- | % 23
  e2-- e4 e4 | % 24
  \break
  \mark \default f4 f4 f4 f4 | % 25
  f4 f4 f2-- | % 26
  bes2-- g4 g4 | % 27
  g4 g4 e4 e4 | % 28
  f1--\> | % 29
  g2-- g4 bes4 | % 30
  e4^\markup { \italic "rit." } e4 e2-- | % 31
  a2--\!\mp a4 a4 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 2" } { \clef "bass" \time 4/4 \key f \major \mark \default r4 a,2--\mp a,4-- | % 1
  r4 bes,2-- bes,4-- | % 2
  r4 g,2-- g,4-- | % 3
  r4 a,2-- a,4-- | % 4
  r4 a,2-- a,4-- | % 5
  r4 bes,2-- bes,4-- | % 6
  r4 c2-- c4-- | % 7
  r4 a,2-- a,4-- | % 8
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
  \mark \default f1--\f | % 17
  g1-- | % 18
  a1-- | % 19
  bes1-- | % 20
  bes1-- | % 21
  a1-- | % 22
  bes1-- | % 23
  g1-- | % 24
  \break
  \mark \default a4-- a2-- a4-- | % 25
  bes4-- bes2-- bes4-- | % 26
  g4-- g2-- g4-- | % 27
  g4-- g2-- g4-- | % 28
  a4--\> a2-- a4-- | % 29
  g4-- g2-- g4-- | % 30
  g4--^\markup { \italic "rit." } g2-- g4-- | % 31
  a4--\!\mp a2-- a4-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 3" } { \clef "bass" \time 4/4 \key f \major \mark \default f1--\mp | % 1
  g1-- | % 2
  e1-- | % 3
  f1-- | % 4
  d1-- | % 5
  g1-- | % 6
  e1-- | % 7
  f1-- | % 8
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
  \mark \default f4--\f a4-- a4-- g4-- | % 17
  e4-- g4-- g4-- f4-- | % 18
  f4-- a4-- a4-- g4-- | % 19
  bes4-- f4-- f4-- bes4-- | % 20
  bes4-- d4-- f4-- bes4-- | % 21
  f4-- a4-- a4-- g4-- | % 22
  g4-- bes4-- d4-- a4-- | % 23
  e4-- g4-- g4-- f4-- | % 24
  \break
  \mark \default f2-- a2-- | % 25
  bes2-- f2-- | % 26
  bes2-- d2-- | % 27
  e2-- g2-- | % 28
  f2--\> a2-- | % 29
  g2-- d2-- | % 30
  e2--^\markup { \italic "rit." } g2-- | % 31
  f2--\!\mp a2-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Euph." } { \clef "bass" \time 4/4 \key f \major \mark \default r4 a,2--\mp a,4-- | % 1
  r4 bes,2-- bes,4-- | % 2
  r4 g,2-- g,4-- | % 3
  r4 a,2-- a,4-- | % 4
  r4 a,2-- a,4-- | % 5
  r4 bes,2-- bes,4-- | % 6
  r4 c2-- c4-- | % 7
  r4 a,2-- a,4-- | % 8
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
  \mark \default f2--\f a2-- | % 17
  e4 e4 e2-- | % 18
  a2-- f4 f4 | % 19
  f4 f4 f4 f4 | % 20
  f1-- | % 21
  a4 a4 a4 a4 | % 22
  bes4 g4 bes2-- | % 23
  e2-- e4 e4 | % 24
  \break
  \mark \default f4 f4 f4 f4 | % 25
  f4 f4 f2-- | % 26
  bes2-- g4 g4 | % 27
  g4 g4 e4 e4 | % 28
  f1--\> | % 29
  g2-- g4 bes4 | % 30
  e4^\markup { \italic "rit." } e4 e2-- | % 31
  a2--\!\mp a4 a4 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Euph. TC" } { \clef "bass" \time 4/4 \key f \major \mark \default r4 a,2--\mp a,4-- | % 1
  r4 bes,2-- bes,4-- | % 2
  r4 g,2-- g,4-- | % 3
  r4 a,2-- a,4-- | % 4
  r4 a,2-- a,4-- | % 5
  r4 bes,2-- bes,4-- | % 6
  r4 c2-- c4-- | % 7
  r4 a,2-- a,4-- | % 8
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
  \mark \default f2--\f a2-- | % 17
  e4 e4 e2-- | % 18
  a2-- f4 f4 | % 19
  f4 f4 f4 f4 | % 20
  f1-- | % 21
  a4 a4 a4 a4 | % 22
  bes4 g4 bes2-- | % 23
  e2-- e4 e4 | % 24
  \break
  \mark \default f4 f4 f4 f4 | % 25
  f4 f4 f2-- | % 26
  bes2-- g4 g4 | % 27
  g4 g4 e4 e4 | % 28
  f1--\> | % 29
  g2-- g4 bes4 | % 30
  e4^\markup { \italic "rit." } e4 e2-- | % 31
  a2--\!\mp a4 a4 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tuba" } { \clef "bass" \time 4/4 \key f \major \mark \default f,1--\mp | % 1
  g,1-- | % 2
  e,1-- | % 3
  f,1-- | % 4
  d,1-- | % 5
  g,1-- | % 6
  e,1-- | % 7
  f,1-- | % 8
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
  \mark \default f,4--\f a,4-- a,4-- g,4-- | % 17
  e,4-- g,4-- g,4-- f,4-- | % 18
  f,4-- a,4-- a,4-- g,4-- | % 19
  bes,4-- f,4-- f,4-- bes,4-- | % 20
  bes,4-- d,4-- f,4-- bes,4-- | % 21
  f,4-- a,4-- a,4-- g,4-- | % 22
  g,4-- bes,4-- d,4-- a,4-- | % 23
  e,4-- g,4-- g,4-- f,4-- | % 24
  \break
  \mark \default f,2-- a,2-- | % 25
  bes,2-- f,2-- | % 26
  bes,2-- d,2-- | % 27
  e,2-- g,2-- | % 28
  f,2--\> a,2-- | % 29
  g,2-- d,2-- | % 30
  e,2--^\markup { \italic "rit." } g,2-- | % 31
  f,2--\!\mp a,2-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bass" } { \clef "bass" \time 4/4 \key f \major \mark \default f,1--\mp | % 1
  g,1-- | % 2
  e,1-- | % 3
  f,1-- | % 4
  d,1-- | % 5
  g,1-- | % 6
  e,1-- | % 7
  f,1-- | % 8
  \break
  \mark \default f,4-. r4 a,4-. r4 | % 9
  bes,4-. r4 f,4-. r4 | % 10
  bes,4-. r4 d,4-. r4 | % 11
  a,4-. r4 e,4-. r4 | % 12
  d,4-.\< r4 a,4-. r4 | % 13
  g,4-. r4 d,4-. r4 | % 14
  g,4-. r4 d,4-. r4 | % 15
  e,4-.\! r4 g,4-. r4 | % 16
  \break
  \mark \default f,4--\f a,4-- a,4-- g,4-- | % 17
  e,4-- g,4-- g,4-- f,4-- | % 18
  f,4-- a,4-- a,4-- g,4-- | % 19
  bes,4-- f,4-- f,4-- bes,4-- | % 20
  bes,4-- d,4-- f,4-- bes,4-- | % 21
  f,4-- a,4-- a,4-- g,4-- | % 22
  g,4-- bes,4-- d,4-- a,4-- | % 23
  e,4-- g,4-- g,4-- f,4-- | % 24
  \break
  \mark \default f,2-- a,2-- | % 25
  bes,2-- f,2-- | % 26
  bes,2-- d,2-- | % 27
  e,2-- g,2-- | % 28
  f,2--\> a,2-- | % 29
  g,2-- d,2-- | % 30
  e,2--^\markup { \italic "rit." } g,2-- | % 31
  f,2--\!\mp a,2-- | % 32
 \bar "|." } >>
\new StaffGroup << \new Staff \with { instrumentName = "Timp." } { \clef "bass" \time 4/4 \mark \default f,1--\mp | % 1
  R1*4/4 | % 2
  c1-- | % 3
  R1*4/4 | % 4
  f,1-- | % 5
  R1*4/4 | % 6
  c1-- | % 7
  f,1-- | % 8
  \break
  \mark \default f,1-- | % 9
  R1*4/4 | % 10
  f,1-- | % 11
  R1*4/4 | % 12
  f,1--\< | % 13
  R1*4/4 | % 14
  f,1-- | % 15
  c1--\! | % 16
  \break
  \mark \default f,1--\f | % 17
  R1*4/4 | % 18
  f,1-- | % 19
  R1*4/4 | % 20
  f,1-- | % 21
  R1*4/4 | % 22
  f,1-- | % 23
  c1-- | % 24
  \break
  \mark \default f,1-- | % 25
  R1*4/4 | % 26
  f,1-- | % 27
  R1*4/4 | % 28
  f,1--\> | % 29
  R1*4/4 | % 30
  c1--^\markup { \italic "rit." } | % 31
  f,1--\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Mal." } { \clef "treble" \time 4/4 \key f \major \mark \default a''2--\mp f''2-- | % 1
  g''2-- g'2-- | % 2
  g''2-- e''2-- | % 3
  a''2-- a'2-- | % 4
  a''2-- f''2-- | % 5
  g''2-- g'2-- | % 6
  g''2-- e''2-- | % 7
  a''2-- a'2-- | % 8
  \break
  \mark \default r4 f''4-. r4 a''4-. | % 9
  r4 bes'4-. r4 f''4-. | % 10
  r4 d''4-. r4 g''4-. | % 11
  r4 a''4-. r4 e''4-. | % 12
  r4 f''4-.\< r4 a''4-. | % 13
  r4 g''4-. r4 d''4-. | % 14
  r4 d''4-. r4 g''4-. | % 15
  r4 g''4-.\! r4 e''4-. | % 16
  \break
  \mark \default a'4--\f c''4-- f''4-- a''4-- | % 17
  g''4-- e''4-- c''4-- g'4-- | % 18
  a'4-- c''4-- f''4-- a''4-- | % 19
  bes'4-- f''4-- d''4-- bes'4-- | % 20
  bes'4-- d''4-- f''4-- bes'4-- | % 21
  a''4-- f''4-- c''4-- a'4-- | % 22
  g'4-- bes'4-- d''4-- g''4-- | % 23
  g''4-- e''4-- c''4-- g'4-- | % 24
  \break
  \mark \default a''4-. f''2-- a'4-. | % 25
  bes'4-. f''2-- d''4-. | % 26
  g''4-. d''2-- g'4-. | % 27
  g''4-. e''2-- g'4-. | % 28
  a''4-.\> f''2-- a'4-. | % 29
  g''4-. d''2-- g'4-. | % 30
  g''4-.^\markup { \italic "rit." } e''2-- g'4-. | % 31
  a''4-.\!\mp f''2-- a'4-. | % 32
 \bar "|." }
\new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = "S.D./B.D./Aux" } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\f sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4 r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8 sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4 r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >> >> >> } }

\bookpart { \header { title = "No. 9"  footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \header { piece = "No. 9" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } << \new StaffGroup << \new Staff \with { instrumentName = "Fl. 1" } { \clef "treble" \time 4/4 \key ees \major \tempo "Andante" 4 = 84 \mark \default g'4\mp aes'4 bes'2 | % 1
  bes'1 | % 2
  f'4 g'4 aes'2 | % 3
  aes'1 | % 4
  g'2 bes'2 | % 5
  bes'1 | % 6
  bes'4 aes'4 f'2 | % 7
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
  \mark \default g'4\f aes'4 bes'2 | % 17
  bes'1 | % 18
  bes'4 c''4 d''2 | % 19
  d''1 | % 20
  c''4 d''4 ees''2 | % 21
  ees''1 | % 22
  c''4 bes'4 aes'2 | % 23
  bes'1 | % 24
  \break
  \mark \default r4 g''4-. r4 g''4-. | % 25
  r4 g''4-. r4 g''4-. | % 26
  r4 f''4-. r4 f''4-. | % 27
  r4 ees''4-. r4 ees''4-. | % 28
  r4 ees''4-.\> r4 ees''4-. | % 29
  r4 f''4-. r4 f''4-. | % 30
  r4 f''4-.^\markup { \italic "rit." } r4 f''4-. | % 31
  r4 g''4-.\!\mp r4 g''4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Fl. 2" } { \clef "treble" \time 4/4 \key ees \major \mark \default g''4--\mp g''2-- g''4-- | % 1
  g''4-- g''2-- g''4-- | % 2
  f''4-- f''2-- f''4-- | % 3
  ees''4-- ees''2-- ees''4-- | % 4
  ees''4-- ees''2-- ees''4-- | % 5
  g''4-- g''2-- g''4-- | % 6
  f''4-- f''2-- f''4-- | % 7
  g''4-- g''2-- g''4-- | % 8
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
  \mark \default g''1--\f | % 17
  g''1-- | % 18
  g''1-- | % 19
  g''1-- | % 20
  g''1-- | % 21
  ees''1-- | % 22
  f''1-- | % 23
  d''1-- | % 24
  \break
  \mark \default g'2 aes'2 | % 25
  bes'1 | % 26
  f'2 g'2 | % 27
  aes'1 | % 28
  c''4\> c''4 bes'2 | % 29
  aes'4 g'4 f'2 | % 30
  bes'2^\markup { \italic "rit." } f'2 | % 31
  ees'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Ob. 1" } { \clef "treble" \time 4/4 \key ees \major \mark \default g'4--\mp g'2-- g'4-- | % 1
  g'4-- g'2-- g'4-- | % 2
  f'4-- f'2-- f'4-- | % 3
  ees'4-- ees'2-- ees'4-- | % 4
  ees'4-- ees'2-- ees'4-- | % 5
  g'4-- g'2-- g'4-- | % 6
  f'4-- f'2-- f'4-- | % 7
  g'4-- g'2-- g'4-- | % 8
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
  \mark \default g'1--\f | % 17
  g'1-- | % 18
  g'1-- | % 19
  g'1-- | % 20
  g'1-- | % 21
  ees'1-- | % 22
  f'1-- | % 23
  d'1-- | % 24
  \break
  \mark \default r4 bes'4-. r4 bes'4-. | % 25
  r4 bes'4-. r4 bes'4-. | % 26
  r4 c''4-. r4 c''4-. | % 27
  r4 c''4-. r4 c''4-. | % 28
  r4 c''4-.\> r4 c''4-. | % 29
  r4 c''4-. r4 c''4-. | % 30
  r4 bes'4-.^\markup { \italic "rit." } r4 bes'4-. | % 31
  r4 bes'4-.\!\mp r4 bes'4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Ob. 2" } { \clef "treble" \time 4/4 \key ees \major \mark \default bes'4--\mp bes'2-- bes'4-- | % 1
  bes'4-- bes'2-- bes'4-- | % 2
  c''4-- c''2-- c''4-- | % 3
  c''4-- c''2-- c''4-- | % 4
  bes'4-- bes'2-- bes'4-- | % 5
  bes'4-- bes'2-- bes'4-- | % 6
  bes'4-- bes'2-- bes'4-- | % 7
  bes'4-- bes'2-- bes'4-- | % 8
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
  \mark \default bes'1--\f | % 17
  bes'1-- | % 18
  bes'1-- | % 19
  bes'1-- | % 20
  c''1-- | % 21
  c''1-- | % 22
  f'1-- | % 23
  f'1-- | % 24
  \break
  \mark \default r4 g'4-. r4 g'4-. | % 25
  r4 g'4-. r4 g'4-. | % 26
  r4 f'4-. r4 f'4-. | % 27
  r4 ees'4-. r4 ees'4-. | % 28
  r4 ees'4-.\> r4 ees'4-. | % 29
  r4 f'4-. r4 f'4-. | % 30
  r4 f'4-.^\markup { \italic "rit." } r4 f'4-. | % 31
  r4 g'4-.\!\mp r4 g'4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bsn. 1" } { \clef "bass" \time 4/4 \key ees \major \mark \default bes,4--\mp bes,2-- bes,4-- | % 1
  bes,4-- bes,2-- bes,4-- | % 2
  c4-- c2-- c4-- | % 3
  c4-- c2-- c4-- | % 4
  bes,4-- bes,2-- bes,4-- | % 5
  bes,4-- bes,2-- bes,4-- | % 6
  bes,4-- bes,2-- bes,4-- | % 7
  bes,4-- bes,2-- bes,4-- | % 8
  \break
  \mark \default g4 g4 g2 | % 9
  aes1 | % 10
  f4 f4 f2 | % 11
  bes1 | % 12
  bes4\< bes4 bes2 | % 13
  aes4 aes4 aes2 | % 14
  aes4 aes4 aes2 | % 15
  bes1\! | % 16
  \break
  \mark \default bes1--\f | % 17
  bes1-- | % 18
  bes1-- | % 19
  bes1-- | % 20
  c'1-- | % 21
  c'1-- | % 22
  f1-- | % 23
  f1-- | % 24
  \break
  \mark \default r4 bes,4-. r4 bes,4-. | % 25
  r4 bes,4-. r4 bes,4-. | % 26
  r4 c4-. r4 c4-. | % 27
  r4 c4-. r4 c4-. | % 28
  r4 c4-.\> r4 c4-. | % 29
  r4 c4-. r4 c4-. | % 30
  r4 bes,4-.^\markup { \italic "rit." } r4 bes,4-. | % 31
  r4 bes,4-.\!\mp r4 bes,4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bsn. 2" } { \clef "bass" \time 4/4 \key ees \major \mark \default ees,2--\mp bes,2-- | % 1
  ees,2-- bes,2-- | % 2
  aes,2-- aes,2-- | % 3
  aes,2-- ees,2-- | % 4
  ees,2-- bes,2-- | % 5
  ees,2-- bes,2-- | % 6
  d,2-- f,2-- | % 7
  ees,2-- bes,2-- | % 8
  \break
  \mark \default ees,4 ees,4 ees,2 | % 9
  aes,1 | % 10
  d,4 d,4 d,2 | % 11
  bes,1 | % 12
  ees,4\< ees,4 ees,2 | % 13
  aes,4 aes,4 aes,2 | % 14
  f,4 f,4 f,2 | % 15
  bes,1\! | % 16
  \break
  \mark \default ees,4--\f g,4-- bes,4-- f,4-- | % 17
  ees,4-- bes,4-- bes,4-- f,4-- | % 18
  g,4-- bes,4-- d,4-- aes,4-- | % 19
  g,4-- d,4-- d,4-- aes,4-- | % 20
  ees,4-- ees,4-- g,4-- f,4-- | % 21
  aes,4-- ees,4-- ees,4-- bes,4-- | % 22
  aes,4-- aes,4-- aes,4-- bes,4-- | % 23
  bes,4-- f,4-- f,4-- bes,4-- | % 24
  \break
  \mark \default ees,4-. r4 bes,4-. r4 | % 25
  ees,4-. r4 bes,4-. r4 | % 26
  aes,4-. r4 aes,4-. r4 | % 27
  aes,4-. r4 ees,4-. r4 | % 28
  aes,4-.\> r4 ees,4-. r4 | % 29
  f,4-. r4 aes,4-. r4 | % 30
  d,4-.^\markup { \italic "rit." } r4 f,4-. r4 | % 31
  ees,4-.\!\mp r4 bes,4-. r4 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 1" } { \clef "treble" \time 4/4 \key ees \major \mark \default g'4\mp aes'4 bes'2 | % 1
  bes'1 | % 2
  f'4 g'4 aes'2 | % 3
  aes'1 | % 4
  g'2 bes'2 | % 5
  bes'1 | % 6
  bes'4 aes'4 f'2 | % 7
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
  \mark \default g'4\f aes'4 bes'2 | % 17
  bes'1 | % 18
  bes'4 c''4 d''2 | % 19
  d''1 | % 20
  c''4 d''4 ees''2 | % 21
  ees''1 | % 22
  c''4 bes'4 aes'2 | % 23
  bes'1 | % 24
  \break
  \mark \default r4 g'4-. r4 g'4-. | % 25
  r4 g'4-. r4 g'4-. | % 26
  r4 f'4-. r4 f'4-. | % 27
  r4 ees'4-. r4 ees'4-. | % 28
  r4 ees'4-.\> r4 ees'4-. | % 29
  r4 f'4-. r4 f'4-. | % 30
  r4 f'4-.^\markup { \italic "rit." } r4 f'4-. | % 31
  r4 g'4-.\!\mp r4 g'4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 2" } { \clef "treble" \time 4/4 \key ees \major \mark \default g'4--\mp g'2-- g'4-- | % 1
  g'4-- g'2-- g'4-- | % 2
  f'4-- f'2-- f'4-- | % 3
  ees'4-- ees'2-- ees'4-- | % 4
  ees'4-- ees'2-- ees'4-- | % 5
  g'4-- g'2-- g'4-- | % 6
  f'4-- f'2-- f'4-- | % 7
  g'4-- g'2-- g'4-- | % 8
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
  \mark \default g'1--\f | % 17
  g'1-- | % 18
  g'1-- | % 19
  g'1-- | % 20
  g'1-- | % 21
  ees'1-- | % 22
  f'1-- | % 23
  d'1-- | % 24
  \break
  \mark \default r4 bes'4-. r4 bes'4-. | % 25
  r4 bes'4-. r4 bes'4-. | % 26
  r4 c''4-. r4 c''4-. | % 27
  r4 c''4-. r4 c''4-. | % 28
  r4 c''4-.\> r4 c''4-. | % 29
  r4 c''4-. r4 c''4-. | % 30
  r4 bes'4-.^\markup { \italic "rit." } r4 bes'4-. | % 31
  r4 bes'4-.\!\mp r4 bes'4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 3" } { \clef "treble" \time 4/4 \key ees \major \mark \default bes4--\mp bes2-- bes4-- | % 1
  bes4-- bes2-- bes4-- | % 2
  c'4-- c'2-- c'4-- | % 3
  c'4-- c'2-- c'4-- | % 4
  bes4-- bes2-- bes4-- | % 5
  bes4-- bes2-- bes4-- | % 6
  bes4-- bes2-- bes4-- | % 7
  bes4-- bes2-- bes4-- | % 8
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
  \mark \default bes1--\f | % 17
  bes1-- | % 18
  bes1-- | % 19
  bes1-- | % 20
  c'1-- | % 21
  c'1-- | % 22
  f1-- | % 23
  f1-- | % 24
  \break
  \mark \default g2 aes2 | % 25
  bes1 | % 26
  f2 g2 | % 27
  aes1 | % 28
  c'4\> c'4 bes2 | % 29
  aes4 g4 f2 | % 30
  bes2^\markup { \italic "rit." } f2 | % 31
  ees1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "B. Cl." } { \clef "bass" \time 4/4 \key ees \major \mark \default bes,4--\mp bes,2-- bes,4-- | % 1
  bes,4-- bes,2-- bes,4-- | % 2
  c4-- c2-- c4-- | % 3
  c4-- c2-- c4-- | % 4
  bes,4-- bes,2-- bes,4-- | % 5
  bes,4-- bes,2-- bes,4-- | % 6
  bes,4-- bes,2-- bes,4-- | % 7
  bes,4-- bes,2-- bes,4-- | % 8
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
  \mark \default bes,1--\f | % 17
  bes,1-- | % 18
  bes,1-- | % 19
  bes,1-- | % 20
  c1-- | % 21
  c1-- | % 22
  f,1-- | % 23
  f,1-- | % 24
  \break
  \mark \default r4 bes,4-. r4 bes,4-. | % 25
  r4 bes,4-. r4 bes,4-. | % 26
  r4 c4-. r4 c4-. | % 27
  r4 c4-. r4 c4-. | % 28
  r4 c4-.\> r4 c4-. | % 29
  r4 c4-. r4 c4-. | % 30
  r4 bes,4-.^\markup { \italic "rit." } r4 bes,4-. | % 31
  r4 bes,4-.\!\mp r4 bes,4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "A. Sx. 1" } { \clef "treble" \time 4/4 \key ees \major \mark \default g'4--\mp g'2-- g'4-- | % 1
  g'4-- g'2-- g'4-- | % 2
  f'4-- f'2-- f'4-- | % 3
  ees'4-- ees'2-- ees'4-- | % 4
  ees'4-- ees'2-- ees'4-- | % 5
  g'4-- g'2-- g'4-- | % 6
  f'4-- f'2-- f'4-- | % 7
  g'4-- g'2-- g'4-- | % 8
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
  \mark \default ees'2--\f g'2-- | % 17
  g'4 g'4 g'2-- | % 18
  g'2-- bes'4 bes'4 | % 19
  bes'4 bes'4 bes'4 bes'4 | % 20
  g'1-- | % 21
  aes'4 aes'4 aes'4 aes'4 | % 22
  aes'4 aes'4 f'2-- | % 23
  f'2-- f'4 f'4 | % 24
  \break
  \mark \default r4 bes4-. r4 bes4-. | % 25
  r4 bes4-. r4 bes4-. | % 26
  r4 c'4-. r4 c'4-. | % 27
  r4 c'4-. r4 c'4-. | % 28
  r4 c'4-.\> r4 c'4-. | % 29
  r4 c'4-. r4 c'4-. | % 30
  r4 bes4-.^\markup { \italic "rit." } r4 bes4-. | % 31
  r4 bes4-.\!\mp r4 bes4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "A. Sx. 2" } { \clef "treble" \time 4/4 \key ees \major \mark \default bes4--\mp bes2-- bes4-- | % 1
  bes4-- bes2-- bes4-- | % 2
  c'4-- c'2-- c'4-- | % 3
  c'4-- c'2-- c'4-- | % 4
  bes4-- bes2-- bes4-- | % 5
  bes4-- bes2-- bes4-- | % 6
  bes4-- bes2-- bes4-- | % 7
  bes4-- bes2-- bes4-- | % 8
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
  \mark \default bes1--\f | % 17
  bes1-- | % 18
  bes1-- | % 19
  bes1-- | % 20
  c'1-- | % 21
  c'1-- | % 22
  f1-- | % 23
  f1-- | % 24
  \break
  \mark \default ees'4 ees'4 ees'4 ees'4 | % 25
  g'4 g'4 g'2-- | % 26
  aes'2-- aes'4 aes'4 | % 27
  ees'4 ees'4 ees'4 ees'4 | % 28
  ees'1--\> | % 29
  f'2-- aes'4 aes'4 | % 30
  f'4^\markup { \italic "rit." } f'4 f'2-- | % 31
  g'2--\!\mp g'4 g'4 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "T. Sx." } { \clef "treble_8" \time 4/4 \key ees \major \mark \default bes4--\mp bes2-- bes4-- | % 1
  bes4-- bes2-- bes4-- | % 2
  c'4-- c'2-- c'4-- | % 3
  c'4-- c'2-- c'4-- | % 4
  bes4-- bes2-- bes4-- | % 5
  bes4-- bes2-- bes4-- | % 6
  bes4-- bes2-- bes4-- | % 7
  bes4-- bes2-- bes4-- | % 8
  \break
  \mark \default g4 g4 g2 | % 9
  aes1 | % 10
  f4 f4 f2 | % 11
  bes1 | % 12
  bes4\< bes4 bes2 | % 13
  aes4 aes4 aes2 | % 14
  aes4 aes4 aes2 | % 15
  bes1\! | % 16
  \break
  \mark \default bes1--\f | % 17
  bes1-- | % 18
  bes1-- | % 19
  bes1-- | % 20
  c'1-- | % 21
  c'1-- | % 22
  f1-- | % 23
  f1-- | % 24
  \break
  \mark \default r4 bes4-. r4 bes4-. | % 25
  r4 bes4-. r4 bes4-. | % 26
  r4 c'4-. r4 c'4-. | % 27
  r4 c'4-. r4 c'4-. | % 28
  r4 c'4-.\> r4 c'4-. | % 29
  r4 c'4-. r4 c'4-. | % 30
  r4 bes4-.^\markup { \italic "rit." } r4 bes4-. | % 31
  r4 bes4-.\!\mp r4 bes4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "B. Sx." } { \clef "bass" \time 4/4 \key ees \major \mark \default ees,2--\mp bes,2-- | % 1
  ees,2-- bes,2-- | % 2
  aes,2-- aes,2-- | % 3
  aes,2-- ees,2-- | % 4
  ees,2-- bes,2-- | % 5
  ees,2-- bes,2-- | % 6
  d,2-- f,2-- | % 7
  ees,2-- bes,2-- | % 8
  \break
  \mark \default ees,4 ees,4 ees,2 | % 9
  aes,1 | % 10
  d,4 d,4 d,2 | % 11
  bes,1 | % 12
  ees,4\< ees,4 ees,2 | % 13
  aes,4 aes,4 aes,2 | % 14
  f,4 f,4 f,2 | % 15
  bes,1\! | % 16
  \break
  \mark \default ees,4--\f g,4-- bes,4-- f,4-- | % 17
  ees,4-- bes,4-- bes,4-- f,4-- | % 18
  g,4-- bes,4-- d,4-- aes,4-- | % 19
  g,4-- d,4-- d,4-- aes,4-- | % 20
  ees,4-- ees,4-- g,4-- f,4-- | % 21
  aes,4-- ees,4-- ees,4-- bes,4-- | % 22
  aes,4-- aes,4-- aes,4-- bes,4-- | % 23
  bes,4-- f,4-- f,4-- bes,4-- | % 24
  \break
  \mark \default ees,4-. r4 bes,4-. r4 | % 25
  ees,4-. r4 bes,4-. r4 | % 26
  aes,4-. r4 aes,4-. r4 | % 27
  aes,4-. r4 ees,4-. r4 | % 28
  aes,4-.\> r4 ees,4-. r4 | % 29
  f,4-. r4 aes,4-. r4 | % 30
  d,4-.^\markup { \italic "rit." } r4 f,4-. r4 | % 31
  ees,4-.\!\mp r4 bes,4-. r4 | % 32
 \bar "|." } >>
\new StaffGroup << \new Staff \with { instrumentName = "Tpt. 1" } { \clef "treble" \time 4/4 \key ees \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default c'4\mp c'4 c'2 | % 9
  c'1 | % 10
  f'4 f'4 f'2 | % 11
  f'1 | % 12
  ees'4\< ees'4 ees'2 | % 13
  c'4 c'4 c'2 | % 14
  c'4 c'4 c'2 | % 15
  d'1\! | % 16
  \break
  \mark \default g'4\f aes'4 bes'2 | % 17
  bes'1 | % 18
  bes'4 c''4 d''2 | % 19
  d''1 | % 20
  c''4 d''4 ees''2 | % 21
  ees''1 | % 22
  c''4 bes'4 aes'2 | % 23
  bes'1 | % 24
  \break
  \mark \default r4 g'4-. r4 g'4-. | % 25
  r4 g'4-. r4 g'4-. | % 26
  r4 f'4-. r4 f'4-. | % 27
  r4 ees'4-. r4 ees'4-. | % 28
  r4 ees'4-.\> r4 ees'4-. | % 29
  r4 f'4-. r4 f'4-. | % 30
  r4 f'4-.^\markup { \italic "rit." } r4 f'4-. | % 31
  r4 g'4-.\!\mp r4 g'4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tpt. 2" } { \clef "treble" \time 4/4 \key ees \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g'4\mp g'4 g'2 | % 9
  aes'1 | % 10
  f'4 f'4 f'2 | % 11
  bes'1 | % 12
  bes'4\< bes'4 bes'2 | % 13
  aes'4 aes'4 aes'2 | % 14
  aes'4 aes'4 aes'2 | % 15
  bes'1\! | % 16
  \break
  \mark \default g'1--\f | % 17
  g'1-- | % 18
  g'1-- | % 19
  g'1-- | % 20
  g'1-- | % 21
  ees'1-- | % 22
  f'1-- | % 23
  d'1-- | % 24
  \break
  \mark \default r4 bes'4-. r4 bes'4-. | % 25
  r4 bes'4-. r4 bes'4-. | % 26
  r4 c''4-. r4 c''4-. | % 27
  r4 c''4-. r4 c''4-. | % 28
  r4 c''4-.\> r4 c''4-. | % 29
  r4 c''4-. r4 c''4-. | % 30
  r4 bes'4-.^\markup { \italic "rit." } r4 bes'4-. | % 31
  r4 bes'4-.\!\mp r4 bes'4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tpt. 3" } { \clef "treble" \time 4/4 \key ees \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g'4\mp f'4 ees'2 | % 9
  ees'1 | % 10
  f'4 ees'4 d'2 | % 11
  d'1 | % 12
  g'4\< aes'4 bes'2 | % 13
  aes'4 bes'4 c''2 | % 14
  c''4 bes'4 aes'2 | % 15
  bes'1\! | % 16
  \break
  \mark \default bes'1--\f | % 17
  bes'1-- | % 18
  bes'1-- | % 19
  bes'1-- | % 20
  c''1-- | % 21
  c''1-- | % 22
  f'1-- | % 23
  f'1-- | % 24
  \break
  \mark \default g'2 aes'2 | % 25
  bes'1 | % 26
  f'2 g'2 | % 27
  aes'1 | % 28
  c''4\> c''4 bes'2 | % 29
  aes'4 g'4 f'2 | % 30
  bes'2^\markup { \italic "rit." } f'2 | % 31
  ees'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Hn. 1" } { \clef "treble" \time 4/4 \key ees \major \mark \default g'4--\mp g'2-- g'4-- | % 1
  g'4-- g'2-- g'4-- | % 2
  f'4-- f'2-- f'4-- | % 3
  ees'4-- ees'2-- ees'4-- | % 4
  ees'4-- ees'2-- ees'4-- | % 5
  g'4-- g'2-- g'4-- | % 6
  f'4-- f'2-- f'4-- | % 7
  g'4-- g'2-- g'4-- | % 8
  \break
  \mark \default g4 g4 g2 | % 9
  aes1 | % 10
  f4 f4 f2 | % 11
  bes1 | % 12
  bes4\< bes4 bes2 | % 13
  aes4 aes4 aes2 | % 14
  aes4 aes4 aes2 | % 15
  bes1\! | % 16
  \break
  \mark \default g'1--\f | % 17
  g'1-- | % 18
  g'1-- | % 19
  g'1-- | % 20
  g'1-- | % 21
  ees'1-- | % 22
  f'1-- | % 23
  d'1-- | % 24
  \break
  \mark \default r4 bes4-. r4 bes4-. | % 25
  r4 bes4-. r4 bes4-. | % 26
  r4 c'4-. r4 c'4-. | % 27
  r4 c'4-. r4 c'4-. | % 28
  r4 c'4-.\> r4 c'4-. | % 29
  r4 c'4-. r4 c'4-. | % 30
  r4 bes4-.^\markup { \italic "rit." } r4 bes4-. | % 31
  r4 bes4-.\!\mp r4 bes4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Hn. 2" } { \clef "treble" \time 4/4 \key ees \major \mark \default bes4--\mp bes2-- bes4-- | % 1
  bes4-- bes2-- bes4-- | % 2
  c'4-- c'2-- c'4-- | % 3
  c'4-- c'2-- c'4-- | % 4
  bes4-- bes2-- bes4-- | % 5
  bes4-- bes2-- bes4-- | % 6
  bes4-- bes2-- bes4-- | % 7
  bes4-- bes2-- bes4-- | % 8
  \break
  \mark \default c'4 c'4 c'2 | % 9
  c'1 | % 10
  f'4 f'4 f'2 | % 11
  f'1 | % 12
  ees'4\< ees'4 ees'2 | % 13
  c'4 c'4 c'2 | % 14
  c'4 c'4 c'2 | % 15
  d'1\! | % 16
  \break
  \mark \default bes1--\f | % 17
  bes1-- | % 18
  bes1-- | % 19
  bes1-- | % 20
  c'1-- | % 21
  c'1-- | % 22
  f1-- | % 23
  f1-- | % 24
  \break
  \mark \default r4 g'4-. r4 g'4-. | % 25
  r4 g'4-. r4 g'4-. | % 26
  r4 f'4-. r4 f'4-. | % 27
  r4 ees'4-. r4 ees'4-. | % 28
  r4 ees'4-.\> r4 ees'4-. | % 29
  r4 f'4-. r4 f'4-. | % 30
  r4 f'4-.^\markup { \italic "rit." } r4 f'4-. | % 31
  r4 g'4-.\!\mp r4 g'4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 1" } { \clef "bass" \time 4/4 \key ees \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default c4\mp c4 c2 | % 9
  c1 | % 10
  f4 f4 f2 | % 11
  f1 | % 12
  ees4\< ees4 ees2 | % 13
  c4 c4 c2 | % 14
  c4 c4 c2 | % 15
  d1\! | % 16
  \break
  \mark \default ees2--\f g2-- | % 17
  g4 g4 g2-- | % 18
  g2-- bes4 bes4 | % 19
  bes4 bes4 bes4 bes4 | % 20
  g1-- | % 21
  aes4 aes4 aes4 aes4 | % 22
  aes4 aes4 f2-- | % 23
  f2-- f4 f4 | % 24
  \break
  \mark \default ees4 ees4 ees4 ees4 | % 25
  g4 g4 g2-- | % 26
  aes2-- aes4 aes4 | % 27
  ees4 ees4 ees4 ees4 | % 28
  ees1--\> | % 29
  f2-- aes4 aes4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 2" } { \clef "bass" \time 4/4 \key ees \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g4\mp g4 g2 | % 9
  aes1 | % 10
  f4 f4 f2 | % 11
  bes1 | % 12
  bes4\< bes4 bes2 | % 13
  aes4 aes4 aes2 | % 14
  aes4 aes4 aes2 | % 15
  bes1\! | % 16
  \break
  \mark \default bes,1--\f | % 17
  bes,1-- | % 18
  bes,1-- | % 19
  bes,1-- | % 20
  c1-- | % 21
  c1-- | % 22
  f,1-- | % 23
  f,1-- | % 24
  \break
  \mark \default r4 bes,4-. r4 bes,4-. | % 25
  r4 bes,4-. r4 bes,4-. | % 26
  r4 c4-. r4 c4-. | % 27
  r4 c4-. r4 c4-. | % 28
  r4 c4-.\> r4 c4-. | % 29
  r4 c4-. r4 c4-. | % 30
  r4 bes,4-.^\markup { \italic "rit." } r4 bes,4-. | % 31
  r4 bes,4-.\!\mp r4 bes,4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 3" } { \clef "bass" \time 4/4 \key ees \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default ees4\mp ees4 ees2 | % 9
  aes1 | % 10
  d4 d4 d2 | % 11
  bes1 | % 12
  ees4\< ees4 ees2 | % 13
  aes4 aes4 aes2 | % 14
  f4 f4 f2 | % 15
  bes1\! | % 16
  \break
  \mark \default ees4--\f g4-- bes4-- f4-- | % 17
  ees4-- bes4-- bes4-- f4-- | % 18
  g4-- bes4-- d4-- aes4-- | % 19
  g4-- d4-- d4-- aes4-- | % 20
  ees4-- ees4-- g4-- f4-- | % 21
  aes4-- ees4-- ees4-- bes4-- | % 22
  aes4-- aes4-- aes4-- bes4-- | % 23
  bes4-- f4-- f4-- bes4-- | % 24
  \break
  \mark \default ees4-. r4 bes4-. r4 | % 25
  ees4-. r4 bes4-. r4 | % 26
  aes4-. r4 aes4-. r4 | % 27
  aes4-. r4 ees4-. r4 | % 28
  aes4-.\> r4 ees4-. r4 | % 29
  f4-. r4 aes4-. r4 | % 30
  d4-.^\markup { \italic "rit." } r4 f4-. r4 | % 31
  ees4-.\!\mp r4 bes4-. r4 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Euph." } { \clef "bass" \time 4/4 \key ees \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g4\mp g4 g2 | % 9
  aes1 | % 10
  f4 f4 f2 | % 11
  bes1 | % 12
  bes4\< bes4 bes2 | % 13
  aes4 aes4 aes2 | % 14
  aes4 aes4 aes2 | % 15
  bes1\! | % 16
  \break
  \mark \default ees2--\f g2-- | % 17
  g4 g4 g2-- | % 18
  g2-- bes4 bes4 | % 19
  bes4 bes4 bes4 bes4 | % 20
  g1-- | % 21
  aes4 aes4 aes4 aes4 | % 22
  aes4 aes4 f2-- | % 23
  f2-- f4 f4 | % 24
  \break
  \mark \default ees4 ees4 ees4 ees4 | % 25
  g4 g4 g2-- | % 26
  aes2-- aes4 aes4 | % 27
  ees4 ees4 ees4 ees4 | % 28
  ees1--\> | % 29
  f2-- aes4 aes4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Euph. TC" } { \clef "bass" \time 4/4 \key ees \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g4\mp g4 g2 | % 9
  aes1 | % 10
  f4 f4 f2 | % 11
  bes1 | % 12
  bes4\< bes4 bes2 | % 13
  aes4 aes4 aes2 | % 14
  aes4 aes4 aes2 | % 15
  bes1\! | % 16
  \break
  \mark \default ees2--\f g2-- | % 17
  g4 g4 g2-- | % 18
  g2-- bes4 bes4 | % 19
  bes4 bes4 bes4 bes4 | % 20
  g1-- | % 21
  aes4 aes4 aes4 aes4 | % 22
  aes4 aes4 f2-- | % 23
  f2-- f4 f4 | % 24
  \break
  \mark \default ees4 ees4 ees4 ees4 | % 25
  g4 g4 g2-- | % 26
  aes2-- aes4 aes4 | % 27
  ees4 ees4 ees4 ees4 | % 28
  ees1--\> | % 29
  f2-- aes4 aes4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tuba" } { \clef "bass" \time 4/4 \key ees \major \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default ees,4\mp ees,4 ees,2 | % 9
  aes,1 | % 10
  d,4 d,4 d,2 | % 11
  bes,1 | % 12
  ees,4\< ees,4 ees,2 | % 13
  aes,4 aes,4 aes,2 | % 14
  f,4 f,4 f,2 | % 15
  bes,1\! | % 16
  \break
  \mark \default ees,4--\f g,4-- bes,4-- f,4-- | % 17
  ees,4-- bes,4-- bes,4-- f,4-- | % 18
  g,4-- bes,4-- d,4-- aes,4-- | % 19
  g,4-- d,4-- d,4-- aes,4-- | % 20
  ees,4-- ees,4-- g,4-- f,4-- | % 21
  aes,4-- ees,4-- ees,4-- bes,4-- | % 22
  aes,4-- aes,4-- aes,4-- bes,4-- | % 23
  bes,4-- f,4-- f,4-- bes,4-- | % 24
  \break
  \mark \default ees,4-. r4 bes,4-. r4 | % 25
  ees,4-. r4 bes,4-. r4 | % 26
  aes,4-. r4 aes,4-. r4 | % 27
  aes,4-. r4 ees,4-. r4 | % 28
  aes,4-.\> r4 ees,4-. r4 | % 29
  f,4-. r4 aes,4-. r4 | % 30
  d,4-.^\markup { \italic "rit." } r4 f,4-. r4 | % 31
  ees,4-.\!\mp r4 bes,4-. r4 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bass" } { \clef "bass" \time 4/4 \key ees \major \mark \default ees,2--\mp bes,2-- | % 1
  ees,2-- bes,2-- | % 2
  aes,2-- aes,2-- | % 3
  aes,2-- ees,2-- | % 4
  ees,2-- bes,2-- | % 5
  ees,2-- bes,2-- | % 6
  d,2-- f,2-- | % 7
  ees,2-- bes,2-- | % 8
  \break
  \mark \default ees,4 ees,4 ees,2 | % 9
  aes,1 | % 10
  d,4 d,4 d,2 | % 11
  bes,1 | % 12
  ees,4\< ees,4 ees,2 | % 13
  aes,4 aes,4 aes,2 | % 14
  f,4 f,4 f,2 | % 15
  bes,1\! | % 16
  \break
  \mark \default ees,4--\f g,4-- bes,4-- f,4-- | % 17
  ees,4-- bes,4-- bes,4-- f,4-- | % 18
  g,4-- bes,4-- d,4-- aes,4-- | % 19
  g,4-- d,4-- d,4-- aes,4-- | % 20
  ees,4-- ees,4-- g,4-- f,4-- | % 21
  aes,4-- ees,4-- ees,4-- bes,4-- | % 22
  aes,4-- aes,4-- aes,4-- bes,4-- | % 23
  bes,4-- f,4-- f,4-- bes,4-- | % 24
  \break
  \mark \default ees,4-. r4 bes,4-. r4 | % 25
  ees,4-. r4 bes,4-. r4 | % 26
  aes,4-. r4 aes,4-. r4 | % 27
  aes,4-. r4 ees,4-. r4 | % 28
  aes,4-.\> r4 ees,4-. r4 | % 29
  f,4-. r4 aes,4-. r4 | % 30
  d,4-.^\markup { \italic "rit." } r4 f,4-. r4 | % 31
  ees,4-.\!\mp r4 bes,4-. r4 | % 32
 \bar "|." } >>
\new StaffGroup << \new Staff \with { instrumentName = "Timp." } { \clef "bass" \time 4/4 \mark \default ees1--\mp | % 1
  R1*4/4 | % 2
  ees1-- | % 3
  R1*4/4 | % 4
  ees1-- | % 5
  R1*4/4 | % 6
  bes,1-- | % 7
  ees1-- | % 8
  \break
  \mark \default ees1-- | % 9
  R1*4/4 | % 10
  bes,1-- | % 11
  R1*4/4 | % 12
  ees1--\< | % 13
  R1*4/4 | % 14
  ees1-- | % 15
  bes,1--\! | % 16
  \break
  \mark \default ees1--\f | % 17
  R1*4/4 | % 18
  bes,1-- | % 19
  R1*4/4 | % 20
  ees1-- | % 21
  R1*4/4 | % 22
  ees1-- | % 23
  bes,1-- | % 24
  \break
  \mark \default ees1-- | % 25
  R1*4/4 | % 26
  ees1-- | % 27
  R1*4/4 | % 28
  ees1--\> | % 29
  R1*4/4 | % 30
  bes,1--^\markup { \italic "rit." } | % 31
  ees1--\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Mal." } { \clef "treble" \time 4/4 \key ees \major \mark \default g''4-.\mp ees''2-- g'4-. | % 1
  g''4-. ees''2-- g'4-. | % 2
  aes''4-. f''2-- aes'4-. | % 3
  aes''4-. ees''2-- aes'4-. | % 4
  g''4-. ees''2-- g'4-. | % 5
  g''4-. ees''2-- g'4-. | % 6
  bes'4-. f''2-- d''4-. | % 7
  g''4-. ees''2-- g'4-. | % 8
  \break
  \mark \default g''4-- r4 ees''4-- r4 | % 9
  aes'4-- r4 aes''4-- r4 | % 10
  bes'4-- r4 f''4-- r4 | % 11
  d''4-- r4 bes'4-- r4 | % 12
  g''4--\< r4 ees''4-- r4 | % 13
  aes'4-- r4 aes''4-- r4 | % 14
  aes''4-- r4 f''4-- r4 | % 15
  d''4--\! r4 bes'4-- r4 | % 16
  \break
  \mark \default g'4--\f bes'4-- ees''4-- g''4-- | % 17
  g''4-- ees''4-- bes'4-- g'4-- | % 18
  g'4-- bes'4-- d''4-- g''4-- | % 19
  g''4-- d''4-- bes'4-- g'4-- | % 20
  g'4-- c''4-- ees''4-- g''4-- | % 21
  aes''4-- ees''4-- c''4-- aes'4-- | % 22
  aes'4-- c''4-- f''4-- aes''4-- | % 23
  bes'4-- f''4-- d''4-- bes'4-- | % 24
  \break
  \mark \default r4 ees''4-. r4 g''4-. | % 25
  r4 g''4-. r4 ees''4-. | % 26
  r4 f''4-. r4 aes''4-. | % 27
  r4 aes''4-. r4 ees''4-. | % 28
  r4 ees''4-.\> r4 aes''4-. | % 29
  r4 aes''4-. r4 f''4-. | % 30
  r4 f''4-.^\markup { \italic "rit." } r4 bes'4-. | % 31
  r4 g''4-.\!\mp r4 ees''4-. | % 32
 \bar "|." }
\new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = "S.D./B.D./Aux" } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\f sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4 r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8 sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4 r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >> >> >> } }

\bookpart { \header { title = "No. 10"  footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \header { piece = "No. 10" opus = "Aim each short note at the long note it leads to, and let the long note sing. The music grows to its loudest point in the third phrase and then settles into the ending: pace your volume." } << \new StaffGroup << \new Staff \with { instrumentName = "Fl. 1" } { \clef "treble" \time 4/4 \key bes \major \tempo "Moderato" 4 = 96 \mark \default f'4\mp ees'4 d'2 | % 1
  ees'2 g'4 f'4 | % 2
  g'4 f'4 ees'2 | % 3
  f'2 a'4 g'4 | % 4
  f'2 d'2 | % 5
  ees'2 g'4 f'4 | % 6
  f'4 a'4 c''2 | % 7
  bes'1 | % 8
  \break
  \mark \default f''4 g''4 a''2 | % 9
  g''2 ees''4 f''4 | % 10
  ees''4 f''4 g''2 | % 11
  f''2 d''4 ees''4 | % 12
  f''4\< ees''4 d''2 | % 13
  g''4 f''4 ees''2 | % 14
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
  c''2 c''2 | % 27
  c''1 | % 28
  d''4\> d''4 d''2 | % 29
  c''4 c''4 c''2 | % 30
  c''2^\markup { \italic "rit." } c''2 | % 31
  d''1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Fl. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default d''1--\mp | % 1
  ees''1-- | % 2
  c''1-- | % 3
  c''1-- | % 4
  d''1-- | % 5
  c''1-- | % 6
  c''1-- | % 7
  d''1-- | % 8
  \break
  \mark \default f''2-- f''2-- | % 9
  ees''2-- ees''2-- | % 10
  ees''2-- ees''2-- | % 11
  d''2-- d''2-- | % 12
  d''2--\< d''2-- | % 13
  ees''2-- ees''2-- | % 14
  c''2-- c''2-- | % 15
  c''2--\! c''2-- | % 16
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
  \mark \default f'2\f ees'2 | % 25
  d'1 | % 26
  ees'2 d'2 | % 27
  c'1 | % 28
  g'4\> g'4 f'2 | % 29
  ees'4 g'4 c''2 | % 30
  f'2^\markup { \italic "rit." } c''2 | % 31
  bes'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Ob. 1" } { \clef "treble" \time 4/4 \key bes \major \mark \default d''1--\mp | % 1
  ees''1-- | % 2
  c''1-- | % 3
  c''1-- | % 4
  d''1-- | % 5
  c''1-- | % 6
  c''1-- | % 7
  d''1-- | % 8
  \break
  \mark \default f'2-- f'2-- | % 9
  ees'2-- ees'2-- | % 10
  ees'2-- ees'2-- | % 11
  d'2-- d'2-- | % 12
  d'2--\< d'2-- | % 13
  ees'2-- ees'2-- | % 14
  c'2-- c'2-- | % 15
  c'2--\! c'2-- | % 16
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
  \mark \default f'2\f f'2 | % 25
  g'1 | % 26
  g'2 g'2 | % 27
  a'1 | % 28
  g'4\> g'4 g'2 | % 29
  g'4 g'4 g'2 | % 30
  f'2^\markup { \italic "rit." } f'2 | % 31
  f'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Ob. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default f'1--\mp | % 1
  g'1-- | % 2
  g'1-- | % 3
  a'1-- | % 4
  bes'1-- | % 5
  g'1-- | % 6
  f'1-- | % 7
  f'1-- | % 8
  \break
  \mark \default r4 a'2-- a'4-- | % 9
  r4 g'2-- g'4-- | % 10
  r4 g'2-- g'4-- | % 11
  r4 bes'2-- bes'4-- | % 12
  r4 bes'2--\< bes'4-- | % 13
  r4 g'2-- g'4-- | % 14
  r4 g'2-- g'4-- | % 15
  r4 a'2--\! a'4-- | % 16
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
  c''2 c''2 | % 27
  c''1 | % 28
  d''4\> d''4 d''2 | % 29
  c''4 c''4 c''2 | % 30
  c''2^\markup { \italic "rit." } c''2 | % 31
  d''1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bsn. 1" } { \clef "bass" \time 4/4 \key bes \major \mark \default f1--\mp | % 1
  g1-- | % 2
  g1-- | % 3
  a1-- | % 4
  bes1-- | % 5
  g1-- | % 6
  f1-- | % 7
  f1-- | % 8
  \break
  \mark \default r4 a2-- a4-- | % 9
  r4 g2-- g4-- | % 10
  r4 g2-- g4-- | % 11
  r4 bes2-- bes4-- | % 12
  r4 bes2--\< bes4-- | % 13
  r4 g2-- g4-- | % 14
  r4 g2-- g4-- | % 15
  r4 a2--\! a4-- | % 16
  \break
  \mark \default r4 f4-.\f r4 f4-. | % 17
  r4 g4-. r4 g4-. | % 18
  r4 f4-. r4 f4-. | % 19
  r4 bes4-. r4 bes4-. | % 20
  r4 g4-. r4 g4-. | % 21
  r4 f4-. r4 f4-. | % 22
  r4 g4-. r4 g4-. | % 23
  r4 a4-. r4 a4-. | % 24
  \break
  \mark \default f2 f2 | % 25
  g1 | % 26
  g2 g2 | % 27
  a1 | % 28
  g4\> g4 g2 | % 29
  g4 g4 g2 | % 30
  f2^\markup { \italic "rit." } f2 | % 31
  f1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bsn. 2" } { \clef "bass" \time 4/4 \key bes \major \mark \default bes,4--\mp d,4-- f,4-- bes,4-- | % 1
  ees,4-- bes,4-- bes,4-- f,4-- | % 2
  ees,4-- ees,4-- g,4-- f,4-- | % 3
  f,4-- a,4-- a,4-- g,4-- | % 4
  bes,4-- d,4-- f,4-- bes,4-- | % 5
  ees,4-- g,4-- g,4-- f,4-- | % 6
  a,4-- a,4-- a,4-- bes,4-- | % 7
  bes,4-- f,4-- f,4-- bes,4-- | % 8
  \break
  \mark \default d,1-- | % 9
  ees,1-- | % 10
  ees,1-- | % 11
  bes,1-- | % 12
  bes,1--\< | % 13
  ees,1-- | % 14
  ees,1-- | % 15
  f,1--\! | % 16
  \break
  \mark \default bes,4-.\f r4 f,4-. r4 | % 17
  ees,4-. r4 bes,4-. r4 | % 18
  d,4-. r4 a,4-. r4 | % 19
  g,4-. r4 d,4-. r4 | % 20
  ees,4-. r4 bes,4-. r4 | % 21
  f,4-. r4 a,4-. r4 | % 22
  ees,4-. r4 g,4-. r4 | % 23
  f,4-. r4 a,4-. r4 | % 24
  \break
  \mark \default bes,2 bes,2 | % 25
  bes,1 | % 26
  ees,2 ees,2 | % 27
  f,1 | % 28
  bes,4\> bes,4 bes,2 | % 29
  ees,4 ees,4 ees,2 | % 30
  a,2^\markup { \italic "rit." } a,2 | % 31
  bes,1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 1" } { \clef "treble" \time 4/4 \key bes \major \mark \default f'4\mp ees'4 d'2 | % 1
  ees'2 g'4 f'4 | % 2
  g'4 f'4 ees'2 | % 3
  f'2 a'4 g'4 | % 4
  f'2 d'2 | % 5
  ees'2 g'4 f'4 | % 6
  f'4 a'4 c''2 | % 7
  bes'1 | % 8
  \break
  \mark \default f'4 g'4 a'2 | % 9
  g'2 ees'4 f'4 | % 10
  ees'4 f'4 g'2 | % 11
  f'2 d'4 ees'4 | % 12
  f'4\< ees'4 d'2 | % 13
  g'4 f'4 ees'2 | % 14
  g'4 f'4 ees'2 | % 15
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
  \mark \default d''2\f d''2 | % 25
  d''1 | % 26
  c''2 c''2 | % 27
  c''1 | % 28
  d''4\> d''4 d''2 | % 29
  c''4 c''4 c''2 | % 30
  c''2^\markup { \italic "rit." } c''2 | % 31
  d''1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default d''1--\mp | % 1
  ees''1-- | % 2
  c''1-- | % 3
  c''1-- | % 4
  d''1-- | % 5
  c''1-- | % 6
  c''1-- | % 7
  d''1-- | % 8
  \break
  \mark \default f'2-- f'2-- | % 9
  ees'2-- ees'2-- | % 10
  ees'2-- ees'2-- | % 11
  d'2-- d'2-- | % 12
  d'2--\< d'2-- | % 13
  ees'2-- ees'2-- | % 14
  c'2-- c'2-- | % 15
  c'2--\! c'2-- | % 16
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
  \mark \default f'2\f f'2 | % 25
  g'1 | % 26
  g'2 g'2 | % 27
  a'1 | % 28
  g'4\> g'4 g'2 | % 29
  g'4 g'4 g'2 | % 30
  f'2^\markup { \italic "rit." } f'2 | % 31
  f'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 3" } { \clef "treble" \time 4/4 \key bes \major \mark \default f1--\mp | % 1
  g1-- | % 2
  g1-- | % 3
  a1-- | % 4
  bes1-- | % 5
  g1-- | % 6
  f1-- | % 7
  f1-- | % 8
  \break
  \mark \default r4 a2-- a4-- | % 9
  r4 g2-- g4-- | % 10
  r4 g2-- g4-- | % 11
  r4 bes2-- bes4-- | % 12
  r4 bes2--\< bes4-- | % 13
  r4 g2-- g4-- | % 14
  r4 g2-- g4-- | % 15
  r4 a2--\! a4-- | % 16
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
  \mark \default f'2\f ees'2 | % 25
  d'1 | % 26
  ees'2 d'2 | % 27
  c'1 | % 28
  g'4\> g'4 f'2 | % 29
  ees'4 g'4 c''2 | % 30
  f'2^\markup { \italic "rit." } c''2 | % 31
  bes'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "B. Cl." } { \clef "bass" \time 4/4 \key bes \major \mark \default f1--\mp | % 1
  g1-- | % 2
  g1-- | % 3
  a1-- | % 4
  bes1-- | % 5
  g1-- | % 6
  f1-- | % 7
  f1-- | % 8
  \break
  \mark \default r4 a2-- a4-- | % 9
  r4 g2-- g4-- | % 10
  r4 g2-- g4-- | % 11
  r4 bes2-- bes4-- | % 12
  r4 bes2--\< bes4-- | % 13
  r4 g2-- g4-- | % 14
  r4 g2-- g4-- | % 15
  r4 a2--\! a4-- | % 16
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
  \mark \default f2\f f2 | % 25
  g1 | % 26
  g2 g2 | % 27
  a1 | % 28
  g4\> g4 g2 | % 29
  g4 g4 g2 | % 30
  f2^\markup { \italic "rit." } f2 | % 31
  f1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "A. Sx. 1" } { \clef "treble" \time 4/4 \key bes \major \mark \default d'1--\mp | % 1
  ees'1-- | % 2
  c'1-- | % 3
  c'1-- | % 4
  d'1-- | % 5
  c'1-- | % 6
  c'1-- | % 7
  d'1-- | % 8
  \break
  \mark \default a'2-- f'2-- | % 9
  ees'1-- | % 10
  g'2-- bes'4 bes'4 | % 11
  bes'4 bes'4 bes'2-- | % 12
  bes'1--\< | % 13
  bes'2-- g'4 g'4 | % 14
  ees'4 ees'4 g'2-- | % 15
  a'2--\! a'4 a'4 | % 16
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
  \mark \default f'2\f f'2 | % 25
  g'1 | % 26
  g'2 g'2 | % 27
  a'1 | % 28
  g'4\> g'4 g'2 | % 29
  g'4 g'4 g'2 | % 30
  f'2^\markup { \italic "rit." } f'2 | % 31
  f'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "A. Sx. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default f'1--\mp | % 1
  g'1-- | % 2
  g'1-- | % 3
  a'1-- | % 4
  bes'1-- | % 5
  g'1-- | % 6
  f'1-- | % 7
  f'1-- | % 8
  \break
  \mark \default r4 a2-- a4-- | % 9
  r4 g2-- g4-- | % 10
  r4 g2-- g4-- | % 11
  r4 bes2-- bes4-- | % 12
  r4 bes2--\< bes4-- | % 13
  r4 g2-- g4-- | % 14
  r4 g2-- g4-- | % 15
  r4 a2--\! a4-- | % 16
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
  \mark \default f'4\f f'4 f'4 f'4 | % 25
  bes'4 bes'4 bes'2-- | % 26
  g'2-- ees'4 ees'4 | % 27
  a'4 a'4 a'4 a'4 | % 28
  bes'1--\> | % 29
  g'2-- g'4 g'4 | % 30
  a'4^\markup { \italic "rit." } a'4 a'2-- | % 31
  f'2--\!\mp f'4 f'4 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "T. Sx." } { \clef "treble_8" \time 4/4 \key bes \major \mark \default f1--\mp | % 1
  g1-- | % 2
  g1-- | % 3
  a1-- | % 4
  bes1-- | % 5
  g1-- | % 6
  f1-- | % 7
  f1-- | % 8
  \break
  \mark \default r4 a2-- a4-- | % 9
  r4 g2-- g4-- | % 10
  r4 g2-- g4-- | % 11
  r4 bes2-- bes4-- | % 12
  r4 bes2--\< bes4-- | % 13
  r4 g2-- g4-- | % 14
  r4 g2-- g4-- | % 15
  r4 a2--\! a4-- | % 16
  \break
  \mark \default r4 f4-.\f r4 f4-. | % 17
  r4 g4-. r4 g4-. | % 18
  r4 f4-. r4 f4-. | % 19
  r4 bes4-. r4 bes4-. | % 20
  r4 g4-. r4 g4-. | % 21
  r4 f4-. r4 f4-. | % 22
  r4 g4-. r4 g4-. | % 23
  r4 a4-. r4 a4-. | % 24
  \break
  \mark \default f2 f2 | % 25
  g1 | % 26
  g2 g2 | % 27
  a1 | % 28
  g4\> g4 g2 | % 29
  g4 g4 g2 | % 30
  f2^\markup { \italic "rit." } f2 | % 31
  f1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "B. Sx." } { \clef "bass" \time 4/4 \key bes \major \mark \default bes,4--\mp d,4-- f,4-- bes,4-- | % 1
  ees,4-- bes,4-- bes,4-- f,4-- | % 2
  ees,4-- ees,4-- g,4-- f,4-- | % 3
  f,4-- a,4-- a,4-- g,4-- | % 4
  bes,4-- d,4-- f,4-- bes,4-- | % 5
  ees,4-- g,4-- g,4-- f,4-- | % 6
  a,4-- a,4-- a,4-- bes,4-- | % 7
  bes,4-- f,4-- f,4-- bes,4-- | % 8
  \break
  \mark \default d,1-- | % 9
  ees,1-- | % 10
  ees,1-- | % 11
  bes,1-- | % 12
  bes,1--\< | % 13
  ees,1-- | % 14
  ees,1-- | % 15
  f,1--\! | % 16
  \break
  \mark \default bes,4-.\f r4 f,4-. r4 | % 17
  ees,4-. r4 bes,4-. r4 | % 18
  d,4-. r4 a,4-. r4 | % 19
  g,4-. r4 d,4-. r4 | % 20
  ees,4-. r4 bes,4-. r4 | % 21
  f,4-. r4 a,4-. r4 | % 22
  ees,4-. r4 g,4-. r4 | % 23
  f,4-. r4 a,4-. r4 | % 24
  \break
  \mark \default bes,2 bes,2 | % 25
  bes,1 | % 26
  ees,2 ees,2 | % 27
  f,1 | % 28
  bes,4\> bes,4 bes,2 | % 29
  ees,4 ees,4 ees,2 | % 30
  a,2^\markup { \italic "rit." } a,2 | % 31
  bes,1\!\mp | % 32
 \bar "|." } >>
\new StaffGroup << \new Staff \with { instrumentName = "Tpt. 1" } { \clef "treble" \time 4/4 \key bes \major \mark \default f'4\mp ees'4 d'2 | % 1
  ees'2 g'4 f'4 | % 2
  g'4 f'4 ees'2 | % 3
  f'2 a'4 g'4 | % 4
  f'2 d'2 | % 5
  ees'2 g'4 f'4 | % 6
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
  \mark \default f'4\f ees'4 d'2 | % 17
  ees'2 g'4 f'4 | % 18
  a'4 g'4 f'2 | % 19
  g'2 bes'4 a'4 | % 20
  bes'4 a'4 g'2 | % 21
  a'2 c''4 bes'4 | % 22
  g'4 f'4 ees'2 | % 23
  f'1 | % 24
  \break
  \mark \default d''2 d''2 | % 25
  d''1 | % 26
  c''2 c''2 | % 27
  c''1 | % 28
  d''4\> d''4 d''2 | % 29
  c''4 c''4 c''2 | % 30
  c''2^\markup { \italic "rit." } c''2 | % 31
  d''1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tpt. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default d''1--\mp | % 1
  ees''1-- | % 2
  c''1-- | % 3
  c''1-- | % 4
  d''1-- | % 5
  c''1-- | % 6
  c''1-- | % 7
  d''1-- | % 8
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
  \mark \default r4 d'4-.\f r4 d'4-. | % 17
  r4 ees'4-. r4 ees'4-. | % 18
  r4 f'4-. r4 f'4-. | % 19
  r4 d'4-. r4 d'4-. | % 20
  r4 ees'4-. r4 ees'4-. | % 21
  r4 c'4-. r4 c'4-. | % 22
  r4 c'4-. r4 c'4-. | % 23
  r4 c'4-. r4 c'4-. | % 24
  \break
  \mark \default f'2 f'2 | % 25
  g'1 | % 26
  g'2 g'2 | % 27
  a'1 | % 28
  g'4\> g'4 g'2 | % 29
  g'4 g'4 g'2 | % 30
  f'2^\markup { \italic "rit." } f'2 | % 31
  f'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tpt. 3" } { \clef "treble" \time 4/4 \key bes \major \mark \default f'1--\mp | % 1
  g'1-- | % 2
  g'1-- | % 3
  a'1-- | % 4
  bes'1-- | % 5
  g'1-- | % 6
  f'1-- | % 7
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
  \mark \default r4 f'4-.\f r4 f'4-. | % 17
  r4 g'4-. r4 g'4-. | % 18
  r4 f'4-. r4 f'4-. | % 19
  r4 bes'4-. r4 bes'4-. | % 20
  r4 g'4-. r4 g'4-. | % 21
  r4 f'4-. r4 f'4-. | % 22
  r4 g'4-. r4 g'4-. | % 23
  r4 a'4-. r4 a'4-. | % 24
  \break
  \mark \default f'2 ees'2 | % 25
  d'1 | % 26
  ees'2 d'2 | % 27
  c'1 | % 28
  g'4\> g'4 f'2 | % 29
  ees'4 g'4 c''2 | % 30
  f'2^\markup { \italic "rit." } c''2 | % 31
  bes'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Hn. 1" } { \clef "treble" \time 4/4 \key bes \major \mark \default d'1--\mp | % 1
  ees'1-- | % 2
  c'1-- | % 3
  c'1-- | % 4
  d'1-- | % 5
  c'1-- | % 6
  c'1-- | % 7
  d'1-- | % 8
  \break
  \mark \default f'2-- f'2-- | % 9
  ees'2-- ees'2-- | % 10
  ees'2-- ees'2-- | % 11
  d'2-- d'2-- | % 12
  d'2--\< d'2-- | % 13
  ees'2-- ees'2-- | % 14
  c'2-- c'2-- | % 15
  c'2--\! c'2-- | % 16
  \break
  \mark \default r4 d'4-.\f r4 d'4-. | % 17
  r4 ees'4-. r4 ees'4-. | % 18
  r4 f'4-. r4 f'4-. | % 19
  r4 d'4-. r4 d'4-. | % 20
  r4 ees'4-. r4 ees'4-. | % 21
  r4 c'4-. r4 c'4-. | % 22
  r4 c'4-. r4 c'4-. | % 23
  r4 c'4-. r4 c'4-. | % 24
  \break
  \mark \default f2 f2 | % 25
  g1 | % 26
  g2 g2 | % 27
  a1 | % 28
  g4\> g4 g2 | % 29
  g4 g4 g2 | % 30
  f2^\markup { \italic "rit." } f2 | % 31
  f1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Hn. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default f1--\mp | % 1
  g1-- | % 2
  g1-- | % 3
  a1-- | % 4
  bes1-- | % 5
  g1-- | % 6
  f1-- | % 7
  f1-- | % 8
  \break
  \mark \default r4 a2-- a4-- | % 9
  r4 g2-- g4-- | % 10
  r4 g2-- g4-- | % 11
  r4 bes2-- bes4-- | % 12
  r4 bes2--\< bes4-- | % 13
  r4 g2-- g4-- | % 14
  r4 g2-- g4-- | % 15
  r4 a2--\! a4-- | % 16
  \break
  \mark \default r4 f4-.\f r4 f4-. | % 17
  r4 g4-. r4 g4-. | % 18
  r4 f4-. r4 f4-. | % 19
  r4 bes4-. r4 bes4-. | % 20
  r4 g4-. r4 g4-. | % 21
  r4 f4-. r4 f4-. | % 22
  r4 g4-. r4 g4-. | % 23
  r4 a4-. r4 a4-. | % 24
  \break
  \mark \default d'2 d'2 | % 25
  d'1 | % 26
  c'2 c'2 | % 27
  c'1 | % 28
  d'4\> d'4 d'2 | % 29
  c'4 c'4 c'2 | % 30
  c'2^\markup { \italic "rit." } c'2 | % 31
  d'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 1" } { \clef "bass" \time 4/4 \key bes \major \mark \default d1--\mp | % 1
  ees1-- | % 2
  c1-- | % 3
  c1-- | % 4
  d1-- | % 5
  c1-- | % 6
  c1-- | % 7
  d1-- | % 8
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
  \mark \default f2--\f f2-- | % 17
  g1-- | % 18
  f2-- a4 a4 | % 19
  bes4 bes4 g2-- | % 20
  g1-- | % 21
  f2-- a4 a4 | % 22
  ees4 ees4 g2-- | % 23
  a2-- a4 a4 | % 24
  \break
  \mark \default f4 f4 f4 f4 | % 25
  bes4 bes4 bes2-- | % 26
  g2-- ees4 ees4 | % 27
  a4 a4 a4 a4 | % 28
  bes1--\> | % 29
  g2-- g4 g4 | % 30
  a4^\markup { \italic "rit." } a4 a2-- | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 2" } { \clef "bass" \time 4/4 \key bes \major \mark \default f1--\mp | % 1
  g1-- | % 2
  g1-- | % 3
  a1-- | % 4
  bes1-- | % 5
  g1-- | % 6
  f1-- | % 7
  f1-- | % 8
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
  \mark \default r4 f4-.\f r4 f4-. | % 17
  r4 g4-. r4 g4-. | % 18
  r4 f4-. r4 f4-. | % 19
  r4 bes4-. r4 bes4-. | % 20
  r4 g4-. r4 g4-. | % 21
  r4 f4-. r4 f4-. | % 22
  r4 g4-. r4 g4-. | % 23
  r4 a4-. r4 a4-. | % 24
  \break
  \mark \default f2 f2 | % 25
  g1 | % 26
  g2 g2 | % 27
  a1 | % 28
  g4\> g4 g2 | % 29
  g4 g4 g2 | % 30
  f2^\markup { \italic "rit." } f2 | % 31
  f1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 3" } { \clef "bass" \time 4/4 \key bes \major \mark \default bes4--\mp d4-- f4-- bes4-- | % 1
  ees4-- bes4-- bes4-- f4-- | % 2
  ees4-- ees4-- g4-- f4-- | % 3
  f4-- a4-- a4-- g4-- | % 4
  bes4-- d4-- f4-- bes4-- | % 5
  ees4-- g4-- g4-- f4-- | % 6
  a4-- a4-- a4-- bes4-- | % 7
  bes4-- f4-- f4-- bes4-- | % 8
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
  \mark \default bes4-.\f r4 f4-. r4 | % 17
  ees4-. r4 bes4-. r4 | % 18
  d4-. r4 a4-. r4 | % 19
  g4-. r4 d4-. r4 | % 20
  ees4-. r4 bes4-. r4 | % 21
  f4-. r4 a4-. r4 | % 22
  ees4-. r4 g4-. r4 | % 23
  f4-. r4 a4-. r4 | % 24
  \break
  \mark \default bes2 bes2 | % 25
  bes1 | % 26
  ees2 ees2 | % 27
  f1 | % 28
  bes4\> bes4 bes2 | % 29
  ees4 ees4 ees2 | % 30
  a2^\markup { \italic "rit." } a2 | % 31
  bes1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Euph." } { \clef "bass" \time 4/4 \key bes \major \mark \default f1--\mp | % 1
  g1-- | % 2
  g1-- | % 3
  a1-- | % 4
  bes1-- | % 5
  g1-- | % 6
  f1-- | % 7
  f1-- | % 8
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
  \mark \default f2--\f f2-- | % 17
  g1-- | % 18
  f2-- a4 a4 | % 19
  bes4 bes4 g2-- | % 20
  g1-- | % 21
  f2-- a4 a4 | % 22
  ees4 ees4 g2-- | % 23
  a2-- a4 a4 | % 24
  \break
  \mark \default f4 f4 f4 f4 | % 25
  bes4 bes4 bes2-- | % 26
  g2-- ees4 ees4 | % 27
  a4 a4 a4 a4 | % 28
  bes1--\> | % 29
  g2-- g4 g4 | % 30
  a4^\markup { \italic "rit." } a4 a2-- | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Euph. TC" } { \clef "bass" \time 4/4 \key bes \major \mark \default f1--\mp | % 1
  g1-- | % 2
  g1-- | % 3
  a1-- | % 4
  bes1-- | % 5
  g1-- | % 6
  f1-- | % 7
  f1-- | % 8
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
  \mark \default f2--\f f2-- | % 17
  g1-- | % 18
  f2-- a4 a4 | % 19
  bes4 bes4 g2-- | % 20
  g1-- | % 21
  f2-- a4 a4 | % 22
  ees4 ees4 g2-- | % 23
  a2-- a4 a4 | % 24
  \break
  \mark \default f4 f4 f4 f4 | % 25
  bes4 bes4 bes2-- | % 26
  g2-- ees4 ees4 | % 27
  a4 a4 a4 a4 | % 28
  bes1--\> | % 29
  g2-- g4 g4 | % 30
  a4^\markup { \italic "rit." } a4 a2-- | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tuba" } { \clef "bass" \time 4/4 \key bes \major \mark \default bes,4--\mp d,4-- f,4-- bes,4-- | % 1
  ees,4-- bes,4-- bes,4-- f,4-- | % 2
  ees,4-- ees,4-- g,4-- f,4-- | % 3
  f,4-- a,4-- a,4-- g,4-- | % 4
  bes,4-- d,4-- f,4-- bes,4-- | % 5
  ees,4-- g,4-- g,4-- f,4-- | % 6
  a,4-- a,4-- a,4-- bes,4-- | % 7
  bes,4-- f,4-- f,4-- bes,4-- | % 8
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
  \mark \default bes,4-.\f r4 f,4-. r4 | % 17
  ees,4-. r4 bes,4-. r4 | % 18
  d,4-. r4 a,4-. r4 | % 19
  g,4-. r4 d,4-. r4 | % 20
  ees,4-. r4 bes,4-. r4 | % 21
  f,4-. r4 a,4-. r4 | % 22
  ees,4-. r4 g,4-. r4 | % 23
  f,4-. r4 a,4-. r4 | % 24
  \break
  \mark \default bes,2 bes,2 | % 25
  bes,1 | % 26
  ees,2 ees,2 | % 27
  f,1 | % 28
  bes,4\> bes,4 bes,2 | % 29
  ees,4 ees,4 ees,2 | % 30
  a,2^\markup { \italic "rit." } a,2 | % 31
  bes,1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bass" } { \clef "bass" \time 4/4 \key bes \major \mark \default bes,4--\mp d,4-- f,4-- bes,4-- | % 1
  ees,4-- bes,4-- bes,4-- f,4-- | % 2
  ees,4-- ees,4-- g,4-- f,4-- | % 3
  f,4-- a,4-- a,4-- g,4-- | % 4
  bes,4-- d,4-- f,4-- bes,4-- | % 5
  ees,4-- g,4-- g,4-- f,4-- | % 6
  a,4-- a,4-- a,4-- bes,4-- | % 7
  bes,4-- f,4-- f,4-- bes,4-- | % 8
  \break
  \mark \default d,1-- | % 9
  ees,1-- | % 10
  ees,1-- | % 11
  bes,1-- | % 12
  bes,1--\< | % 13
  ees,1-- | % 14
  ees,1-- | % 15
  f,1--\! | % 16
  \break
  \mark \default bes,4-.\f r4 f,4-. r4 | % 17
  ees,4-. r4 bes,4-. r4 | % 18
  d,4-. r4 a,4-. r4 | % 19
  g,4-. r4 d,4-. r4 | % 20
  ees,4-. r4 bes,4-. r4 | % 21
  f,4-. r4 a,4-. r4 | % 22
  ees,4-. r4 g,4-. r4 | % 23
  f,4-. r4 a,4-. r4 | % 24
  \break
  \mark \default bes,2 bes,2 | % 25
  bes,1 | % 26
  ees,2 ees,2 | % 27
  f,1 | % 28
  bes,4\> bes,4 bes,2 | % 29
  ees,4 ees,4 ees,2 | % 30
  a,2^\markup { \italic "rit." } a,2 | % 31
  bes,1\!\mp | % 32
 \bar "|." } >>
\new StaffGroup << \new Staff \with { instrumentName = "Timp." } { \clef "bass" \time 4/4 \mark \default bes,1--\mp | % 1
  R1*4/4 | % 2
  bes,1-- | % 3
  R1*4/4 | % 4
  bes,1-- | % 5
  R1*4/4 | % 6
  f,1-- | % 7
  bes,1-- | % 8
  \break
  \mark \default f,1-- | % 9
  R1*4/4 | % 10
  bes,1-- | % 11
  R1*4/4 | % 12
  bes,1--\< | % 13
  R1*4/4 | % 14
  bes,1-- | % 15
  f,1--\! | % 16
  \break
  \mark \default bes,1--\f | % 17
  R1*4/4 | % 18
  f,1-- | % 19
  R1*4/4 | % 20
  bes,1-- | % 21
  R1*4/4 | % 22
  bes,1-- | % 23
  f,1-- | % 24
  \break
  \mark \default bes,1-- | % 25
  R1*4/4 | % 26
  bes,1-- | % 27
  R1*4/4 | % 28
  bes,1--\> | % 29
  R1*4/4 | % 30
  f,1--^\markup { \italic "rit." } | % 31
  bes,1--\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Mal." } { \clef "treble" \time 4/4 \key bes \major \mark \default bes'4--\mp d''4-- f''4-- bes'4-- | % 1
  g''4-- ees''4-- bes'4-- g'4-- | % 2
  g'4-- c''4-- ees''4-- g''4-- | % 3
  a''4-- f''4-- c''4-- a'4-- | % 4
  bes'4-- d''4-- f''4-- bes'4-- | % 5
  g''4-- ees''4-- c''4-- g'4-- | % 6
  a'4-- c''4-- f''4-- a''4-- | % 7
  bes'4-- f''4-- d''4-- bes'4-- | % 8
  \break
  \mark \default a''2-- f''2-- | % 9
  g''2-- g'2-- | % 10
  g''2-- ees''2-- | % 11
  bes'2-- d''2-- | % 12
  bes'2--\< f''2-- | % 13
  g''2-- g'2-- | % 14
  g''2-- ees''2-- | % 15
  a''2--\! a'2-- | % 16
  \break
  \mark \default r4 f''4-.\f r4 bes'4-. | % 17
  r4 g''4-. r4 ees''4-. | % 18
  r4 f''4-. r4 a''4-. | % 19
  r4 g''4-. r4 d''4-. | % 20
  r4 ees''4-. r4 g''4-. | % 21
  r4 a''4-. r4 f''4-. | % 22
  r4 ees''4-. r4 g''4-. | % 23
  r4 a''4-. r4 f''4-. | % 24
  \break
  \mark \default bes'4-- r4 f''4-- r4 | % 25
  g'4-- r4 g''4-- r4 | % 26
  g''4-- r4 ees''4-- r4 | % 27
  a'4-- r4 a''4-- r4 | % 28
  g''4--\> r4 d''4-- r4 | % 29
  g'4-- r4 g''4-- r4 | % 30
  a''4--^\markup { \italic "rit." } r4 f''4-- r4 | % 31
  d''4--\!\mp r4 bes'4-- r4 | % 32
 \bar "|." }
\new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = "S.D./B.D./Aux" } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\f sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4 r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8 sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4 r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >> >> >> } }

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
  \mark \default d''4 d''4 d''2 | % 9
  d''4 d''4 d''2 | % 10
  c''4 c''4 c''2 | % 11
  c''4 c''4 c''2 | % 12
  d''4\< d''4 d''2 | % 13
  ees''4 ees''4 ees''2 | % 14
  f''4 f''4 f''2 | % 15
  f''1\! | % 16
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
\new Staff \with { instrumentName = "Fl. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default d''4\mp d''4 d''2 | % 1
  f''4 f''4 f''2 | % 2
  ees''4 ees''4 ees''2 | % 3
  c''4 c''4 c''2 | % 4
  c''2 c''2 | % 5
  c''4 c''4 c''2 | % 6
  c''4 c''4 c''2 | % 7
  d''1 | % 8
  \break
  \mark \default f'4 ees'4 d'2 | % 9
  d'4 f'4 f'2 | % 10
  ees'4 d'4 c'2 | % 11
  c'4 ees'4 ees'2 | % 12
  f'4\< g'4 a'2 | % 13
  g'4 a'4 bes'2 | % 14
  d'4 ees'4 ees'2 | % 15
  f'1\! | % 16
  \break
  \mark \default f''4\f f''4 f''2 | % 17
  f''4 f''4 f''2 | % 18
  f''4 f''4 f''2 | % 19
  f''4 f''4 f''2 | % 20
  d''4 d''4 d''2 | % 21
  d''4 d''4 d''2 | % 22
  c''4 c''4 c''2 | % 23
  c''1 | % 24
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
\new Staff \with { instrumentName = "Ob. 1" } { \clef "treble" \time 4/4 \key bes \major \mark \default d'4\mp d'4 d'2 | % 1
  f'4 f'4 f'2 | % 2
  ees'4 ees'4 ees'2 | % 3
  c'4 c'4 c'2 | % 4
  c'2 c'2 | % 5
  c'4 c'4 c'2 | % 6
  c'4 c'4 c'2 | % 7
  d'1 | % 8
  \break
  \mark \default f'4 f'4 f'2 | % 9
  f'4 f'4 f'2 | % 10
  g'4 g'4 g'2 | % 11
  g'4 g'4 g'2 | % 12
  a'4\< a'4 a'2 | % 13
  bes'4 bes'4 bes'2 | % 14
  bes'4 bes'4 bes'2 | % 15
  a'1\! | % 16
  \break
  \mark \default f'4\f f'4 f'2 | % 17
  f'4 f'4 f'2 | % 18
  f'4 f'4 f'2 | % 19
  f'4 f'4 f'2 | % 20
  d'4 d'4 d'2 | % 21
  d'4 d'4 d'2 | % 22
  c'4 c'4 c'2 | % 23
  c'1 | % 24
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
\new Staff \with { instrumentName = "Ob. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default f'4\mp f'4 f'2 | % 1
  f'4 f'4 f'2 | % 2
  g'4 g'4 g'2 | % 3
  g'4 g'4 g'2 | % 4
  a'2 a'2 | % 5
  f'4 f'4 f'2 | % 6
  f'4 f'4 f'2 | % 7
  f'1 | % 8
  \break
  \mark \default d'4 d'4 d'2 | % 9
  d'4 d'4 d'2 | % 10
  c'4 c'4 c'2 | % 11
  c'4 c'4 c'2 | % 12
  d'4\< d'4 d'2 | % 13
  ees'4 ees'4 ees'2 | % 14
  f'4 f'4 f'2 | % 15
  f'1\! | % 16
  \break
  \mark \default a'4\f a'4 a'2 | % 17
  c''4 c''4 c''2 | % 18
  c''4 c''4 c''2 | % 19
  a'4 a'4 a'2 | % 20
  bes'4 bes'4 bes'2 | % 21
  bes'4 bes'4 bes'2 | % 22
  g'4 g'4 g'2 | % 23
  a'1 | % 24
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
\new Staff \with { instrumentName = "Bsn. 1" } { \clef "bass" \time 4/4 \key bes \major \mark \default f4\mp f4 f2 | % 1
  f4 f4 f2 | % 2
  g4 g4 g2 | % 3
  g4 g4 g2 | % 4
  a2 a2 | % 5
  f4 f4 f2 | % 6
  f4 f4 f2 | % 7
  f1 | % 8
  \break
  \mark \default f4 f4 f2 | % 9
  f4 f4 f2 | % 10
  g4 g4 g2 | % 11
  g4 g4 g2 | % 12
  a4\< a4 a2 | % 13
  bes4 bes4 bes2 | % 14
  bes4 bes4 bes2 | % 15
  a1\! | % 16
  \break
  \mark \default a4\f a4 a2 | % 17
  c'4 c'4 c'2 | % 18
  c'4 c'4 c'2 | % 19
  a4 a4 a2 | % 20
  bes4 bes4 bes2 | % 21
  bes4 bes4 bes2 | % 22
  g4 g4 g2 | % 23
  a1 | % 24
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
\new Staff \with { instrumentName = "Bsn. 2" } { \clef "bass" \time 4/4 \key bes \major \mark \default bes,4\mp bes,4 bes,2 | % 1
  d,4 d,4 d,2 | % 2
  ees,4 ees,4 ees,2 | % 3
  ees,4 ees,4 ees,2 | % 4
  f,2 f,2 | % 5
  f,4 f,4 f,2 | % 6
  a,4 a,4 a,2 | % 7
  bes,1 | % 8
  \break
  \mark \default bes,4 bes,4 bes,2 | % 9
  bes,4 bes,4 bes,2 | % 10
  ees,4 ees,4 ees,2 | % 11
  ees,4 ees,4 ees,2 | % 12
  d,4\< d,4 d,2 | % 13
  g,4 g,4 g,2 | % 14
  bes,4 bes,4 bes,2 | % 15
  f,1\! | % 16
  \break
  \mark \default f,4\f f,4 f,2 | % 17
  f,4 f,4 f,2 | % 18
  f,4 f,4 f,2 | % 19
  f,4 f,4 f,2 | % 20
  bes,4 bes,4 bes,2 | % 21
  g,4 g,4 g,2 | % 22
  ees,4 ees,4 ees,2 | % 23
  f,1 | % 24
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
  \mark \default d''4 d''4 d''2 | % 9
  d''4 d''4 d''2 | % 10
  c''4 c''4 c''2 | % 11
  c''4 c''4 c''2 | % 12
  d''4\< d''4 d''2 | % 13
  ees''4 ees''4 ees''2 | % 14
  f''4 f''4 f''2 | % 15
  f''1\! | % 16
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
\new Staff \with { instrumentName = "Cl. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default d''4\mp d''4 d''2 | % 1
  f''4 f''4 f''2 | % 2
  ees''4 ees''4 ees''2 | % 3
  c''4 c''4 c''2 | % 4
  c''2 c''2 | % 5
  c''4 c''4 c''2 | % 6
  c''4 c''4 c''2 | % 7
  d''1 | % 8
  \break
  \mark \default f'4 f'4 f'2 | % 9
  f'4 f'4 f'2 | % 10
  g'4 g'4 g'2 | % 11
  g'4 g'4 g'2 | % 12
  a'4\< a'4 a'2 | % 13
  bes'4 bes'4 bes'2 | % 14
  bes'4 bes'4 bes'2 | % 15
  a'1\! | % 16
  \break
  \mark \default f'4\f f'4 f'2 | % 17
  f'4 f'4 f'2 | % 18
  f'4 f'4 f'2 | % 19
  f'4 f'4 f'2 | % 20
  d'4 d'4 d'2 | % 21
  d'4 d'4 d'2 | % 22
  c'4 c'4 c'2 | % 23
  c'1 | % 24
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
\new Staff \with { instrumentName = "Cl. 3" } { \clef "treble" \time 4/4 \key bes \major \mark \default f'4\mp f'4 f'2 | % 1
  f'4 f'4 f'2 | % 2
  g'4 g'4 g'2 | % 3
  g'4 g'4 g'2 | % 4
  a'2 a'2 | % 5
  f'4 f'4 f'2 | % 6
  f'4 f'4 f'2 | % 7
  f'1 | % 8
  \break
  \mark \default f'4 ees'4 d'2 | % 9
  d'4 f'4 f'2 | % 10
  ees'4 d'4 c'2 | % 11
  c'4 ees'4 ees'2 | % 12
  f'4\< g'4 a'2 | % 13
  g'4 a'4 bes'2 | % 14
  d'4 ees'4 ees'2 | % 15
  f'1\! | % 16
  \break
  \mark \default a4\f a4 a2 | % 17
  c'4 c'4 c'2 | % 18
  c'4 c'4 c'2 | % 19
  a4 a4 a2 | % 20
  bes4 bes4 bes2 | % 21
  bes4 bes4 bes2 | % 22
  g4 g4 g2 | % 23
  a1 | % 24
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
\new Staff \with { instrumentName = "B. Cl." } { \clef "bass" \time 4/4 \key bes \major \mark \default f4\mp f4 f2 | % 1
  f4 f4 f2 | % 2
  g4 g4 g2 | % 3
  g4 g4 g2 | % 4
  a2 a2 | % 5
  f4 f4 f2 | % 6
  f4 f4 f2 | % 7
  f1 | % 8
  \break
  \mark \default f4 f4 f2 | % 9
  f4 f4 f2 | % 10
  g4 g4 g2 | % 11
  g4 g4 g2 | % 12
  a4\< a4 a2 | % 13
  bes4 bes4 bes2 | % 14
  bes4 bes4 bes2 | % 15
  a1\! | % 16
  \break
  \mark \default a,4\f a,4 a,2 | % 17
  c4 c4 c2 | % 18
  c4 c4 c2 | % 19
  a,4 a,4 a,2 | % 20
  bes,4 bes,4 bes,2 | % 21
  bes,4 bes,4 bes,2 | % 22
  g,4 g,4 g,2 | % 23
  a,1 | % 24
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
\new Staff \with { instrumentName = "A. Sx. 1" } { \clef "treble" \time 4/4 \key bes \major \mark \default d'4\mp d'4 d'2 | % 1
  f'4 f'4 f'2 | % 2
  ees'4 ees'4 ees'2 | % 3
  c'4 c'4 c'2 | % 4
  c'2 c'2 | % 5
  c'4 c'4 c'2 | % 6
  c'4 c'4 c'2 | % 7
  d'1 | % 8
  \break
  \mark \default f'4 f'4 f'2 | % 9
  f'4 f'4 f'2 | % 10
  g'4 g'4 g'2 | % 11
  g'4 g'4 g'2 | % 12
  a'4\< a'4 a'2 | % 13
  bes'4 bes'4 bes'2 | % 14
  bes'4 bes'4 bes'2 | % 15
  a'1\! | % 16
  \break
  \mark \default f'4\f f'4 f'2 | % 17
  f'4 f'4 f'2 | % 18
  f'4 f'4 f'2 | % 19
  f'4 f'4 f'2 | % 20
  d'4 d'4 d'2 | % 21
  d'4 d'4 d'2 | % 22
  c'4 c'4 c'2 | % 23
  c'1 | % 24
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
\new Staff \with { instrumentName = "A. Sx. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default f'4\mp f'4 f'2 | % 1
  f'4 f'4 f'2 | % 2
  g'4 g'4 g'2 | % 3
  g'4 g'4 g'2 | % 4
  a'2 a'2 | % 5
  f'4 f'4 f'2 | % 6
  f'4 f'4 f'2 | % 7
  f'1 | % 8
  \break
  \mark \default d'4 d'4 d'2 | % 9
  d'4 d'4 d'2 | % 10
  c'4 c'4 c'2 | % 11
  c'4 c'4 c'2 | % 12
  d'4\< d'4 d'2 | % 13
  ees'4 ees'4 ees'2 | % 14
  f'4 f'4 f'2 | % 15
  f'1\! | % 16
  \break
  \mark \default a4\f a4 a2 | % 17
  c'4 c'4 c'2 | % 18
  c'4 c'4 c'2 | % 19
  a4 a4 a2 | % 20
  bes4 bes4 bes2 | % 21
  bes4 bes4 bes2 | % 22
  g4 g4 g2 | % 23
  a1 | % 24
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
\new Staff \with { instrumentName = "T. Sx." } { \clef "treble_8" \time 4/4 \key bes \major \mark \default f4\mp f4 f2 | % 1
  f4 f4 f2 | % 2
  g4 g4 g2 | % 3
  g4 g4 g2 | % 4
  a2 a2 | % 5
  f4 f4 f2 | % 6
  f4 f4 f2 | % 7
  f1 | % 8
  \break
  \mark \default f4 f4 f2 | % 9
  f4 f4 f2 | % 10
  g4 g4 g2 | % 11
  g4 g4 g2 | % 12
  a4\< a4 a2 | % 13
  bes4 bes4 bes2 | % 14
  bes4 bes4 bes2 | % 15
  a1\! | % 16
  \break
  \mark \default a4\f a4 a2 | % 17
  c'4 c'4 c'2 | % 18
  c'4 c'4 c'2 | % 19
  a4 a4 a2 | % 20
  bes4 bes4 bes2 | % 21
  bes4 bes4 bes2 | % 22
  g4 g4 g2 | % 23
  a1 | % 24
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
\new Staff \with { instrumentName = "B. Sx." } { \clef "bass" \time 4/4 \key bes \major \mark \default bes,4\mp bes,4 bes,2 | % 1
  d,4 d,4 d,2 | % 2
  ees,4 ees,4 ees,2 | % 3
  ees,4 ees,4 ees,2 | % 4
  f,2 f,2 | % 5
  f,4 f,4 f,2 | % 6
  a,4 a,4 a,2 | % 7
  bes,1 | % 8
  \break
  \mark \default bes,4 bes,4 bes,2 | % 9
  bes,4 bes,4 bes,2 | % 10
  ees,4 ees,4 ees,2 | % 11
  ees,4 ees,4 ees,2 | % 12
  d,4\< d,4 d,2 | % 13
  g,4 g,4 g,2 | % 14
  bes,4 bes,4 bes,2 | % 15
  f,1\! | % 16
  \break
  \mark \default f,4\f f,4 f,2 | % 17
  f,4 f,4 f,2 | % 18
  f,4 f,4 f,2 | % 19
  f,4 f,4 f,2 | % 20
  bes,4 bes,4 bes,2 | % 21
  g,4 g,4 g,2 | % 22
  ees,4 ees,4 ees,2 | % 23
  f,1 | % 24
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
\new StaffGroup << \new Staff \with { instrumentName = "Tpt. 1" } { \clef "treble" \time 4/4 \key bes \major \mark \default f'4\mp g'4 a'2 | % 1
  a'4 f'4 f'2 | % 2
  ees'4 f'4 g'2 | % 3
  g'4 ees'4 ees'2 | % 4
  f'2 a'2 | % 5
  a'4 f'4 f'2 | % 6
  f'4 a'4 c''2 | % 7
  bes'1 | % 8
  \break
  \mark \default d'4 d'4 d'2 | % 9
  d'4 d'4 d'2 | % 10
  c'4 c'4 c'2 | % 11
  c'4 c'4 c'2 | % 12
  d'4\< d'4 d'2 | % 13
  ees'4 ees'4 ees'2 | % 14
  f'4 f'4 f'2 | % 15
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
\new Staff \with { instrumentName = "Tpt. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default d'4\mp d'4 d'2 | % 1
  f'4 f'4 f'2 | % 2
  ees'4 ees'4 ees'2 | % 3
  c'4 c'4 c'2 | % 4
  c'2 c'2 | % 5
  c'4 c'4 c'2 | % 6
  c'4 c'4 c'2 | % 7
  d'1 | % 8
  \break
  \mark \default f'4 f'4 f'2 | % 9
  f'4 f'4 f'2 | % 10
  g'4 g'4 g'2 | % 11
  g'4 g'4 g'2 | % 12
  a'4\< a'4 a'2 | % 13
  bes'4 bes'4 bes'2 | % 14
  bes'4 bes'4 bes'2 | % 15
  a'1\! | % 16
  \break
  \mark \default f'4\f f'4 f'2 | % 17
  f'4 f'4 f'2 | % 18
  f'4 f'4 f'2 | % 19
  f'4 f'4 f'2 | % 20
  d'4 d'4 d'2 | % 21
  d'4 d'4 d'2 | % 22
  c'4 c'4 c'2 | % 23
  c'1 | % 24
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
\new Staff \with { instrumentName = "Tpt. 3" } { \clef "treble" \time 4/4 \key bes \major \mark \default f'4\mp f'4 f'2 | % 1
  f'4 f'4 f'2 | % 2
  g'4 g'4 g'2 | % 3
  g'4 g'4 g'2 | % 4
  a'2 a'2 | % 5
  f'4 f'4 f'2 | % 6
  f'4 f'4 f'2 | % 7
  f'1 | % 8
  \break
  \mark \default f'4 ees'4 d'2 | % 9
  d'4 f'4 f'2 | % 10
  ees'4 d'4 c'2 | % 11
  c'4 ees'4 ees'2 | % 12
  f'4\< g'4 a'2 | % 13
  g'4 a'4 bes'2 | % 14
  d'4 ees'4 ees'2 | % 15
  f'1\! | % 16
  \break
  \mark \default a'4\f a'4 a'2 | % 17
  c''4 c''4 c''2 | % 18
  c''4 c''4 c''2 | % 19
  a'4 a'4 a'2 | % 20
  bes'4 bes'4 bes'2 | % 21
  bes'4 bes'4 bes'2 | % 22
  g'4 g'4 g'2 | % 23
  a'1 | % 24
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
\new Staff \with { instrumentName = "Hn. 1" } { \clef "treble" \time 4/4 \key bes \major \mark \default d'4\mp d'4 d'2 | % 1
  f'4 f'4 f'2 | % 2
  ees'4 ees'4 ees'2 | % 3
  c'4 c'4 c'2 | % 4
  c'2 c'2 | % 5
  c'4 c'4 c'2 | % 6
  c'4 c'4 c'2 | % 7
  d'1 | % 8
  \break
  \mark \default f4 f4 f2 | % 9
  f4 f4 f2 | % 10
  g4 g4 g2 | % 11
  g4 g4 g2 | % 12
  a4\< a4 a2 | % 13
  bes4 bes4 bes2 | % 14
  bes4 bes4 bes2 | % 15
  a1\! | % 16
  \break
  \mark \default f'4\f f'4 f'2 | % 17
  f'4 f'4 f'2 | % 18
  f'4 f'4 f'2 | % 19
  f'4 f'4 f'2 | % 20
  d'4 d'4 d'2 | % 21
  d'4 d'4 d'2 | % 22
  c'4 c'4 c'2 | % 23
  c'1 | % 24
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
\new Staff \with { instrumentName = "Hn. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default f4\mp f4 f2 | % 1
  f4 f4 f2 | % 2
  g4 g4 g2 | % 3
  g4 g4 g2 | % 4
  a2 a2 | % 5
  f4 f4 f2 | % 6
  f4 f4 f2 | % 7
  f1 | % 8
  \break
  \mark \default d'4 d'4 d'2 | % 9
  d'4 d'4 d'2 | % 10
  c'4 c'4 c'2 | % 11
  c'4 c'4 c'2 | % 12
  d'4\< d'4 d'2 | % 13
  ees'4 ees'4 ees'2 | % 14
  f'4 f'4 f'2 | % 15
  f'1\! | % 16
  \break
  \mark \default a4\f a4 a2 | % 17
  c'4 c'4 c'2 | % 18
  c'4 c'4 c'2 | % 19
  a4 a4 a2 | % 20
  bes4 bes4 bes2 | % 21
  bes4 bes4 bes2 | % 22
  g4 g4 g2 | % 23
  a1 | % 24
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
\new Staff \with { instrumentName = "Tbn. 1" } { \clef "bass" \time 4/4 \key bes \major \mark \default d4\mp d4 d2 | % 1
  f4 f4 f2 | % 2
  ees4 ees4 ees2 | % 3
  c4 c4 c2 | % 4
  c2 c2 | % 5
  c4 c4 c2 | % 6
  c4 c4 c2 | % 7
  d1 | % 8
  \break
  \mark \default d4 d4 d2 | % 9
  d4 d4 d2 | % 10
  c4 c4 c2 | % 11
  c4 c4 c2 | % 12
  d4\< d4 d2 | % 13
  ees4 ees4 ees2 | % 14
  f4 f4 f2 | % 15
  f1\! | % 16
  \break
  \mark \default f4\f f4 f2 | % 17
  f4 f4 f2 | % 18
  f4 f4 f2 | % 19
  f4 f4 f2 | % 20
  d4 d4 d2 | % 21
  d4 d4 d2 | % 22
  c4 c4 c2 | % 23
  c1 | % 24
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
\new Staff \with { instrumentName = "Tbn. 2" } { \clef "bass" \time 4/4 \key bes \major \mark \default f4\mp f4 f2 | % 1
  f4 f4 f2 | % 2
  g4 g4 g2 | % 3
  g4 g4 g2 | % 4
  a2 a2 | % 5
  f4 f4 f2 | % 6
  f4 f4 f2 | % 7
  f1 | % 8
  \break
  \mark \default f4 f4 f2 | % 9
  f4 f4 f2 | % 10
  g4 g4 g2 | % 11
  g4 g4 g2 | % 12
  a4\< a4 a2 | % 13
  bes4 bes4 bes2 | % 14
  bes4 bes4 bes2 | % 15
  a1\! | % 16
  \break
  \mark \default a,4\f a,4 a,2 | % 17
  c4 c4 c2 | % 18
  c4 c4 c2 | % 19
  a,4 a,4 a,2 | % 20
  bes,4 bes,4 bes,2 | % 21
  bes,4 bes,4 bes,2 | % 22
  g,4 g,4 g,2 | % 23
  a,1 | % 24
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
\new Staff \with { instrumentName = "Tbn. 3" } { \clef "bass" \time 4/4 \key bes \major \mark \default bes4\mp bes4 bes2 | % 1
  d4 d4 d2 | % 2
  ees4 ees4 ees2 | % 3
  ees4 ees4 ees2 | % 4
  f2 f2 | % 5
  f4 f4 f2 | % 6
  a4 a4 a2 | % 7
  bes1 | % 8
  \break
  \mark \default bes4 bes4 bes2 | % 9
  bes4 bes4 bes2 | % 10
  ees4 ees4 ees2 | % 11
  ees4 ees4 ees2 | % 12
  d4\< d4 d2 | % 13
  g4 g4 g2 | % 14
  bes4 bes4 bes2 | % 15
  f1\! | % 16
  \break
  \mark \default f4\f f4 f2 | % 17
  f4 f4 f2 | % 18
  f4 f4 f2 | % 19
  f4 f4 f2 | % 20
  bes4 bes4 bes2 | % 21
  g4 g4 g2 | % 22
  ees4 ees4 ees2 | % 23
  f1 | % 24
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
\new Staff \with { instrumentName = "Euph." } { \clef "bass" \time 4/4 \key bes \major \mark \default f4\mp f4 f2 | % 1
  f4 f4 f2 | % 2
  g4 g4 g2 | % 3
  g4 g4 g2 | % 4
  a2 a2 | % 5
  f4 f4 f2 | % 6
  f4 f4 f2 | % 7
  f1 | % 8
  \break
  \mark \default f4 f4 f2 | % 9
  f4 f4 f2 | % 10
  g4 g4 g2 | % 11
  g4 g4 g2 | % 12
  a4\< a4 a2 | % 13
  bes4 bes4 bes2 | % 14
  bes4 bes4 bes2 | % 15
  a1\! | % 16
  \break
  \mark \default a,4\f a,4 a,2 | % 17
  c4 c4 c2 | % 18
  c4 c4 c2 | % 19
  a,4 a,4 a,2 | % 20
  bes,4 bes,4 bes,2 | % 21
  bes,4 bes,4 bes,2 | % 22
  g,4 g,4 g,2 | % 23
  a,1 | % 24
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
\new Staff \with { instrumentName = "Euph. TC" } { \clef "bass" \time 4/4 \key bes \major \mark \default f4\mp f4 f2 | % 1
  f4 f4 f2 | % 2
  g4 g4 g2 | % 3
  g4 g4 g2 | % 4
  a2 a2 | % 5
  f4 f4 f2 | % 6
  f4 f4 f2 | % 7
  f1 | % 8
  \break
  \mark \default f4 f4 f2 | % 9
  f4 f4 f2 | % 10
  g4 g4 g2 | % 11
  g4 g4 g2 | % 12
  a4\< a4 a2 | % 13
  bes4 bes4 bes2 | % 14
  bes4 bes4 bes2 | % 15
  a1\! | % 16
  \break
  \mark \default a,4\f a,4 a,2 | % 17
  c4 c4 c2 | % 18
  c4 c4 c2 | % 19
  a,4 a,4 a,2 | % 20
  bes,4 bes,4 bes,2 | % 21
  bes,4 bes,4 bes,2 | % 22
  g,4 g,4 g,2 | % 23
  a,1 | % 24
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
\new Staff \with { instrumentName = "Tuba" } { \clef "bass" \time 4/4 \key bes \major \mark \default bes,4\mp bes,4 bes,2 | % 1
  d,4 d,4 d,2 | % 2
  ees,4 ees,4 ees,2 | % 3
  ees,4 ees,4 ees,2 | % 4
  f,2 f,2 | % 5
  f,4 f,4 f,2 | % 6
  a,4 a,4 a,2 | % 7
  bes,1 | % 8
  \break
  \mark \default bes,4 bes,4 bes,2 | % 9
  bes,4 bes,4 bes,2 | % 10
  ees,4 ees,4 ees,2 | % 11
  ees,4 ees,4 ees,2 | % 12
  d,4\< d,4 d,2 | % 13
  g,4 g,4 g,2 | % 14
  bes,4 bes,4 bes,2 | % 15
  f,1\! | % 16
  \break
  \mark \default f,4\f f,4 f,2 | % 17
  f,4 f,4 f,2 | % 18
  f,4 f,4 f,2 | % 19
  f,4 f,4 f,2 | % 20
  bes,4 bes,4 bes,2 | % 21
  g,4 g,4 g,2 | % 22
  ees,4 ees,4 ees,2 | % 23
  f,1 | % 24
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
\new Staff \with { instrumentName = "Bass" } { \clef "bass" \time 4/4 \key bes \major \mark \default bes,4\mp bes,4 bes,2 | % 1
  d,4 d,4 d,2 | % 2
  ees,4 ees,4 ees,2 | % 3
  ees,4 ees,4 ees,2 | % 4
  f,2 f,2 | % 5
  f,4 f,4 f,2 | % 6
  a,4 a,4 a,2 | % 7
  bes,1 | % 8
  \break
  \mark \default bes,4 bes,4 bes,2 | % 9
  bes,4 bes,4 bes,2 | % 10
  ees,4 ees,4 ees,2 | % 11
  ees,4 ees,4 ees,2 | % 12
  d,4\< d,4 d,2 | % 13
  g,4 g,4 g,2 | % 14
  bes,4 bes,4 bes,2 | % 15
  f,1\! | % 16
  \break
  \mark \default f,4\f f,4 f,2 | % 17
  f,4 f,4 f,2 | % 18
  f,4 f,4 f,2 | % 19
  f,4 f,4 f,2 | % 20
  bes,4 bes,4 bes,2 | % 21
  g,4 g,4 g,2 | % 22
  ees,4 ees,4 ees,2 | % 23
  f,1 | % 24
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
\new Staff \with { instrumentName = "Mal." } { \clef "treble" \time 4/4 \key bes \major \mark \default bes'4--\mp r4 f''4-- r4 | % 1
  a'4-- r4 a''4-- r4 | % 2
  g''4-- r4 ees''4-- r4 | % 3
  g'4-- r4 g''4-- r4 | % 4
  a''4-- r4 f''4-- r4 | % 5
  a'4-- r4 a''4-- r4 | % 6
  a''4-- r4 f''4-- r4 | % 7
  d''4-- r4 bes'4-- r4 | % 8
  \break
  \mark \default bes'4-- r4 f''4-- r4 | % 9
  d''4-- r4 bes'4-- r4 | % 10
  g''4-- r4 ees''4-- r4 | % 11
  g'4-- r4 g''4-- r4 | % 12
  a''4--\< r4 f''4-- r4 | % 13
  g'4-- r4 g''4-- r4 | % 14
  bes'4-- r4 f''4-- r4 | % 15
  a'4--\! r4 a''4-- r4 | % 16
  \break
  \mark \default a''4--\f r4 f''4-- r4 | % 17
  a'4-- r4 a''4-- r4 | % 18
  a''4-- r4 f''4-- r4 | % 19
  a'4-- r4 a''4-- r4 | % 20
  bes'4-- r4 f''4-- r4 | % 21
  g'4-- r4 g''4-- r4 | % 22
  g''4-- r4 ees''4-- r4 | % 23
  a'4-- r4 a''4-- r4 | % 24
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
\new DrumStaff \with { instrumentName = "S.D." \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table #'((snare default #f 0) (sidestick cross #f 0))) \override Clef.stencil = ##f } \drummode { \time 4/4 \mark \default R1*4/4 | % 1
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
  \mark \default r4 sn4\f r4 sn4 | % 17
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
  r2 sn8\!\mp sn8 sn8 sn8-> | % 32
 \bar "|." }
\new DrumStaff \with { instrumentName = "B.D./Aux" \override StaffSymbol.line-positions = #'(-1 1) drumStyleTable = #(alist->hash-table #'((bassdrum default #f -1) (crashcymbal cross #f 1) (ridecymbal cross #f 1))) \override Clef.stencil = ##f } \drummode { \time 4/4 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default bd2\mp bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2\< bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1\! | % 16
  \break
  \mark \default cymc2->\f r2 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  \break
  \mark \default bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2\> bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2^\markup { \italic "rit." } bd4 bd4 | % 31
  cymc2->\!\mp r2 | % 32
 \bar "|." } >> >> } }

\bookpart { \header { title = "No. 2"  footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \header { piece = "No. 2" opus = "Aim each short note at the long note it leads to, and let the long note sing. The music grows to its loudest point in the third phrase and then settles into the ending: pace your volume." } << \new StaffGroup << \new Staff \with { instrumentName = "Fl. 1" } { \clef "treble" \time 4/4 \key ees \major \tempo "Moderato" 4 = 88 \mark \default g'4\mp aes'4 bes'2 | % 1
  g'1 | % 2
  f'4 g'4 aes'2 | % 3
  f'1 | % 4
  g'2 bes'2 | % 5
  g'1 | % 6
  bes'4 aes'4 f'2 | % 7
  ees'1 | % 8
  \break
  \mark \default ees''4 ees''4 ees''2 | % 9
  ees''1 | % 10
  d''4 d''4 d''2 | % 11
  d''1 | % 12
  ees''4\< ees''4 ees''2 | % 13
  c''4 c''4 c''2 | % 14
  c''4 c''4 c''2 | % 15
  d''1\! | % 16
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
  \mark \default g''2 g''2 | % 25
  g''1 | % 26
  f''2 f''2 | % 27
  ees''1 | % 28
  ees''4\> ees''4 ees''2 | % 29
  f''4 f''4 f''2 | % 30
  f''2^\markup { \italic "rit." } f''2 | % 31
  g''1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Fl. 2" } { \clef "treble" \time 4/4 \key ees \major \mark \default ees''4\mp ees''4 ees''2 | % 1
  c''1 | % 2
  c''4 c''4 c''2 | % 3
  d''1 | % 4
  ees''2 ees''2 | % 5
  ees''1 | % 6
  f''4 f''4 f''2 | % 7
  g''1 | % 8
  \break
  \mark \default g'4 f'4 ees'2 | % 9
  g'1 | % 10
  f'4 ees'4 d'2 | % 11
  f'1 | % 12
  g'4\< aes'4 bes'2 | % 13
  aes'4 bes'4 c''2 | % 14
  c''4 bes'4 aes'2 | % 15
  bes'1\! | % 16
  \break
  \mark \default ees''4\f ees''4 ees''2 | % 17
  ees''1 | % 18
  d''4 d''4 d''2 | % 19
  ees''1 | % 20
  ees''4 ees''4 ees''2 | % 21
  ees''1 | % 22
  f''4 f''4 f''2 | % 23
  d''1 | % 24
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
\new Staff \with { instrumentName = "Ob. 1" } { \clef "treble" \time 4/4 \key ees \major \mark \default ees'4\mp ees'4 ees'2 | % 1
  c'1 | % 2
  c'4 c'4 c'2 | % 3
  d'1 | % 4
  ees'2 ees'2 | % 5
  ees'1 | % 6
  f'4 f'4 f'2 | % 7
  g'1 | % 8
  \break
  \mark \default bes'4 bes'4 bes'2 | % 9
  bes'1 | % 10
  bes'4 bes'4 bes'2 | % 11
  bes'1 | % 12
  bes'4\< bes'4 bes'2 | % 13
  aes'4 aes'4 aes'2 | % 14
  aes'4 aes'4 aes'2 | % 15
  bes'1\! | % 16
  \break
  \mark \default ees'4\f ees'4 ees'2 | % 17
  ees'1 | % 18
  d'4 d'4 d'2 | % 19
  ees'1 | % 20
  ees'4 ees'4 ees'2 | % 21
  ees'1 | % 22
  f'4 f'4 f'2 | % 23
  d'1 | % 24
  \break
  \mark \default bes'2 bes'2 | % 25
  bes'1 | % 26
  c''2 c''2 | % 27
  c''1 | % 28
  c''4\> c''4 c''2 | % 29
  c''4 c''4 c''2 | % 30
  bes'2^\markup { \italic "rit." } bes'2 | % 31
  bes'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Ob. 2" } { \clef "treble" \time 4/4 \key ees \major \mark \default g'4\mp g'4 g'2 | % 1
  g'1 | % 2
  aes'4 aes'4 aes'2 | % 3
  bes'1 | % 4
  bes'2 bes'2 | % 5
  bes'1 | % 6
  bes'4 bes'4 bes'2 | % 7
  bes'1 | % 8
  \break
  \mark \default ees'4 ees'4 ees'2 | % 9
  ees'1 | % 10
  d'4 d'4 d'2 | % 11
  d'1 | % 12
  ees'4\< ees'4 ees'2 | % 13
  c'4 c'4 c'2 | % 14
  c'4 c'4 c'2 | % 15
  d'1\! | % 16
  \break
  \mark \default bes'4\f bes'4 bes'2 | % 17
  bes'1 | % 18
  bes'4 bes'4 bes'2 | % 19
  g'1 | % 20
  g'4 g'4 g'2 | % 21
  aes'1 | % 22
  aes'4 aes'4 aes'2 | % 23
  bes'1 | % 24
  \break
  \mark \default g'2 g'2 | % 25
  g'1 | % 26
  f'2 f'2 | % 27
  ees'1 | % 28
  ees'4\> ees'4 ees'2 | % 29
  f'4 f'4 f'2 | % 30
  f'2^\markup { \italic "rit." } f'2 | % 31
  g'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bsn. 1" } { \clef "bass" \time 4/4 \key ees \major \mark \default g4\mp g4 g2 | % 1
  g1 | % 2
  aes4 aes4 aes2 | % 3
  bes1 | % 4
  bes2 bes2 | % 5
  bes1 | % 6
  bes4 bes4 bes2 | % 7
  bes1 | % 8
  \break
  \mark \default bes4 bes4 bes2 | % 9
  bes1 | % 10
  bes4 bes4 bes2 | % 11
  bes1 | % 12
  bes4\< bes4 bes2 | % 13
  aes4 aes4 aes2 | % 14
  aes4 aes4 aes2 | % 15
  bes1\! | % 16
  \break
  \mark \default bes4\f bes4 bes2 | % 17
  bes1 | % 18
  bes4 bes4 bes2 | % 19
  g1 | % 20
  g4 g4 g2 | % 21
  aes1 | % 22
  aes4 aes4 aes2 | % 23
  bes1 | % 24
  \break
  \mark \default bes,2 bes,2 | % 25
  bes,1 | % 26
  c2 c2 | % 27
  c1 | % 28
  c4\> c4 c2 | % 29
  c4 c4 c2 | % 30
  bes,2^\markup { \italic "rit." } bes,2 | % 31
  bes,1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bsn. 2" } { \clef "bass" \time 4/4 \key ees \major \mark \default ees4\mp ees4 ees2 | % 1
  ees1 | % 2
  f4 f4 f2 | % 3
  bes1 | % 4
  ees2 ees2 | % 5
  ees1 | % 6
  d4 d4 d2 | % 7
  ees1 | % 8
  \break
  \mark \default ees,4 ees,4 ees,2 | % 9
  ees,1 | % 10
  bes,4 bes,4 bes,2 | % 11
  bes,1 | % 12
  ees,4\< ees,4 ees,2 | % 13
  aes,4 aes,4 aes,2 | % 14
  f,4 f,4 f,2 | % 15
  bes,1\! | % 16
  \break
  \mark \default ees,4\f ees,4 ees,2 | % 17
  ees,1 | % 18
  bes,4 bes,4 bes,2 | % 19
  ees,1 | % 20
  ees,4 ees,4 ees,2 | % 21
  aes,1 | % 22
  f,4 f,4 f,2 | % 23
  bes,1 | % 24
  \break
  \mark \default ees,2 ees,2 | % 25
  ees,1 | % 26
  aes,2 aes,2 | % 27
  aes,1 | % 28
  aes,4\> aes,4 aes,2 | % 29
  f,4 f,4 f,2 | % 30
  d,2^\markup { \italic "rit." } d,2 | % 31
  ees,1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 1" } { \clef "treble" \time 4/4 \key ees \major \mark \default g'4\mp aes'4 bes'2 | % 1
  g'1 | % 2
  f'4 g'4 aes'2 | % 3
  f'1 | % 4
  g'2 bes'2 | % 5
  g'1 | % 6
  bes'4 aes'4 f'2 | % 7
  ees'1 | % 8
  \break
  \mark \default ees''4 ees''4 ees''2 | % 9
  ees''1 | % 10
  d''4 d''4 d''2 | % 11
  d''1 | % 12
  ees''4\< ees''4 ees''2 | % 13
  c''4 c''4 c''2 | % 14
  c''4 c''4 c''2 | % 15
  d''1\! | % 16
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
  \mark \default g'2 g'2 | % 25
  g'1 | % 26
  f'2 f'2 | % 27
  ees'1 | % 28
  ees'4\> ees'4 ees'2 | % 29
  f'4 f'4 f'2 | % 30
  f'2^\markup { \italic "rit." } f'2 | % 31
  g'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 2" } { \clef "treble" \time 4/4 \key ees \major \mark \default ees'4\mp ees'4 ees'2 | % 1
  c'1 | % 2
  c'4 c'4 c'2 | % 3
  d'1 | % 4
  ees'2 ees'2 | % 5
  ees'1 | % 6
  f'4 f'4 f'2 | % 7
  g'1 | % 8
  \break
  \mark \default bes'4 bes'4 bes'2 | % 9
  bes'1 | % 10
  bes'4 bes'4 bes'2 | % 11
  bes'1 | % 12
  bes'4\< bes'4 bes'2 | % 13
  aes'4 aes'4 aes'2 | % 14
  aes'4 aes'4 aes'2 | % 15
  bes'1\! | % 16
  \break
  \mark \default ees'4\f ees'4 ees'2 | % 17
  ees'1 | % 18
  d'4 d'4 d'2 | % 19
  ees'1 | % 20
  ees'4 ees'4 ees'2 | % 21
  ees'1 | % 22
  f'4 f'4 f'2 | % 23
  d'1 | % 24
  \break
  \mark \default bes'2 bes'2 | % 25
  bes'1 | % 26
  c''2 c''2 | % 27
  c''1 | % 28
  c''4\> c''4 c''2 | % 29
  c''4 c''4 c''2 | % 30
  bes'2^\markup { \italic "rit." } bes'2 | % 31
  bes'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 3" } { \clef "treble" \time 4/4 \key ees \major \mark \default g4\mp g4 g2 | % 1
  g1 | % 2
  aes4 aes4 aes2 | % 3
  bes1 | % 4
  bes2 bes2 | % 5
  bes1 | % 6
  bes4 bes4 bes2 | % 7
  bes1 | % 8
  \break
  \mark \default g4 f4 ees2 | % 9
  g1 | % 10
  f4 ees4 d2 | % 11
  f1 | % 12
  g4\< aes4 bes2 | % 13
  aes4 bes4 c'2 | % 14
  c'4 bes4 aes2 | % 15
  bes1\! | % 16
  \break
  \mark \default bes4\f bes4 bes2 | % 17
  bes1 | % 18
  bes4 bes4 bes2 | % 19
  g1 | % 20
  g4 g4 g2 | % 21
  aes1 | % 22
  aes4 aes4 aes2 | % 23
  bes1 | % 24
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
\new Staff \with { instrumentName = "B. Cl." } { \clef "bass" \time 4/4 \key ees \major \mark \default g4\mp g4 g2 | % 1
  g1 | % 2
  aes4 aes4 aes2 | % 3
  bes1 | % 4
  bes2 bes2 | % 5
  bes1 | % 6
  bes4 bes4 bes2 | % 7
  bes1 | % 8
  \break
  \mark \default bes4 bes4 bes2 | % 9
  bes1 | % 10
  bes4 bes4 bes2 | % 11
  bes1 | % 12
  bes4\< bes4 bes2 | % 13
  aes4 aes4 aes2 | % 14
  aes4 aes4 aes2 | % 15
  bes1\! | % 16
  \break
  \mark \default bes4\f bes4 bes2 | % 17
  bes1 | % 18
  bes4 bes4 bes2 | % 19
  g1 | % 20
  g4 g4 g2 | % 21
  aes1 | % 22
  aes4 aes4 aes2 | % 23
  bes1 | % 24
  \break
  \mark \default bes,2 bes,2 | % 25
  bes,1 | % 26
  c2 c2 | % 27
  c1 | % 28
  c4\> c4 c2 | % 29
  c4 c4 c2 | % 30
  bes,2^\markup { \italic "rit." } bes,2 | % 31
  bes,1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "A. Sx. 1" } { \clef "treble" \time 4/4 \key ees \major \mark \default ees'4\mp ees'4 ees'2 | % 1
  c'1 | % 2
  c'4 c'4 c'2 | % 3
  d'1 | % 4
  ees'2 ees'2 | % 5
  ees'1 | % 6
  f'4 f'4 f'2 | % 7
  g'1 | % 8
  \break
  \mark \default bes'4 bes'4 bes'2 | % 9
  bes'1 | % 10
  bes'4 bes'4 bes'2 | % 11
  bes'1 | % 12
  bes'4\< bes'4 bes'2 | % 13
  aes'4 aes'4 aes'2 | % 14
  aes'4 aes'4 aes'2 | % 15
  bes'1\! | % 16
  \break
  \mark \default ees'4\f ees'4 ees'2 | % 17
  ees'1 | % 18
  d'4 d'4 d'2 | % 19
  ees'1 | % 20
  ees'4 ees'4 ees'2 | % 21
  ees'1 | % 22
  f'4 f'4 f'2 | % 23
  d'1 | % 24
  \break
  \mark \default bes2 bes2 | % 25
  bes1 | % 26
  c'2 c'2 | % 27
  c'1 | % 28
  c'4\> c'4 c'2 | % 29
  c'4 c'4 c'2 | % 30
  bes2^\markup { \italic "rit." } bes2 | % 31
  bes1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "A. Sx. 2" } { \clef "treble" \time 4/4 \key ees \major \mark \default g4\mp g4 g2 | % 1
  g1 | % 2
  aes4 aes4 aes2 | % 3
  bes1 | % 4
  bes2 bes2 | % 5
  bes1 | % 6
  bes4 bes4 bes2 | % 7
  bes1 | % 8
  \break
  \mark \default ees'4 ees'4 ees'2 | % 9
  ees'1 | % 10
  d'4 d'4 d'2 | % 11
  d'1 | % 12
  ees'4\< ees'4 ees'2 | % 13
  c'4 c'4 c'2 | % 14
  c'4 c'4 c'2 | % 15
  d'1\! | % 16
  \break
  \mark \default bes4\f bes4 bes2 | % 17
  bes1 | % 18
  bes4 bes4 bes2 | % 19
  g1 | % 20
  g4 g4 g2 | % 21
  aes1 | % 22
  aes4 aes4 aes2 | % 23
  bes1 | % 24
  \break
  \mark \default g'2 g'2 | % 25
  g'1 | % 26
  f'2 f'2 | % 27
  ees'1 | % 28
  ees'4\> ees'4 ees'2 | % 29
  f'4 f'4 f'2 | % 30
  f'2^\markup { \italic "rit." } f'2 | % 31
  g'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "T. Sx." } { \clef "treble_8" \time 4/4 \key ees \major \mark \default g4\mp g4 g2 | % 1
  g1 | % 2
  aes4 aes4 aes2 | % 3
  bes1 | % 4
  bes2 bes2 | % 5
  bes1 | % 6
  bes4 bes4 bes2 | % 7
  bes1 | % 8
  \break
  \mark \default bes4 bes4 bes2 | % 9
  bes1 | % 10
  bes4 bes4 bes2 | % 11
  bes1 | % 12
  bes4\< bes4 bes2 | % 13
  aes4 aes4 aes2 | % 14
  aes4 aes4 aes2 | % 15
  bes1\! | % 16
  \break
  \mark \default bes4\f bes4 bes2 | % 17
  bes1 | % 18
  bes4 bes4 bes2 | % 19
  g1 | % 20
  g4 g4 g2 | % 21
  aes1 | % 22
  aes4 aes4 aes2 | % 23
  bes1 | % 24
  \break
  \mark \default bes2 bes2 | % 25
  bes1 | % 26
  c'2 c'2 | % 27
  c'1 | % 28
  c'4\> c'4 c'2 | % 29
  c'4 c'4 c'2 | % 30
  bes2^\markup { \italic "rit." } bes2 | % 31
  bes1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "B. Sx." } { \clef "bass" \time 4/4 \key ees \major \mark \default ees,4\mp ees,4 ees,2 | % 1
  ees,1 | % 2
  f,4 f,4 f,2 | % 3
  bes,1 | % 4
  ees,2 ees,2 | % 5
  ees,1 | % 6
  d,4 d,4 d,2 | % 7
  ees,1 | % 8
  \break
  \mark \default ees,4 ees,4 ees,2 | % 9
  ees,1 | % 10
  bes,4 bes,4 bes,2 | % 11
  bes,1 | % 12
  ees,4\< ees,4 ees,2 | % 13
  aes,4 aes,4 aes,2 | % 14
  f,4 f,4 f,2 | % 15
  bes,1\! | % 16
  \break
  \mark \default ees,4\f ees,4 ees,2 | % 17
  ees,1 | % 18
  bes,4 bes,4 bes,2 | % 19
  ees,1 | % 20
  ees,4 ees,4 ees,2 | % 21
  aes,1 | % 22
  f,4 f,4 f,2 | % 23
  bes,1 | % 24
  \break
  \mark \default ees,2 ees,2 | % 25
  ees,1 | % 26
  aes,2 aes,2 | % 27
  aes,1 | % 28
  aes,4\> aes,4 aes,2 | % 29
  f,4 f,4 f,2 | % 30
  d,2^\markup { \italic "rit." } d,2 | % 31
  ees,1\!\mp | % 32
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
  \mark \default ees''4 ees''4 ees''2 | % 9
  ees''1 | % 10
  d''4 d''4 d''2 | % 11
  d''1 | % 12
  ees''4\< ees''4 ees''2 | % 13
  c''4 c''4 c''2 | % 14
  c''4 c''4 c''2 | % 15
  d''1\! | % 16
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
  \mark \default g'2 g'2 | % 25
  g'1 | % 26
  f'2 f'2 | % 27
  ees'1 | % 28
  ees'4\> ees'4 ees'2 | % 29
  f'4 f'4 f'2 | % 30
  f'2^\markup { \italic "rit." } f'2 | % 31
  g'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tpt. 2" } { \clef "treble" \time 4/4 \key ees \major \mark \default ees'4\mp ees'4 ees'2 | % 1
  c'1 | % 2
  c'4 c'4 c'2 | % 3
  d'1 | % 4
  ees'2 ees'2 | % 5
  ees'1 | % 6
  f'4 f'4 f'2 | % 7
  g'1 | % 8
  \break
  \mark \default bes'4 bes'4 bes'2 | % 9
  bes'1 | % 10
  bes'4 bes'4 bes'2 | % 11
  bes'1 | % 12
  bes'4\< bes'4 bes'2 | % 13
  aes'4 aes'4 aes'2 | % 14
  aes'4 aes'4 aes'2 | % 15
  bes'1\! | % 16
  \break
  \mark \default ees'4\f ees'4 ees'2 | % 17
  ees'1 | % 18
  d'4 d'4 d'2 | % 19
  ees'1 | % 20
  ees'4 ees'4 ees'2 | % 21
  ees'1 | % 22
  f'4 f'4 f'2 | % 23
  d'1 | % 24
  \break
  \mark \default bes'2 bes'2 | % 25
  bes'1 | % 26
  c''2 c''2 | % 27
  c''1 | % 28
  c''4\> c''4 c''2 | % 29
  c''4 c''4 c''2 | % 30
  bes'2^\markup { \italic "rit." } bes'2 | % 31
  bes'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tpt. 3" } { \clef "treble" \time 4/4 \key ees \major \mark \default g'4\mp g'4 g'2 | % 1
  g'1 | % 2
  aes'4 aes'4 aes'2 | % 3
  bes'1 | % 4
  bes'2 bes'2 | % 5
  bes'1 | % 6
  bes'4 bes'4 bes'2 | % 7
  bes'1 | % 8
  \break
  \mark \default g'4 f'4 ees'2 | % 9
  g'1 | % 10
  f'4 ees'4 d'2 | % 11
  f'1 | % 12
  g'4\< aes'4 bes'2 | % 13
  aes'4 bes'4 c''2 | % 14
  c''4 bes'4 aes'2 | % 15
  bes'1\! | % 16
  \break
  \mark \default bes'4\f bes'4 bes'2 | % 17
  bes'1 | % 18
  bes'4 bes'4 bes'2 | % 19
  g'1 | % 20
  g'4 g'4 g'2 | % 21
  aes'1 | % 22
  aes'4 aes'4 aes'2 | % 23
  bes'1 | % 24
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
\new Staff \with { instrumentName = "Hn. 1" } { \clef "treble" \time 4/4 \key ees \major \mark \default ees'4\mp ees'4 ees'2 | % 1
  c'1 | % 2
  c'4 c'4 c'2 | % 3
  d'1 | % 4
  ees'2 ees'2 | % 5
  ees'1 | % 6
  f'4 f'4 f'2 | % 7
  g'1 | % 8
  \break
  \mark \default bes4 bes4 bes2 | % 9
  bes1 | % 10
  bes4 bes4 bes2 | % 11
  bes1 | % 12
  bes4\< bes4 bes2 | % 13
  aes4 aes4 aes2 | % 14
  aes4 aes4 aes2 | % 15
  bes1\! | % 16
  \break
  \mark \default ees'4\f ees'4 ees'2 | % 17
  ees'1 | % 18
  d'4 d'4 d'2 | % 19
  ees'1 | % 20
  ees'4 ees'4 ees'2 | % 21
  ees'1 | % 22
  f'4 f'4 f'2 | % 23
  d'1 | % 24
  \break
  \mark \default bes2 bes2 | % 25
  bes1 | % 26
  c'2 c'2 | % 27
  c'1 | % 28
  c'4\> c'4 c'2 | % 29
  c'4 c'4 c'2 | % 30
  bes2^\markup { \italic "rit." } bes2 | % 31
  bes1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Hn. 2" } { \clef "treble" \time 4/4 \key ees \major \mark \default g4\mp g4 g2 | % 1
  g1 | % 2
  aes4 aes4 aes2 | % 3
  bes1 | % 4
  bes2 bes2 | % 5
  bes1 | % 6
  bes4 bes4 bes2 | % 7
  bes1 | % 8
  \break
  \mark \default ees'4 ees'4 ees'2 | % 9
  ees'1 | % 10
  d'4 d'4 d'2 | % 11
  d'1 | % 12
  ees'4\< ees'4 ees'2 | % 13
  c'4 c'4 c'2 | % 14
  c'4 c'4 c'2 | % 15
  d'1\! | % 16
  \break
  \mark \default bes4\f bes4 bes2 | % 17
  bes1 | % 18
  bes4 bes4 bes2 | % 19
  g1 | % 20
  g4 g4 g2 | % 21
  aes1 | % 22
  aes4 aes4 aes2 | % 23
  bes1 | % 24
  \break
  \mark \default g'2 g'2 | % 25
  g'1 | % 26
  f'2 f'2 | % 27
  ees'1 | % 28
  ees'4\> ees'4 ees'2 | % 29
  f'4 f'4 f'2 | % 30
  f'2^\markup { \italic "rit." } f'2 | % 31
  g'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 1" } { \clef "bass" \time 4/4 \key ees \major \mark \default ees4\mp ees4 ees2 | % 1
  c1 | % 2
  c4 c4 c2 | % 3
  d1 | % 4
  ees2 ees2 | % 5
  ees1 | % 6
  f4 f4 f2 | % 7
  g1 | % 8
  \break
  \mark \default ees4 ees4 ees2 | % 9
  ees1 | % 10
  d4 d4 d2 | % 11
  d1 | % 12
  ees4\< ees4 ees2 | % 13
  c4 c4 c2 | % 14
  c4 c4 c2 | % 15
  d1\! | % 16
  \break
  \mark \default ees4\f ees4 ees2 | % 17
  ees1 | % 18
  d4 d4 d2 | % 19
  ees1 | % 20
  ees4 ees4 ees2 | % 21
  ees1 | % 22
  f4 f4 f2 | % 23
  d1 | % 24
  \break
  \mark \default g2 g2 | % 25
  g1 | % 26
  f2 f2 | % 27
  ees1 | % 28
  ees4\> ees4 ees2 | % 29
  f4 f4 f2 | % 30
  f2^\markup { \italic "rit." } f2 | % 31
  g1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 2" } { \clef "bass" \time 4/4 \key ees \major \mark \default g4\mp g4 g2 | % 1
  g1 | % 2
  aes4 aes4 aes2 | % 3
  bes1 | % 4
  bes2 bes2 | % 5
  bes1 | % 6
  bes4 bes4 bes2 | % 7
  bes1 | % 8
  \break
  \mark \default bes4 bes4 bes2 | % 9
  bes1 | % 10
  bes4 bes4 bes2 | % 11
  bes1 | % 12
  bes4\< bes4 bes2 | % 13
  aes4 aes4 aes2 | % 14
  aes4 aes4 aes2 | % 15
  bes1\! | % 16
  \break
  \mark \default bes4\f bes4 bes2 | % 17
  bes1 | % 18
  bes4 bes4 bes2 | % 19
  g1 | % 20
  g4 g4 g2 | % 21
  aes1 | % 22
  aes4 aes4 aes2 | % 23
  bes1 | % 24
  \break
  \mark \default bes,2 bes,2 | % 25
  bes,1 | % 26
  c2 c2 | % 27
  c1 | % 28
  c4\> c4 c2 | % 29
  c4 c4 c2 | % 30
  bes,2^\markup { \italic "rit." } bes,2 | % 31
  bes,1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 3" } { \clef "bass" \time 4/4 \key ees \major \mark \default ees4\mp ees4 ees2 | % 1
  ees1 | % 2
  f4 f4 f2 | % 3
  bes1 | % 4
  ees2 ees2 | % 5
  ees1 | % 6
  d4 d4 d2 | % 7
  ees1 | % 8
  \break
  \mark \default ees4 ees4 ees2 | % 9
  ees1 | % 10
  bes4 bes4 bes2 | % 11
  bes1 | % 12
  ees4\< ees4 ees2 | % 13
  aes4 aes4 aes2 | % 14
  f4 f4 f2 | % 15
  bes1\! | % 16
  \break
  \mark \default ees4\f ees4 ees2 | % 17
  ees1 | % 18
  bes4 bes4 bes2 | % 19
  ees1 | % 20
  ees4 ees4 ees2 | % 21
  aes1 | % 22
  f4 f4 f2 | % 23
  bes1 | % 24
  \break
  \mark \default ees2 ees2 | % 25
  ees1 | % 26
  aes2 aes2 | % 27
  aes1 | % 28
  aes4\> aes4 aes2 | % 29
  f4 f4 f2 | % 30
  d2^\markup { \italic "rit." } d2 | % 31
  ees1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Euph." } { \clef "bass" \time 4/4 \key ees \major \mark \default g4\mp g4 g2 | % 1
  g1 | % 2
  aes4 aes4 aes2 | % 3
  bes1 | % 4
  bes2 bes2 | % 5
  bes1 | % 6
  bes4 bes4 bes2 | % 7
  bes1 | % 8
  \break
  \mark \default bes4 bes4 bes2 | % 9
  bes1 | % 10
  bes4 bes4 bes2 | % 11
  bes1 | % 12
  bes4\< bes4 bes2 | % 13
  aes4 aes4 aes2 | % 14
  aes4 aes4 aes2 | % 15
  bes1\! | % 16
  \break
  \mark \default bes4\f bes4 bes2 | % 17
  bes1 | % 18
  bes4 bes4 bes2 | % 19
  g1 | % 20
  g4 g4 g2 | % 21
  aes1 | % 22
  aes4 aes4 aes2 | % 23
  bes1 | % 24
  \break
  \mark \default bes,2 bes,2 | % 25
  bes,1 | % 26
  c2 c2 | % 27
  c1 | % 28
  c4\> c4 c2 | % 29
  c4 c4 c2 | % 30
  bes,2^\markup { \italic "rit." } bes,2 | % 31
  bes,1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Euph. TC" } { \clef "bass" \time 4/4 \key ees \major \mark \default g4\mp g4 g2 | % 1
  g1 | % 2
  aes4 aes4 aes2 | % 3
  bes1 | % 4
  bes2 bes2 | % 5
  bes1 | % 6
  bes4 bes4 bes2 | % 7
  bes1 | % 8
  \break
  \mark \default bes4 bes4 bes2 | % 9
  bes1 | % 10
  bes4 bes4 bes2 | % 11
  bes1 | % 12
  bes4\< bes4 bes2 | % 13
  aes4 aes4 aes2 | % 14
  aes4 aes4 aes2 | % 15
  bes1\! | % 16
  \break
  \mark \default bes4\f bes4 bes2 | % 17
  bes1 | % 18
  bes4 bes4 bes2 | % 19
  g1 | % 20
  g4 g4 g2 | % 21
  aes1 | % 22
  aes4 aes4 aes2 | % 23
  bes1 | % 24
  \break
  \mark \default bes,2 bes,2 | % 25
  bes,1 | % 26
  c2 c2 | % 27
  c1 | % 28
  c4\> c4 c2 | % 29
  c4 c4 c2 | % 30
  bes,2^\markup { \italic "rit." } bes,2 | % 31
  bes,1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tuba" } { \clef "bass" \time 4/4 \key ees \major \mark \default ees,4\mp ees,4 ees,2 | % 1
  ees,1 | % 2
  f,4 f,4 f,2 | % 3
  bes,1 | % 4
  ees,2 ees,2 | % 5
  ees,1 | % 6
  d,4 d,4 d,2 | % 7
  ees,1 | % 8
  \break
  \mark \default ees,4 ees,4 ees,2 | % 9
  ees,1 | % 10
  bes,4 bes,4 bes,2 | % 11
  bes,1 | % 12
  ees,4\< ees,4 ees,2 | % 13
  aes,4 aes,4 aes,2 | % 14
  f,4 f,4 f,2 | % 15
  bes,1\! | % 16
  \break
  \mark \default ees,4\f ees,4 ees,2 | % 17
  ees,1 | % 18
  bes,4 bes,4 bes,2 | % 19
  ees,1 | % 20
  ees,4 ees,4 ees,2 | % 21
  aes,1 | % 22
  f,4 f,4 f,2 | % 23
  bes,1 | % 24
  \break
  \mark \default ees,2 ees,2 | % 25
  ees,1 | % 26
  aes,2 aes,2 | % 27
  aes,1 | % 28
  aes,4\> aes,4 aes,2 | % 29
  f,4 f,4 f,2 | % 30
  d,2^\markup { \italic "rit." } d,2 | % 31
  ees,1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bass" } { \clef "bass" \time 4/4 \key ees \major \mark \default ees,4\mp ees,4 ees,2 | % 1
  ees,1 | % 2
  f,4 f,4 f,2 | % 3
  bes,1 | % 4
  ees,2 ees,2 | % 5
  ees,1 | % 6
  d,4 d,4 d,2 | % 7
  ees,1 | % 8
  \break
  \mark \default ees,4 ees,4 ees,2 | % 9
  ees,1 | % 10
  bes,4 bes,4 bes,2 | % 11
  bes,1 | % 12
  ees,4\< ees,4 ees,2 | % 13
  aes,4 aes,4 aes,2 | % 14
  f,4 f,4 f,2 | % 15
  bes,1\! | % 16
  \break
  \mark \default ees,4\f ees,4 ees,2 | % 17
  ees,1 | % 18
  bes,4 bes,4 bes,2 | % 19
  ees,1 | % 20
  ees,4 ees,4 ees,2 | % 21
  aes,1 | % 22
  f,4 f,4 f,2 | % 23
  bes,1 | % 24
  \break
  \mark \default ees,2 ees,2 | % 25
  ees,1 | % 26
  aes,2 aes,2 | % 27
  aes,1 | % 28
  aes,4\> aes,4 aes,2 | % 29
  f,4 f,4 f,2 | % 30
  d,2^\markup { \italic "rit." } d,2 | % 31
  ees,1\!\mp | % 32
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
\new Staff \with { instrumentName = "Mal." } { \clef "treble" \time 4/4 \key ees \major \mark \default g''4--\mp r4 ees''4-- r4 | % 1
  g'4-- r4 g''4-- r4 | % 2
  aes''4-- r4 f''4-- r4 | % 3
  d''4-- r4 bes'4-- r4 | % 4
  g''4-- r4 ees''4-- r4 | % 5
  g'4-- r4 g''4-- r4 | % 6
  bes'4-- r4 f''4-- r4 | % 7
  g'4-- r4 g''4-- r4 | % 8
  \break
  \mark \default g''4-- r4 ees''4-- r4 | % 9
  g'4-- r4 g''4-- r4 | % 10
  bes'4-- r4 f''4-- r4 | % 11
  d''4-- r4 bes'4-- r4 | % 12
  g''4--\< r4 ees''4-- r4 | % 13
  aes'4-- r4 aes''4-- r4 | % 14
  aes''4-- r4 f''4-- r4 | % 15
  d''4--\! r4 bes'4-- r4 | % 16
  \break
  \mark \default g''4--\f r4 ees''4-- r4 | % 17
  g'4-- r4 g''4-- r4 | % 18
  bes'4-- r4 f''4-- r4 | % 19
  g'4-- r4 g''4-- r4 | % 20
  g''4-- r4 ees''4-- r4 | % 21
  aes'4-- r4 aes''4-- r4 | % 22
  aes''4-- r4 f''4-- r4 | % 23
  d''4-- r4 bes'4-- r4 | % 24
  \break
  \mark \default g''4-- r4 ees''4-- r4 | % 25
  g'4-- r4 g''4-- r4 | % 26
  aes''4-- r4 f''4-- r4 | % 27
  aes'4-- r4 aes''4-- r4 | % 28
  aes''4--\> r4 ees''4-- r4 | % 29
  aes'4-- r4 aes''4-- r4 | % 30
  bes'4--^\markup { \italic "rit." } r4 f''4-- r4 | % 31
  g'4--\!\mp r4 g''4-- r4 | % 32
 \bar "|." }
\new DrumStaff \with { instrumentName = "S.D." \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table #'((snare default #f 0) (sidestick cross #f 0))) \override Clef.stencil = ##f } \drummode { \time 4/4 \mark \default R1*4/4 | % 1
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
  \mark \default r4 sn4\f r4 sn4 | % 17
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
  r2 sn8\!\mp sn8 sn8 sn8-> | % 32
 \bar "|." }
\new DrumStaff \with { instrumentName = "B.D./Aux" \override StaffSymbol.line-positions = #'(-1 1) drumStyleTable = #(alist->hash-table #'((bassdrum default #f -1) (crashcymbal cross #f 1) (ridecymbal cross #f 1))) \override Clef.stencil = ##f } \drummode { \time 4/4 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default bd2\mp bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2\< bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1\! | % 16
  \break
  \mark \default cymc2->\f r2 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  \break
  \mark \default bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2\> bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2^\markup { \italic "rit." } bd4 bd4 | % 31
  cymc2->\!\mp r2 | % 32
 \bar "|." } >> >> } }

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
  \mark \default d''4 d''4 d''2 | % 9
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
  \mark \default c''2 c''2 | % 25
  d''1 | % 26
  c''2 c''2 | % 27
  c''1 | % 28
  d''4\> d''4 d''2 | % 29
  d''4 d''4 d''2 | % 30
  c''2^\markup { \italic "rit." } c''2 | % 31
  c''1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Fl. 2" } { \clef "treble" \time 4/4 \key f \major \mark \default c''4\mp c''4 c''2 | % 1
  c''2 c''4 c''4 | % 2
  c''4 c''4 c''2 | % 3
  d''2 d''4 d''4 | % 4
  d''2 d''2 | % 5
  c''2 c''4 c''4 | % 6
  c''4 c''4 c''2 | % 7
  c''1 | % 8
  \break
  \mark \default f'4 g'4 f'2 | % 9
  g'2 e'4 d'4 | % 10
  e'4 f'4 e'2 | % 11
  f'2 d'4 c'4 | % 12
  f'4\< e'4 f'2 | % 13
  g'4 f'4 g'2 | % 14
  a'4 bes'4 bes'2 | % 15
  g'1\! | % 16
  \break
  \mark \default c''4\f c''4 c''2 | % 17
  c''2 c''4 c''4 | % 18
  c''4 c''4 c''2 | % 19
  d''2 d''4 d''4 | % 20
  d''4 d''4 d''2 | % 21
  f''2 f''4 f''4 | % 22
  d''4 d''4 d''2 | % 23
  c''1 | % 24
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
\new Staff \with { instrumentName = "Ob. 1" } { \clef "treble" \time 4/4 \key f \major \mark \default c''4\mp c''4 c''2 | % 1
  c''2 c''4 c''4 | % 2
  c''4 c''4 c''2 | % 3
  d''2 d''4 d''4 | % 4
  d''2 d''2 | % 5
  c''2 c''4 c''4 | % 6
  c''4 c''4 c''2 | % 7
  c''1 | % 8
  \break
  \mark \default bes'4 bes'4 bes'2 | % 9
  g'2 g'4 g'4 | % 10
  g'4 g'4 g'2 | % 11
  a'2 a'4 a'4 | % 12
  bes'4\< bes'4 bes'2 | % 13
  g'4 g'4 g'2 | % 14
  f'4 f'4 f'2 | % 15
  g'1\! | % 16
  \break
  \mark \default c'4\f c'4 c'2 | % 17
  c'2 c'4 c'4 | % 18
  c'4 c'4 c'2 | % 19
  d'2 d'4 d'4 | % 20
  d'4 d'4 d'2 | % 21
  f'2 f'4 f'4 | % 22
  d'4 d'4 d'2 | % 23
  c'1 | % 24
  \break
  \mark \default a'2 a'2 | % 25
  a'1 | % 26
  a'2 a'2 | % 27
  a'1 | % 28
  f'4\> f'4 f'2 | % 29
  g'4 g'4 g'2 | % 30
  g'2^\markup { \italic "rit." } g'2 | % 31
  a'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Ob. 2" } { \clef "treble" \time 4/4 \key f \major \mark \default f'4\mp f'4 f'2 | % 1
  g'2 g'4 g'4 | % 2
  g'4 g'4 g'2 | % 3
  f'2 f'4 f'4 | % 4
  f'2 f'2 | % 5
  g'2 g'4 g'4 | % 6
  g'4 g'4 g'2 | % 7
  a'1 | % 8
  \break
  \mark \default d''4 d''4 d''2 | % 9
  c''2 c''4 c''4 | % 10
  c''4 c''4 c''2 | % 11
  d''2 d''4 d''4 | % 12
  d''4\< d''4 d''2 | % 13
  c''4 c''4 c''2 | % 14
  c''4 c''4 c''2 | % 15
  c''1\! | % 16
  \break
  \mark \default f'4\f f'4 f'2 | % 17
  g'2 g'4 g'4 | % 18
  a'4 a'4 a'2 | % 19
  bes'2 bes'4 bes'4 | % 20
  bes'4 bes'4 bes'2 | % 21
  c''2 c''4 c''4 | % 22
  bes'4 bes'4 bes'2 | % 23
  g'1 | % 24
  \break
  \mark \default c''2 c''2 | % 25
  d''1 | % 26
  c''2 c''2 | % 27
  c''1 | % 28
  d''4\> d''4 d''2 | % 29
  d''4 d''4 d''2 | % 30
  c''2^\markup { \italic "rit." } c''2 | % 31
  c''1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bsn. 1" } { \clef "bass" \time 4/4 \key f \major \mark \default f4\mp f4 f2 | % 1
  g2 g4 g4 | % 2
  g4 g4 g2 | % 3
  f2 f4 f4 | % 4
  f2 f2 | % 5
  g2 g4 g4 | % 6
  g4 g4 g2 | % 7
  a1 | % 8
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
  \mark \default f4\f f4 f2 | % 17
  g2 g4 g4 | % 18
  a4 a4 a2 | % 19
  bes2 bes4 bes4 | % 20
  bes4 bes4 bes2 | % 21
  c'2 c'4 c'4 | % 22
  bes4 bes4 bes2 | % 23
  g1 | % 24
  \break
  \mark \default a2 a2 | % 25
  a1 | % 26
  a2 a2 | % 27
  a1 | % 28
  f4\> f4 f2 | % 29
  g4 g4 g2 | % 30
  g2^\markup { \italic "rit." } g2 | % 31
  a1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bsn. 2" } { \clef "bass" \time 4/4 \key f \major \mark \default a,4\mp a,4 a,2 | % 1
  e,2 e,4 e,4 | % 2
  e,4 e,4 e,2 | % 3
  f,2 f,4 f,4 | % 4
  bes,2 bes,2 | % 5
  e,2 e,4 e,4 | % 6
  e,4 e,4 e,2 | % 7
  f,1 | % 8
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
  \mark \default a,4\f a,4 a,2 | % 17
  e,2 e,4 e,4 | % 18
  f,4 f,4 f,2 | % 19
  bes,2 bes,4 bes,4 | % 20
  bes,4 bes,4 bes,2 | % 21
  f,2 f,4 f,4 | % 22
  g,4 g,4 g,2 | % 23
  e,1 | % 24
  \break
  \mark \default f,2 f,2 | % 25
  d,1 | % 26
  a,2 a,2 | % 27
  a,1 | % 28
  bes,4\> bes,4 bes,2 | % 29
  g,4 g,4 g,2 | % 30
  e,2^\markup { \italic "rit." } e,2 | % 31
  f,1\!\mp | % 32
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
  \mark \default d''4 d''4 d''2 | % 9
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
  \mark \default c''2 c''2 | % 25
  d''1 | % 26
  c''2 c''2 | % 27
  c''1 | % 28
  d''4\> d''4 d''2 | % 29
  d''4 d''4 d''2 | % 30
  c''2^\markup { \italic "rit." } c''2 | % 31
  c''1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 2" } { \clef "treble" \time 4/4 \key f \major \mark \default c''4\mp c''4 c''2 | % 1
  c''2 c''4 c''4 | % 2
  c''4 c''4 c''2 | % 3
  d''2 d''4 d''4 | % 4
  d''2 d''2 | % 5
  c''2 c''4 c''4 | % 6
  c''4 c''4 c''2 | % 7
  c''1 | % 8
  \break
  \mark \default bes'4 bes'4 bes'2 | % 9
  g'2 g'4 g'4 | % 10
  g'4 g'4 g'2 | % 11
  a'2 a'4 a'4 | % 12
  bes'4\< bes'4 bes'2 | % 13
  g'4 g'4 g'2 | % 14
  f'4 f'4 f'2 | % 15
  g'1\! | % 16
  \break
  \mark \default c''4\f c''4 c''2 | % 17
  c''2 c''4 c''4 | % 18
  c''4 c''4 c''2 | % 19
  d''2 d''4 d''4 | % 20
  d''4 d''4 d''2 | % 21
  f''2 f''4 f''4 | % 22
  d''4 d''4 d''2 | % 23
  c''1 | % 24
  \break
  \mark \default a'2 a'2 | % 25
  a'1 | % 26
  a'2 a'2 | % 27
  a'1 | % 28
  f'4\> f'4 f'2 | % 29
  g'4 g'4 g'2 | % 30
  g'2^\markup { \italic "rit." } g'2 | % 31
  a'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 3" } { \clef "treble" \time 4/4 \key f \major \mark \default f4\mp f4 f2 | % 1
  g2 g4 g4 | % 2
  g4 g4 g2 | % 3
  f2 f4 f4 | % 4
  f2 f2 | % 5
  g2 g4 g4 | % 6
  g4 g4 g2 | % 7
  a1 | % 8
  \break
  \mark \default f'4 g'4 f'2 | % 9
  g'2 e'4 d'4 | % 10
  e'4 f'4 e'2 | % 11
  f'2 d'4 c'4 | % 12
  f'4\< e'4 f'2 | % 13
  g'4 f'4 g'2 | % 14
  a'4 bes'4 bes'2 | % 15
  g'1\! | % 16
  \break
  \mark \default f4\f f4 f2 | % 17
  g2 g4 g4 | % 18
  a4 a4 a2 | % 19
  bes2 bes4 bes4 | % 20
  bes4 bes4 bes2 | % 21
  c'2 c'4 c'4 | % 22
  bes4 bes4 bes2 | % 23
  g1 | % 24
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
\new Staff \with { instrumentName = "B. Cl." } { \clef "bass" \time 4/4 \key f \major \mark \default f4\mp f4 f2 | % 1
  g2 g4 g4 | % 2
  g4 g4 g2 | % 3
  f2 f4 f4 | % 4
  f2 f2 | % 5
  g2 g4 g4 | % 6
  g4 g4 g2 | % 7
  a1 | % 8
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
  \mark \default f,4\f f,4 f,2 | % 17
  g,2 g,4 g,4 | % 18
  a,4 a,4 a,2 | % 19
  bes,2 bes,4 bes,4 | % 20
  bes,4 bes,4 bes,2 | % 21
  c2 c4 c4 | % 22
  bes,4 bes,4 bes,2 | % 23
  g,1 | % 24
  \break
  \mark \default a2 a2 | % 25
  a1 | % 26
  a2 a2 | % 27
  a1 | % 28
  f4\> f4 f2 | % 29
  g4 g4 g2 | % 30
  g2^\markup { \italic "rit." } g2 | % 31
  a1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "A. Sx. 1" } { \clef "treble" \time 4/4 \key f \major \mark \default c'4\mp c'4 c'2 | % 1
  c'2 c'4 c'4 | % 2
  c'4 c'4 c'2 | % 3
  d'2 d'4 d'4 | % 4
  d'2 d'2 | % 5
  c'2 c'4 c'4 | % 6
  c'4 c'4 c'2 | % 7
  c'1 | % 8
  \break
  \mark \default bes'4 bes'4 bes'2 | % 9
  g'2 g'4 g'4 | % 10
  g'4 g'4 g'2 | % 11
  a'2 a'4 a'4 | % 12
  bes'4\< bes'4 bes'2 | % 13
  g'4 g'4 g'2 | % 14
  f'4 f'4 f'2 | % 15
  g'1\! | % 16
  \break
  \mark \default c'4\f c'4 c'2 | % 17
  c'2 c'4 c'4 | % 18
  c'4 c'4 c'2 | % 19
  d'2 d'4 d'4 | % 20
  d'4 d'4 d'2 | % 21
  f'2 f'4 f'4 | % 22
  d'4 d'4 d'2 | % 23
  c'1 | % 24
  \break
  \mark \default a'2 a'2 | % 25
  a'1 | % 26
  a'2 a'2 | % 27
  a'1 | % 28
  f'4\> f'4 f'2 | % 29
  g'4 g'4 g'2 | % 30
  g'2^\markup { \italic "rit." } g'2 | % 31
  a'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "A. Sx. 2" } { \clef "treble" \time 4/4 \key f \major \mark \default f'4\mp f'4 f'2 | % 1
  g'2 g'4 g'4 | % 2
  g'4 g'4 g'2 | % 3
  f'2 f'4 f'4 | % 4
  f'2 f'2 | % 5
  g'2 g'4 g'4 | % 6
  g'4 g'4 g'2 | % 7
  a'1 | % 8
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
  \mark \default f4\f f4 f2 | % 17
  g2 g4 g4 | % 18
  a4 a4 a2 | % 19
  bes2 bes4 bes4 | % 20
  bes4 bes4 bes2 | % 21
  c'2 c'4 c'4 | % 22
  bes4 bes4 bes2 | % 23
  g1 | % 24
  \break
  \mark \default c'2 c'2 | % 25
  d'1 | % 26
  c'2 c'2 | % 27
  c'1 | % 28
  d'4\> d'4 d'2 | % 29
  d'4 d'4 d'2 | % 30
  c'2^\markup { \italic "rit." } c'2 | % 31
  c'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "T. Sx." } { \clef "treble_8" \time 4/4 \key f \major \mark \default f4\mp f4 f2 | % 1
  g2 g4 g4 | % 2
  g4 g4 g2 | % 3
  f2 f4 f4 | % 4
  f2 f2 | % 5
  g2 g4 g4 | % 6
  g4 g4 g2 | % 7
  a1 | % 8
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
  \mark \default f4\f f4 f2 | % 17
  g2 g4 g4 | % 18
  a4 a4 a2 | % 19
  bes2 bes4 bes4 | % 20
  bes4 bes4 bes2 | % 21
  c'2 c'4 c'4 | % 22
  bes4 bes4 bes2 | % 23
  g1 | % 24
  \break
  \mark \default a2 a2 | % 25
  a1 | % 26
  a2 a2 | % 27
  a1 | % 28
  f4\> f4 f2 | % 29
  g4 g4 g2 | % 30
  g2^\markup { \italic "rit." } g2 | % 31
  a1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "B. Sx." } { \clef "bass" \time 4/4 \key f \major \mark \default a,4\mp a,4 a,2 | % 1
  e,2 e,4 e,4 | % 2
  e,4 e,4 e,2 | % 3
  f,2 f,4 f,4 | % 4
  bes,2 bes,2 | % 5
  e,2 e,4 e,4 | % 6
  e,4 e,4 e,2 | % 7
  f,1 | % 8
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
  \mark \default a,4\f a,4 a,2 | % 17
  e,2 e,4 e,4 | % 18
  f,4 f,4 f,2 | % 19
  bes,2 bes,4 bes,4 | % 20
  bes,4 bes,4 bes,2 | % 21
  f,2 f,4 f,4 | % 22
  g,4 g,4 g,2 | % 23
  e,1 | % 24
  \break
  \mark \default f,2 f,2 | % 25
  d,1 | % 26
  a,2 a,2 | % 27
  a,1 | % 28
  bes,4\> bes,4 bes,2 | % 29
  g,4 g,4 g,2 | % 30
  e,2^\markup { \italic "rit." } e,2 | % 31
  f,1\!\mp | % 32
 \bar "|." } >>
\new StaffGroup << \new Staff \with { instrumentName = "Tpt. 1" } { \clef "treble" \time 4/4 \key f \major \mark \default f'4\mp e'4 f'2 | % 1
  e'2 g'4 a'4 | % 2
  e'4 d'4 e'2 | % 3
  d'2 f'4 g'4 | % 4
  f'2 f'2 | % 5
  e'2 g'4 a'4 | % 6
  c''4 bes'4 g'2 | % 7
  f'1 | % 8
  \break
  \mark \default d''4 d''4 d''2 | % 9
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
  \mark \default c''2 c''2 | % 25
  d''1 | % 26
  c''2 c''2 | % 27
  c''1 | % 28
  d''4\> d''4 d''2 | % 29
  d''4 d''4 d''2 | % 30
  c''2^\markup { \italic "rit." } c''2 | % 31
  c''1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tpt. 2" } { \clef "treble" \time 4/4 \key f \major \mark \default c''4\mp c''4 c''2 | % 1
  c''2 c''4 c''4 | % 2
  c''4 c''4 c''2 | % 3
  d''2 d''4 d''4 | % 4
  d''2 d''2 | % 5
  c''2 c''4 c''4 | % 6
  c''4 c''4 c''2 | % 7
  c''1 | % 8
  \break
  \mark \default bes'4 bes'4 bes'2 | % 9
  g'2 g'4 g'4 | % 10
  g'4 g'4 g'2 | % 11
  a'2 a'4 a'4 | % 12
  bes'4\< bes'4 bes'2 | % 13
  g'4 g'4 g'2 | % 14
  f'4 f'4 f'2 | % 15
  g'1\! | % 16
  \break
  \mark \default c'4\f c'4 c'2 | % 17
  c'2 c'4 c'4 | % 18
  c'4 c'4 c'2 | % 19
  d'2 d'4 d'4 | % 20
  d'4 d'4 d'2 | % 21
  f'2 f'4 f'4 | % 22
  d'4 d'4 d'2 | % 23
  c'1 | % 24
  \break
  \mark \default a'2 a'2 | % 25
  a'1 | % 26
  a'2 a'2 | % 27
  a'1 | % 28
  f'4\> f'4 f'2 | % 29
  g'4 g'4 g'2 | % 30
  g'2^\markup { \italic "rit." } g'2 | % 31
  a'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tpt. 3" } { \clef "treble" \time 4/4 \key f \major \mark \default f'4\mp f'4 f'2 | % 1
  g'2 g'4 g'4 | % 2
  g'4 g'4 g'2 | % 3
  f'2 f'4 f'4 | % 4
  f'2 f'2 | % 5
  g'2 g'4 g'4 | % 6
  g'4 g'4 g'2 | % 7
  a'1 | % 8
  \break
  \mark \default f'4 g'4 f'2 | % 9
  g'2 e'4 d'4 | % 10
  e'4 f'4 e'2 | % 11
  f'2 d'4 c'4 | % 12
  f'4\< e'4 f'2 | % 13
  g'4 f'4 g'2 | % 14
  a'4 bes'4 bes'2 | % 15
  g'1\! | % 16
  \break
  \mark \default f'4\f f'4 f'2 | % 17
  g'2 g'4 g'4 | % 18
  a'4 a'4 a'2 | % 19
  bes'2 bes'4 bes'4 | % 20
  bes'4 bes'4 bes'2 | % 21
  c''2 c''4 c''4 | % 22
  bes'4 bes'4 bes'2 | % 23
  g'1 | % 24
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
\new Staff \with { instrumentName = "Hn. 1" } { \clef "treble" \time 4/4 \key f \major \mark \default c'4\mp c'4 c'2 | % 1
  c'2 c'4 c'4 | % 2
  c'4 c'4 c'2 | % 3
  d'2 d'4 d'4 | % 4
  d'2 d'2 | % 5
  c'2 c'4 c'4 | % 6
  c'4 c'4 c'2 | % 7
  c'1 | % 8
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
  \mark \default c'4\f c'4 c'2 | % 17
  c'2 c'4 c'4 | % 18
  c'4 c'4 c'2 | % 19
  d'2 d'4 d'4 | % 20
  d'4 d'4 d'2 | % 21
  f'2 f'4 f'4 | % 22
  d'4 d'4 d'2 | % 23
  c'1 | % 24
  \break
  \mark \default a2 a2 | % 25
  a1 | % 26
  a2 a2 | % 27
  a1 | % 28
  f4\> f4 f2 | % 29
  g4 g4 g2 | % 30
  g2^\markup { \italic "rit." } g2 | % 31
  a1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Hn. 2" } { \clef "treble" \time 4/4 \key f \major \mark \default f4\mp f4 f2 | % 1
  g2 g4 g4 | % 2
  g4 g4 g2 | % 3
  f2 f4 f4 | % 4
  f2 f2 | % 5
  g2 g4 g4 | % 6
  g4 g4 g2 | % 7
  a1 | % 8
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
  \mark \default f4\f f4 f2 | % 17
  g2 g4 g4 | % 18
  a4 a4 a2 | % 19
  bes2 bes4 bes4 | % 20
  bes4 bes4 bes2 | % 21
  c'2 c'4 c'4 | % 22
  bes4 bes4 bes2 | % 23
  g1 | % 24
  \break
  \mark \default c'2 c'2 | % 25
  d'1 | % 26
  c'2 c'2 | % 27
  c'1 | % 28
  d'4\> d'4 d'2 | % 29
  d'4 d'4 d'2 | % 30
  c'2^\markup { \italic "rit." } c'2 | % 31
  c'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 1" } { \clef "bass" \time 4/4 \key f \major \mark \default c4\mp c4 c2 | % 1
  c2 c4 c4 | % 2
  c4 c4 c2 | % 3
  d2 d4 d4 | % 4
  d2 d2 | % 5
  c2 c4 c4 | % 6
  c4 c4 c2 | % 7
  c1 | % 8
  \break
  \mark \default d4 d4 d2 | % 9
  c2 c4 c4 | % 10
  c4 c4 c2 | % 11
  d2 d4 d4 | % 12
  d4\< d4 d2 | % 13
  c4 c4 c2 | % 14
  c4 c4 c2 | % 15
  c1\! | % 16
  \break
  \mark \default c4\f c4 c2 | % 17
  c2 c4 c4 | % 18
  c4 c4 c2 | % 19
  d2 d4 d4 | % 20
  d4 d4 d2 | % 21
  f2 f4 f4 | % 22
  d4 d4 d2 | % 23
  c1 | % 24
  \break
  \mark \default c2 c2 | % 25
  d1 | % 26
  c2 c2 | % 27
  c1 | % 28
  d4\> d4 d2 | % 29
  d4 d4 d2 | % 30
  c2^\markup { \italic "rit." } c2 | % 31
  c1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 2" } { \clef "bass" \time 4/4 \key f \major \mark \default f4\mp f4 f2 | % 1
  g2 g4 g4 | % 2
  g4 g4 g2 | % 3
  f2 f4 f4 | % 4
  f2 f2 | % 5
  g2 g4 g4 | % 6
  g4 g4 g2 | % 7
  a1 | % 8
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
  \mark \default f,4\f f,4 f,2 | % 17
  g,2 g,4 g,4 | % 18
  a,4 a,4 a,2 | % 19
  bes,2 bes,4 bes,4 | % 20
  bes,4 bes,4 bes,2 | % 21
  c2 c4 c4 | % 22
  bes,4 bes,4 bes,2 | % 23
  g,1 | % 24
  \break
  \mark \default a2 a2 | % 25
  a1 | % 26
  a2 a2 | % 27
  a1 | % 28
  f4\> f4 f2 | % 29
  g4 g4 g2 | % 30
  g2^\markup { \italic "rit." } g2 | % 31
  a1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 3" } { \clef "bass" \time 4/4 \key f \major \mark \default a4\mp a4 a2 | % 1
  e2 e4 e4 | % 2
  e4 e4 e2 | % 3
  f2 f4 f4 | % 4
  bes2 bes2 | % 5
  e2 e4 e4 | % 6
  e4 e4 e2 | % 7
  f1 | % 8
  \break
  \mark \default bes4 bes4 bes2 | % 9
  e2 e4 e4 | % 10
  e4 e4 e2 | % 11
  d2 d4 d4 | % 12
  bes4\< bes4 bes2 | % 13
  e4 e4 e2 | % 14
  f4 f4 f2 | % 15
  e1\! | % 16
  \break
  \mark \default a4\f a4 a2 | % 17
  e2 e4 e4 | % 18
  f4 f4 f2 | % 19
  bes2 bes4 bes4 | % 20
  bes4 bes4 bes2 | % 21
  f2 f4 f4 | % 22
  g4 g4 g2 | % 23
  e1 | % 24
  \break
  \mark \default f2 f2 | % 25
  d1 | % 26
  a2 a2 | % 27
  a1 | % 28
  bes4\> bes4 bes2 | % 29
  g4 g4 g2 | % 30
  e2^\markup { \italic "rit." } e2 | % 31
  f1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Euph." } { \clef "bass" \time 4/4 \key f \major \mark \default f4\mp f4 f2 | % 1
  g2 g4 g4 | % 2
  g4 g4 g2 | % 3
  f2 f4 f4 | % 4
  f2 f2 | % 5
  g2 g4 g4 | % 6
  g4 g4 g2 | % 7
  a1 | % 8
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
  \mark \default f,4\f f,4 f,2 | % 17
  g,2 g,4 g,4 | % 18
  a,4 a,4 a,2 | % 19
  bes,2 bes,4 bes,4 | % 20
  bes,4 bes,4 bes,2 | % 21
  c2 c4 c4 | % 22
  bes,4 bes,4 bes,2 | % 23
  g,1 | % 24
  \break
  \mark \default a2 a2 | % 25
  a1 | % 26
  a2 a2 | % 27
  a1 | % 28
  f4\> f4 f2 | % 29
  g4 g4 g2 | % 30
  g2^\markup { \italic "rit." } g2 | % 31
  a1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Euph. TC" } { \clef "bass" \time 4/4 \key f \major \mark \default f4\mp f4 f2 | % 1
  g2 g4 g4 | % 2
  g4 g4 g2 | % 3
  f2 f4 f4 | % 4
  f2 f2 | % 5
  g2 g4 g4 | % 6
  g4 g4 g2 | % 7
  a1 | % 8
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
  \mark \default f,4\f f,4 f,2 | % 17
  g,2 g,4 g,4 | % 18
  a,4 a,4 a,2 | % 19
  bes,2 bes,4 bes,4 | % 20
  bes,4 bes,4 bes,2 | % 21
  c2 c4 c4 | % 22
  bes,4 bes,4 bes,2 | % 23
  g,1 | % 24
  \break
  \mark \default a2 a2 | % 25
  a1 | % 26
  a2 a2 | % 27
  a1 | % 28
  f4\> f4 f2 | % 29
  g4 g4 g2 | % 30
  g2^\markup { \italic "rit." } g2 | % 31
  a1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tuba" } { \clef "bass" \time 4/4 \key f \major \mark \default a,4\mp a,4 a,2 | % 1
  e,2 e,4 e,4 | % 2
  e,4 e,4 e,2 | % 3
  f,2 f,4 f,4 | % 4
  bes,2 bes,2 | % 5
  e,2 e,4 e,4 | % 6
  e,4 e,4 e,2 | % 7
  f,1 | % 8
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
  \mark \default a,4\f a,4 a,2 | % 17
  e,2 e,4 e,4 | % 18
  f,4 f,4 f,2 | % 19
  bes,2 bes,4 bes,4 | % 20
  bes,4 bes,4 bes,2 | % 21
  f,2 f,4 f,4 | % 22
  g,4 g,4 g,2 | % 23
  e,1 | % 24
  \break
  \mark \default f,2 f,2 | % 25
  d,1 | % 26
  a,2 a,2 | % 27
  a,1 | % 28
  bes,4\> bes,4 bes,2 | % 29
  g,4 g,4 g,2 | % 30
  e,2^\markup { \italic "rit." } e,2 | % 31
  f,1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bass" } { \clef "bass" \time 4/4 \key f \major \mark \default a,4\mp a,4 a,2 | % 1
  e,2 e,4 e,4 | % 2
  e,4 e,4 e,2 | % 3
  f,2 f,4 f,4 | % 4
  bes,2 bes,2 | % 5
  e,2 e,4 e,4 | % 6
  e,4 e,4 e,2 | % 7
  f,1 | % 8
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
  \mark \default a,4\f a,4 a,2 | % 17
  e,2 e,4 e,4 | % 18
  f,4 f,4 f,2 | % 19
  bes,2 bes,4 bes,4 | % 20
  bes,4 bes,4 bes,2 | % 21
  f,2 f,4 f,4 | % 22
  g,4 g,4 g,2 | % 23
  e,1 | % 24
  \break
  \mark \default f,2 f,2 | % 25
  d,1 | % 26
  a,2 a,2 | % 27
  a,1 | % 28
  bes,4\> bes,4 bes,2 | % 29
  g,4 g,4 g,2 | % 30
  e,2^\markup { \italic "rit." } e,2 | % 31
  f,1\!\mp | % 32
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
\new Staff \with { instrumentName = "Mal." } { \clef "treble" \time 4/4 \key f \major \mark \default a''4--\mp r4 f''4-- r4 | % 1
  g'4-- r4 g''4-- r4 | % 2
  g''4-- r4 e''4-- r4 | % 3
  a'4-- r4 a''4-- r4 | % 4
  bes'4-- r4 f''4-- r4 | % 5
  g'4-- r4 g''4-- r4 | % 6
  g''4-- r4 e''4-- r4 | % 7
  a'4-- r4 a''4-- r4 | % 8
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
  \mark \default a''4--\f r4 f''4-- r4 | % 17
  g'4-- r4 g''4-- r4 | % 18
  a''4-- r4 f''4-- r4 | % 19
  g'4-- r4 g''4-- r4 | % 20
  bes'4-- r4 f''4-- r4 | % 21
  a'4-- r4 a''4-- r4 | % 22
  g''4-- r4 d''4-- r4 | % 23
  g'4-- r4 g''4-- r4 | % 24
  \break
  \mark \default a''4-- r4 f''4-- r4 | % 25
  a'4-- r4 a''4-- r4 | % 26
  a''4-- r4 e''4-- r4 | % 27
  a'4-- r4 a''4-- r4 | % 28
  bes'4--\> r4 f''4-- r4 | % 29
  g'4-- r4 g''4-- r4 | % 30
  g''4--^\markup { \italic "rit." } r4 e''4-- r4 | % 31
  a'4--\!\mp r4 a''4-- r4 | % 32
 \bar "|." }
\new DrumStaff \with { instrumentName = "S.D." \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table #'((snare default #f 0) (sidestick cross #f 0))) \override Clef.stencil = ##f } \drummode { \time 4/4 \mark \default R1*4/4 | % 1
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
  \mark \default r4 sn4\f r4 sn4 | % 17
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
  r2 sn8\!\mp sn8 sn8 sn8-> | % 32
 \bar "|." }
\new DrumStaff \with { instrumentName = "B.D./Aux" \override StaffSymbol.line-positions = #'(-1 1) drumStyleTable = #(alist->hash-table #'((bassdrum default #f -1) (crashcymbal cross #f 1) (ridecymbal cross #f 1))) \override Clef.stencil = ##f } \drummode { \time 4/4 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default bd2\mp bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2\< bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1\! | % 16
  \break
  \mark \default cymc2->\f r2 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  \break
  \mark \default bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2\> bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2^\markup { \italic "rit." } bd4 bd4 | % 31
  cymc2->\!\mp r2 | % 32
 \bar "|." } >> >> } }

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
  \mark \default g''2 g''2 | % 9
  g''4 g''4 g''2 | % 10
  f''2 f''2 | % 11
  d''4 d''4 d''2 | % 12
  f''2\< f''2 | % 13
  ees''2 ees''2 | % 14
  c''2 c''2 | % 15
  c''1\! | % 16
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
\new Staff \with { instrumentName = "Fl. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default f''2\mp f''2 | % 1
  ees''4 ees''4 ees''2 | % 2
  c''2 c''2 | % 3
  c''4 c''4 c''2 | % 4
  d''4 d''4 d''2 | % 5
  c''4 c''4 c''2 | % 6
  c''2 c''2 | % 7
  d''1 | % 8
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
  \mark \default d''2\f d''2 | % 17
  c''4 c''4 c''2 | % 18
  c''2 c''2 | % 19
  d''4 d''4 d''2 | % 20
  ees''2 ees''2 | % 21
  f''4 f''4 f''2 | % 22
  c''2 c''2 | % 23
  c''1 | % 24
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
\new Staff \with { instrumentName = "Ob. 1" } { \clef "treble" \time 4/4 \key bes \major \mark \default f'2\mp f'2 | % 1
  ees'4 ees'4 ees'2 | % 2
  c'2 c'2 | % 3
  c'4 c'4 c'2 | % 4
  d'4 d'4 d'2 | % 5
  c'4 c'4 c'2 | % 6
  c'2 c'2 | % 7
  d'1 | % 8
  \break
  \mark \default bes'2 bes'2 | % 9
  c''4 c''4 c''2 | % 10
  a'2 a'2 | % 11
  bes'4 bes'4 bes'2 | % 12
  bes'2\< bes'2 | % 13
  g'2 g'2 | % 14
  g'2 g'2 | % 15
  a'1\! | % 16
  \break
  \mark \default d'2\f d'2 | % 17
  c'4 c'4 c'2 | % 18
  c'2 c'2 | % 19
  d'4 d'4 d'2 | % 20
  ees'2 ees'2 | % 21
  f'4 f'4 f'2 | % 22
  c'2 c'2 | % 23
  c'1 | % 24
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
\new Staff \with { instrumentName = "Ob. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default f'2\mp f'2 | % 1
  g'4 g'4 g'2 | % 2
  g'2 g'2 | % 3
  f'4 f'4 f'2 | % 4
  f'4 f'4 f'2 | % 5
  g'4 g'4 g'2 | % 6
  f'2 f'2 | % 7
  f'1 | % 8
  \break
  \mark \default g'2 g'2 | % 9
  g'4 g'4 g'2 | % 10
  f'2 f'2 | % 11
  d'4 d'4 d'2 | % 12
  f'2\< f'2 | % 13
  ees'2 ees'2 | % 14
  c'2 c'2 | % 15
  c'1\! | % 16
  \break
  \mark \default f'2\f f'2 | % 17
  g'4 g'4 g'2 | % 18
  f'2 f'2 | % 19
  bes'4 bes'4 bes'2 | % 20
  g'2 g'2 | % 21
  f'4 f'4 f'2 | % 22
  g'2 g'2 | % 23
  a'1 | % 24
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
\new Staff \with { instrumentName = "Bsn. 1" } { \clef "bass" \time 4/4 \key bes \major \mark \default f2\mp f2 | % 1
  g4 g4 g2 | % 2
  g2 g2 | % 3
  f4 f4 f2 | % 4
  f4 f4 f2 | % 5
  g4 g4 g2 | % 6
  f2 f2 | % 7
  f1 | % 8
  \break
  \mark \default bes2 bes2 | % 9
  c'4 c'4 c'2 | % 10
  a2 a2 | % 11
  bes4 bes4 bes2 | % 12
  bes2\< bes2 | % 13
  g2 g2 | % 14
  g2 g2 | % 15
  a1\! | % 16
  \break
  \mark \default f2\f f2 | % 17
  g4 g4 g2 | % 18
  f2 f2 | % 19
  bes4 bes4 bes2 | % 20
  g2 g2 | % 21
  f4 f4 f2 | % 22
  g2 g2 | % 23
  a1 | % 24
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
\new Staff \with { instrumentName = "Bsn. 2" } { \clef "bass" \time 4/4 \key bes \major \mark \default bes,2\mp bes,2 | % 1
  ees,4 ees,4 ees,2 | % 2
  ees,2 ees,2 | % 3
  a,4 a,4 a,2 | % 4
  bes,4 bes,4 bes,2 | % 5
  ees,4 ees,4 ees,2 | % 6
  a,2 a,2 | % 7
  bes,1 | % 8
  \break
  \mark \default g,2 g,2 | % 9
  ees,4 ees,4 ees,2 | % 10
  f,2 f,2 | % 11
  bes,4 bes,4 bes,2 | % 12
  bes,2\< bes,2 | % 13
  ees,2 ees,2 | % 14
  ees,2 ees,2 | % 15
  f,1\! | % 16
  \break
  \mark \default bes,2\f bes,2 | % 17
  ees,4 ees,4 ees,2 | % 18
  a,2 a,2 | % 19
  g,4 g,4 g,2 | % 20
  ees,2 ees,2 | % 21
  d,4 d,4 d,2 | % 22
  ees,2 ees,2 | % 23
  f,1 | % 24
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
  \mark \default g'2 g'2 | % 9
  g'4 g'4 g'2 | % 10
  f'2 f'2 | % 11
  d'4 d'4 d'2 | % 12
  f'2\< f'2 | % 13
  ees'2 ees'2 | % 14
  c'2 c'2 | % 15
  c'1\! | % 16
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
\new Staff \with { instrumentName = "Cl. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default f''2\mp f''2 | % 1
  ees''4 ees''4 ees''2 | % 2
  c''2 c''2 | % 3
  c''4 c''4 c''2 | % 4
  d''4 d''4 d''2 | % 5
  c''4 c''4 c''2 | % 6
  c''2 c''2 | % 7
  d''1 | % 8
  \break
  \mark \default bes'2 bes'2 | % 9
  c''4 c''4 c''2 | % 10
  a'2 a'2 | % 11
  bes'4 bes'4 bes'2 | % 12
  bes'2\< bes'2 | % 13
  g'2 g'2 | % 14
  g'2 g'2 | % 15
  a'1\! | % 16
  \break
  \mark \default d''2\f d''2 | % 17
  c''4 c''4 c''2 | % 18
  c''2 c''2 | % 19
  d''4 d''4 d''2 | % 20
  ees''2 ees''2 | % 21
  f''4 f''4 f''2 | % 22
  c''2 c''2 | % 23
  c''1 | % 24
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
\new Staff \with { instrumentName = "Cl. 3" } { \clef "treble" \time 4/4 \key bes \major \mark \default f'2\mp f'2 | % 1
  g'4 g'4 g'2 | % 2
  g'2 g'2 | % 3
  f'4 f'4 f'2 | % 4
  f'4 f'4 f'2 | % 5
  g'4 g'4 g'2 | % 6
  f'2 f'2 | % 7
  f'1 | % 8
  \break
  \mark \default d'2 bes2 | % 9
  c'4 ees'4 d'2 | % 10
  c'2 a2 | % 11
  bes4 d'4 c'2 | % 12
  d2\< f2 | % 13
  ees2 g2 | % 14
  g2 ees2 | % 15
  f1\! | % 16
  \break
  \mark \default f2\f f2 | % 17
  g4 g4 g2 | % 18
  f2 f2 | % 19
  bes4 bes4 bes2 | % 20
  g2 g2 | % 21
  f4 f4 f2 | % 22
  g2 g2 | % 23
  a1 | % 24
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
\new Staff \with { instrumentName = "B. Cl." } { \clef "bass" \time 4/4 \key bes \major \mark \default f2\mp f2 | % 1
  g4 g4 g2 | % 2
  g2 g2 | % 3
  f4 f4 f2 | % 4
  f4 f4 f2 | % 5
  g4 g4 g2 | % 6
  f2 f2 | % 7
  f1 | % 8
  \break
  \mark \default bes,2 bes,2 | % 9
  c4 c4 c2 | % 10
  a,2 a,2 | % 11
  bes,4 bes,4 bes,2 | % 12
  bes,2\< bes,2 | % 13
  g,2 g,2 | % 14
  g,2 g,2 | % 15
  a,1\! | % 16
  \break
  \mark \default f2\f f2 | % 17
  g4 g4 g2 | % 18
  f2 f2 | % 19
  bes4 bes4 bes2 | % 20
  g2 g2 | % 21
  f4 f4 f2 | % 22
  g2 g2 | % 23
  a1 | % 24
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
\new Staff \with { instrumentName = "A. Sx. 1" } { \clef "treble" \time 4/4 \key bes \major \mark \default f'2\mp f'2 | % 1
  ees'4 ees'4 ees'2 | % 2
  c'2 c'2 | % 3
  c'4 c'4 c'2 | % 4
  d'4 d'4 d'2 | % 5
  c'4 c'4 c'2 | % 6
  c'2 c'2 | % 7
  d'1 | % 8
  \break
  \mark \default bes2 bes2 | % 9
  c'4 c'4 c'2 | % 10
  a2 a2 | % 11
  bes4 bes4 bes2 | % 12
  bes2\< bes2 | % 13
  g2 g2 | % 14
  g2 g2 | % 15
  a1\! | % 16
  \break
  \mark \default d'2\f d'2 | % 17
  c'4 c'4 c'2 | % 18
  c'2 c'2 | % 19
  d'4 d'4 d'2 | % 20
  ees'2 ees'2 | % 21
  f'4 f'4 f'2 | % 22
  c'2 c'2 | % 23
  c'1 | % 24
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
\new Staff \with { instrumentName = "A. Sx. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default f'2\mp f'2 | % 1
  g'4 g'4 g'2 | % 2
  g'2 g'2 | % 3
  f'4 f'4 f'2 | % 4
  f'4 f'4 f'2 | % 5
  g'4 g'4 g'2 | % 6
  f'2 f'2 | % 7
  f'1 | % 8
  \break
  \mark \default g'2 g'2 | % 9
  g'4 g'4 g'2 | % 10
  f'2 f'2 | % 11
  d'4 d'4 d'2 | % 12
  f'2\< f'2 | % 13
  ees'2 ees'2 | % 14
  c'2 c'2 | % 15
  c'1\! | % 16
  \break
  \mark \default f'2\f f'2 | % 17
  g'4 g'4 g'2 | % 18
  f'2 f'2 | % 19
  bes'4 bes'4 bes'2 | % 20
  g'2 g'2 | % 21
  f'4 f'4 f'2 | % 22
  g'2 g'2 | % 23
  a'1 | % 24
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
\new Staff \with { instrumentName = "T. Sx." } { \clef "treble_8" \time 4/4 \key bes \major \mark \default f2\mp f2 | % 1
  g4 g4 g2 | % 2
  g2 g2 | % 3
  f4 f4 f2 | % 4
  f4 f4 f2 | % 5
  g4 g4 g2 | % 6
  f2 f2 | % 7
  f1 | % 8
  \break
  \mark \default bes2 bes2 | % 9
  c'4 c'4 c'2 | % 10
  a2 a2 | % 11
  bes4 bes4 bes2 | % 12
  bes2\< bes2 | % 13
  g2 g2 | % 14
  g2 g2 | % 15
  a1\! | % 16
  \break
  \mark \default f2\f f2 | % 17
  g4 g4 g2 | % 18
  f2 f2 | % 19
  bes4 bes4 bes2 | % 20
  g2 g2 | % 21
  f4 f4 f2 | % 22
  g2 g2 | % 23
  a1 | % 24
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
\new Staff \with { instrumentName = "B. Sx." } { \clef "bass" \time 4/4 \key bes \major \mark \default bes,2\mp bes,2 | % 1
  ees,4 ees,4 ees,2 | % 2
  ees,2 ees,2 | % 3
  a,4 a,4 a,2 | % 4
  bes,4 bes,4 bes,2 | % 5
  ees,4 ees,4 ees,2 | % 6
  a,2 a,2 | % 7
  bes,1 | % 8
  \break
  \mark \default g,2 g,2 | % 9
  ees,4 ees,4 ees,2 | % 10
  f,2 f,2 | % 11
  bes,4 bes,4 bes,2 | % 12
  bes,2\< bes,2 | % 13
  ees,2 ees,2 | % 14
  ees,2 ees,2 | % 15
  f,1\! | % 16
  \break
  \mark \default bes,2\f bes,2 | % 17
  ees,4 ees,4 ees,2 | % 18
  a,2 a,2 | % 19
  g,4 g,4 g,2 | % 20
  ees,2 ees,2 | % 21
  d,4 d,4 d,2 | % 22
  ees,2 ees,2 | % 23
  f,1 | % 24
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
  \mark \default g'2 g'2 | % 9
  g'4 g'4 g'2 | % 10
  f'2 f'2 | % 11
  d'4 d'4 d'2 | % 12
  f'2\< f'2 | % 13
  ees'2 ees'2 | % 14
  c'2 c'2 | % 15
  c'1\! | % 16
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
\new Staff \with { instrumentName = "Tpt. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default f'2\mp f'2 | % 1
  ees'4 ees'4 ees'2 | % 2
  c'2 c'2 | % 3
  c'4 c'4 c'2 | % 4
  d'4 d'4 d'2 | % 5
  c'4 c'4 c'2 | % 6
  c'2 c'2 | % 7
  d'1 | % 8
  \break
  \mark \default bes'2 bes'2 | % 9
  c''4 c''4 c''2 | % 10
  a'2 a'2 | % 11
  bes'4 bes'4 bes'2 | % 12
  bes'2\< bes'2 | % 13
  g'2 g'2 | % 14
  g'2 g'2 | % 15
  a'1\! | % 16
  \break
  \mark \default d'2\f d'2 | % 17
  c'4 c'4 c'2 | % 18
  c'2 c'2 | % 19
  d'4 d'4 d'2 | % 20
  ees'2 ees'2 | % 21
  f'4 f'4 f'2 | % 22
  c'2 c'2 | % 23
  c'1 | % 24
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
\new Staff \with { instrumentName = "Tpt. 3" } { \clef "treble" \time 4/4 \key bes \major \mark \default f'2\mp f'2 | % 1
  g'4 g'4 g'2 | % 2
  g'2 g'2 | % 3
  f'4 f'4 f'2 | % 4
  f'4 f'4 f'2 | % 5
  g'4 g'4 g'2 | % 6
  f'2 f'2 | % 7
  f'1 | % 8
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
  \mark \default f'2\f f'2 | % 17
  g'4 g'4 g'2 | % 18
  f'2 f'2 | % 19
  bes'4 bes'4 bes'2 | % 20
  g'2 g'2 | % 21
  f'4 f'4 f'2 | % 22
  g'2 g'2 | % 23
  a'1 | % 24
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
\new Staff \with { instrumentName = "Hn. 1" } { \clef "treble" \time 4/4 \key bes \major \mark \default f'2\mp f'2 | % 1
  ees'4 ees'4 ees'2 | % 2
  c'2 c'2 | % 3
  c'4 c'4 c'2 | % 4
  d'4 d'4 d'2 | % 5
  c'4 c'4 c'2 | % 6
  c'2 c'2 | % 7
  d'1 | % 8
  \break
  \mark \default bes2 bes2 | % 9
  c'4 c'4 c'2 | % 10
  a2 a2 | % 11
  bes4 bes4 bes2 | % 12
  bes2\< bes2 | % 13
  g2 g2 | % 14
  g2 g2 | % 15
  a1\! | % 16
  \break
  \mark \default d'2\f d'2 | % 17
  c'4 c'4 c'2 | % 18
  c'2 c'2 | % 19
  d'4 d'4 d'2 | % 20
  ees'2 ees'2 | % 21
  f'4 f'4 f'2 | % 22
  c'2 c'2 | % 23
  c'1 | % 24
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
\new Staff \with { instrumentName = "Hn. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default f2\mp f2 | % 1
  g4 g4 g2 | % 2
  g2 g2 | % 3
  f4 f4 f2 | % 4
  f4 f4 f2 | % 5
  g4 g4 g2 | % 6
  f2 f2 | % 7
  f1 | % 8
  \break
  \mark \default g'2 g'2 | % 9
  g'4 g'4 g'2 | % 10
  f'2 f'2 | % 11
  d'4 d'4 d'2 | % 12
  f'2\< f'2 | % 13
  ees'2 ees'2 | % 14
  c'2 c'2 | % 15
  c'1\! | % 16
  \break
  \mark \default f2\f f2 | % 17
  g4 g4 g2 | % 18
  f2 f2 | % 19
  bes4 bes4 bes2 | % 20
  g2 g2 | % 21
  f4 f4 f2 | % 22
  g2 g2 | % 23
  a1 | % 24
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
\new Staff \with { instrumentName = "Tbn. 1" } { \clef "bass" \time 4/4 \key bes \major \mark \default f2\mp f2 | % 1
  ees4 ees4 ees2 | % 2
  c2 c2 | % 3
  c4 c4 c2 | % 4
  d4 d4 d2 | % 5
  c4 c4 c2 | % 6
  c2 c2 | % 7
  d1 | % 8
  \break
  \mark \default g2 g2 | % 9
  g4 g4 g2 | % 10
  f2 f2 | % 11
  d4 d4 d2 | % 12
  f2\< f2 | % 13
  ees2 ees2 | % 14
  c2 c2 | % 15
  c1\! | % 16
  \break
  \mark \default d2\f d2 | % 17
  c4 c4 c2 | % 18
  c2 c2 | % 19
  d4 d4 d2 | % 20
  ees2 ees2 | % 21
  f4 f4 f2 | % 22
  c2 c2 | % 23
  c1 | % 24
  \break
  \mark \default d1 | % 25
  d1 | % 26
  ees1 | % 27
  ees1 | % 28
  ees2\> ees2 | % 29
  c2 c2 | % 30
  c2^\markup { \italic "rit." } c2 | % 31
  d1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 2" } { \clef "bass" \time 4/4 \key bes \major \mark \default f2\mp f2 | % 1
  g4 g4 g2 | % 2
  g2 g2 | % 3
  f4 f4 f2 | % 4
  f4 f4 f2 | % 5
  g4 g4 g2 | % 6
  f2 f2 | % 7
  f1 | % 8
  \break
  \mark \default bes,2 bes,2 | % 9
  c4 c4 c2 | % 10
  a,2 a,2 | % 11
  bes,4 bes,4 bes,2 | % 12
  bes,2\< bes,2 | % 13
  g,2 g,2 | % 14
  g,2 g,2 | % 15
  a,1\! | % 16
  \break
  \mark \default f2\f f2 | % 17
  g4 g4 g2 | % 18
  f2 f2 | % 19
  bes4 bes4 bes2 | % 20
  g2 g2 | % 21
  f4 f4 f2 | % 22
  g2 g2 | % 23
  a1 | % 24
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
\new Staff \with { instrumentName = "Tbn. 3" } { \clef "bass" \time 4/4 \key bes \major \mark \default bes2\mp bes2 | % 1
  ees4 ees4 ees2 | % 2
  ees2 ees2 | % 3
  a4 a4 a2 | % 4
  bes4 bes4 bes2 | % 5
  ees4 ees4 ees2 | % 6
  a2 a2 | % 7
  bes1 | % 8
  \break
  \mark \default g2 g2 | % 9
  ees4 ees4 ees2 | % 10
  f2 f2 | % 11
  bes4 bes4 bes2 | % 12
  bes2\< bes2 | % 13
  ees2 ees2 | % 14
  ees2 ees2 | % 15
  f1\! | % 16
  \break
  \mark \default bes2\f bes2 | % 17
  ees4 ees4 ees2 | % 18
  a2 a2 | % 19
  g4 g4 g2 | % 20
  ees2 ees2 | % 21
  d4 d4 d2 | % 22
  ees2 ees2 | % 23
  f1 | % 24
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
\new Staff \with { instrumentName = "Euph." } { \clef "bass" \time 4/4 \key bes \major \mark \default f2\mp f2 | % 1
  g4 g4 g2 | % 2
  g2 g2 | % 3
  f4 f4 f2 | % 4
  f4 f4 f2 | % 5
  g4 g4 g2 | % 6
  f2 f2 | % 7
  f1 | % 8
  \break
  \mark \default bes,2 bes,2 | % 9
  c4 c4 c2 | % 10
  a,2 a,2 | % 11
  bes,4 bes,4 bes,2 | % 12
  bes,2\< bes,2 | % 13
  g,2 g,2 | % 14
  g,2 g,2 | % 15
  a,1\! | % 16
  \break
  \mark \default f2\f f2 | % 17
  g4 g4 g2 | % 18
  f2 f2 | % 19
  bes4 bes4 bes2 | % 20
  g2 g2 | % 21
  f4 f4 f2 | % 22
  g2 g2 | % 23
  a1 | % 24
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
\new Staff \with { instrumentName = "Euph. TC" } { \clef "bass" \time 4/4 \key bes \major \mark \default f2\mp f2 | % 1
  g4 g4 g2 | % 2
  g2 g2 | % 3
  f4 f4 f2 | % 4
  f4 f4 f2 | % 5
  g4 g4 g2 | % 6
  f2 f2 | % 7
  f1 | % 8
  \break
  \mark \default bes,2 bes,2 | % 9
  c4 c4 c2 | % 10
  a,2 a,2 | % 11
  bes,4 bes,4 bes,2 | % 12
  bes,2\< bes,2 | % 13
  g,2 g,2 | % 14
  g,2 g,2 | % 15
  a,1\! | % 16
  \break
  \mark \default f2\f f2 | % 17
  g4 g4 g2 | % 18
  f2 f2 | % 19
  bes4 bes4 bes2 | % 20
  g2 g2 | % 21
  f4 f4 f2 | % 22
  g2 g2 | % 23
  a1 | % 24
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
\new Staff \with { instrumentName = "Tuba" } { \clef "bass" \time 4/4 \key bes \major \mark \default bes,2\mp bes,2 | % 1
  ees,4 ees,4 ees,2 | % 2
  ees,2 ees,2 | % 3
  a,4 a,4 a,2 | % 4
  bes,4 bes,4 bes,2 | % 5
  ees,4 ees,4 ees,2 | % 6
  a,2 a,2 | % 7
  bes,1 | % 8
  \break
  \mark \default g,2 g,2 | % 9
  ees,4 ees,4 ees,2 | % 10
  f,2 f,2 | % 11
  bes,4 bes,4 bes,2 | % 12
  bes,2\< bes,2 | % 13
  ees,2 ees,2 | % 14
  ees,2 ees,2 | % 15
  f,1\! | % 16
  \break
  \mark \default bes,2\f bes,2 | % 17
  ees,4 ees,4 ees,2 | % 18
  a,2 a,2 | % 19
  g,4 g,4 g,2 | % 20
  ees,2 ees,2 | % 21
  d,4 d,4 d,2 | % 22
  ees,2 ees,2 | % 23
  f,1 | % 24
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
\new Staff \with { instrumentName = "Bass" } { \clef "bass" \time 4/4 \key bes \major \mark \default bes,2\mp bes,2 | % 1
  ees,4 ees,4 ees,2 | % 2
  ees,2 ees,2 | % 3
  a,4 a,4 a,2 | % 4
  bes,4 bes,4 bes,2 | % 5
  ees,4 ees,4 ees,2 | % 6
  a,2 a,2 | % 7
  bes,1 | % 8
  \break
  \mark \default g,2 g,2 | % 9
  ees,4 ees,4 ees,2 | % 10
  f,2 f,2 | % 11
  bes,4 bes,4 bes,2 | % 12
  bes,2\< bes,2 | % 13
  ees,2 ees,2 | % 14
  ees,2 ees,2 | % 15
  f,1\! | % 16
  \break
  \mark \default bes,2\f bes,2 | % 17
  ees,4 ees,4 ees,2 | % 18
  a,2 a,2 | % 19
  g,4 g,4 g,2 | % 20
  ees,2 ees,2 | % 21
  d,4 d,4 d,2 | % 22
  ees,2 ees,2 | % 23
  f,1 | % 24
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
\new Staff \with { instrumentName = "Mal." } { \clef "treble" \time 4/4 \key bes \major \mark \default bes'4--\mp r4 f''4-- r4 | % 1
  g'4-- r4 g''4-- r4 | % 2
  g''4-- r4 ees''4-- r4 | % 3
  a'4-- r4 a''4-- r4 | % 4
  bes'4-- r4 f''4-- r4 | % 5
  g'4-- r4 g''4-- r4 | % 6
  a''4-- r4 f''4-- r4 | % 7
  d''4-- r4 bes'4-- r4 | % 8
  \break
  \mark \default g''4-- r4 d''4-- r4 | % 9
  g'4-- r4 g''4-- r4 | % 10
  a''4-- r4 f''4-- r4 | % 11
  d''4-- r4 bes'4-- r4 | % 12
  bes'4--\< r4 f''4-- r4 | % 13
  g'4-- r4 g''4-- r4 | % 14
  g''4-- r4 ees''4-- r4 | % 15
  a'4--\! r4 a''4-- r4 | % 16
  \break
  \mark \default bes'4--\f r4 f''4-- r4 | % 17
  g'4-- r4 g''4-- r4 | % 18
  a''4-- r4 f''4-- r4 | % 19
  g'4-- r4 g''4-- r4 | % 20
  g''4-- r4 ees''4-- r4 | % 21
  a'4-- r4 a''4-- r4 | % 22
  g''4-- r4 ees''4-- r4 | % 23
  a'4-- r4 a''4-- r4 | % 24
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
\new DrumStaff \with { instrumentName = "S.D." \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table #'((snare default #f 0) (sidestick cross #f 0))) \override Clef.stencil = ##f } \drummode { \time 4/4 \mark \default R1*4/4 | % 1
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
  \mark \default r4 sn4\f r4 sn4 | % 17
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
  r2 sn8\!\mp sn8 sn8 sn8-> | % 32
 \bar "|." }
\new DrumStaff \with { instrumentName = "B.D./Aux" \override StaffSymbol.line-positions = #'(-1 1) drumStyleTable = #(alist->hash-table #'((bassdrum default #f -1) (crashcymbal cross #f 1) (ridecymbal cross #f 1))) \override Clef.stencil = ##f } \drummode { \time 4/4 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default bd2\mp bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2\< bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1\! | % 16
  \break
  \mark \default cymc2->\f r2 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  \break
  \mark \default bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2\> bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2^\markup { \italic "rit." } bd4 bd4 | % 31
  cymc2->\!\mp r2 | % 32
 \bar "|." } >> >> } }

\bookpart { \header { title = "No. 5"  footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \header { piece = "No. 5" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } << \new StaffGroup << \new Staff \with { instrumentName = "Fl. 1" } { \clef "treble" \time 4/4 \key ees \major \tempo "Moderato" 4 = 92 \mark \default g'2\mp g'4 f'4 | % 1
  ees'2 g'2 | % 2
  bes'2 bes'4 aes'4 | % 3
  g'2 bes'2 | % 4
  g'4 g'4 g'4 f'4 | % 5
  ees'2 g'2 | % 6
  bes'2 aes'4 f'4 | % 7
  ees'1 | % 8
  \break
  \mark \default c''2 c''4 c''4 | % 9
  d''2 d''2 | % 10
  f''2 f''4 f''4 | % 11
  f''2 f''2 | % 12
  g''2\< g''4 g''4 | % 13
  ees''2 ees''4 ees''4 | % 14
  ees''2 ees''4 ees''4 | % 15
  d''1\! | % 16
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
  \mark \default ees''1 | % 25
  c''2 c''2 | % 26
  c''1 | % 27
  d''2 d''2 | % 28
  g''2\> g''4 g''4 | % 29
  f''2 f''4 f''4 | % 30
  f''2^\markup { \italic "rit." } f''2 | % 31
  g''1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Fl. 2" } { \clef "treble" \time 4/4 \key ees \major \mark \default g''2\mp g''4 g''4 | % 1
  g''2 g''2 | % 2
  f''2 f''4 f''4 | % 3
  g''2 g''2 | % 4
  g''4 g''4 g''4 g''4 | % 5
  g''2 g''2 | % 6
  f''2 f''4 f''4 | % 7
  g''1 | % 8
  \break
  \mark \default g'2 g'4 aes'4 | % 9
  bes'2 g'2 | % 10
  f'2 f'4 g'4 | % 11
  aes'2 f'2 | % 12
  g'2\< g'4 f'4 | % 13
  aes'2 aes'4 g'4 | % 14
  g'2 aes'4 aes'4 | % 15
  f'1\! | % 16
  \break
  \mark \default g''2\f g''4 g''4 | % 17
  g''2 g''2 | % 18
  f''2 f''4 f''4 | % 19
  ees''2 ees''2 | % 20
  c''2 c''4 c''4 | % 21
  c''2 c''2 | % 22
  c''2 c''4 c''4 | % 23
  d''1 | % 24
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
\new Staff \with { instrumentName = "Ob. 1" } { \clef "treble" \time 4/4 \key ees \major \mark \default g'2\mp g'4 g'4 | % 1
  g'2 g'2 | % 2
  f'2 f'4 f'4 | % 3
  g'2 g'2 | % 4
  g'4 g'4 g'4 g'4 | % 5
  g'2 g'2 | % 6
  f'2 f'4 f'4 | % 7
  g'1 | % 8
  \break
  \mark \default g'2 g'4 g'4 | % 9
  g'2 g'2 | % 10
  aes'2 aes'4 aes'4 | % 11
  aes'2 aes'2 | % 12
  c''2\< c''4 c''4 | % 13
  c''2 c''4 c''4 | % 14
  bes'2 bes'4 bes'4 | % 15
  bes'1\! | % 16
  \break
  \mark \default g'2\f g'4 g'4 | % 17
  g'2 g'2 | % 18
  f'2 f'4 f'4 | % 19
  ees'2 ees'2 | % 20
  c'2 c'4 c'4 | % 21
  c'2 c'2 | % 22
  c'2 c'4 c'4 | % 23
  d'1 | % 24
  \break
  \mark \default g'1 | % 25
  g'2 g'2 | % 26
  aes'1 | % 27
  bes'2 bes'2 | % 28
  c''2\> c''4 c''4 | % 29
  c''2 c''4 c''4 | % 30
  bes'2^\markup { \italic "rit." } bes'2 | % 31
  bes'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Ob. 2" } { \clef "treble" \time 4/4 \key ees \major \mark \default bes'2\mp bes'4 bes'4 | % 1
  bes'2 bes'2 | % 2
  bes'2 bes'4 bes'4 | % 3
  bes'2 bes'2 | % 4
  bes'4 bes'4 bes'4 bes'4 | % 5
  bes'2 bes'2 | % 6
  bes'2 bes'4 bes'4 | % 7
  bes'1 | % 8
  \break
  \mark \default c'2 c'4 c'4 | % 9
  d'2 d'2 | % 10
  f'2 f'4 f'4 | % 11
  f'2 f'2 | % 12
  g'2\< g'4 g'4 | % 13
  ees'2 ees'4 ees'4 | % 14
  ees'2 ees'4 ees'4 | % 15
  d'1\! | % 16
  \break
  \mark \default bes'2\f bes'4 bes'4 | % 17
  bes'2 bes'2 | % 18
  bes'2 bes'4 bes'4 | % 19
  bes'2 bes'2 | % 20
  g'2 g'4 g'4 | % 21
  aes'2 aes'2 | % 22
  aes'2 aes'4 aes'4 | % 23
  bes'1 | % 24
  \break
  \mark \default ees'1 | % 25
  c'2 c'2 | % 26
  c'1 | % 27
  d'2 d'2 | % 28
  g'2\> g'4 g'4 | % 29
  f'2 f'4 f'4 | % 30
  f'2^\markup { \italic "rit." } f'2 | % 31
  g'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bsn. 1" } { \clef "bass" \time 4/4 \key ees \major \mark \default bes,2\mp bes,4 bes,4 | % 1
  bes,2 bes,2 | % 2
  bes,2 bes,4 bes,4 | % 3
  bes,2 bes,2 | % 4
  bes,4 bes,4 bes,4 bes,4 | % 5
  bes,2 bes,2 | % 6
  bes,2 bes,4 bes,4 | % 7
  bes,1 | % 8
  \break
  \mark \default g2 g4 g4 | % 9
  g2 g2 | % 10
  aes2 aes4 aes4 | % 11
  aes2 aes2 | % 12
  c'2\< c'4 c'4 | % 13
  c'2 c'4 c'4 | % 14
  bes2 bes4 bes4 | % 15
  bes1\! | % 16
  \break
  \mark \default bes2\f bes4 bes4 | % 17
  bes2 bes2 | % 18
  bes2 bes4 bes4 | % 19
  bes2 bes2 | % 20
  g2 g4 g4 | % 21
  aes2 aes2 | % 22
  aes2 aes4 aes4 | % 23
  bes1 | % 24
  \break
  \mark \default g,1 | % 25
  g,2 g,2 | % 26
  aes,1 | % 27
  bes,2 bes,2 | % 28
  c2\> c4 c4 | % 29
  c2 c4 c4 | % 30
  bes,2^\markup { \italic "rit." } bes,2 | % 31
  bes,1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bsn. 2" } { \clef "bass" \time 4/4 \key ees \major \mark \default ees2\mp ees4 ees4 | % 1
  ees2 ees2 | % 2
  d2 d4 d4 | % 3
  ees2 ees2 | % 4
  ees4 ees4 ees4 ees4 | % 5
  ees2 ees2 | % 6
  d2 d4 d4 | % 7
  ees1 | % 8
  \break
  \mark \default ees,2 ees,4 ees,4 | % 9
  g,2 g,2 | % 10
  f,2 f,4 f,4 | % 11
  f,2 f,2 | % 12
  ees,2\< ees,4 ees,4 | % 13
  aes,2 aes,4 aes,4 | % 14
  ees,2 ees,4 ees,4 | % 15
  bes,1\! | % 16
  \break
  \mark \default ees,2\f ees,4 ees,4 | % 17
  ees,2 ees,2 | % 18
  d,2 d,4 d,4 | % 19
  ees,2 ees,2 | % 20
  ees,2 ees,4 ees,4 | % 21
  aes,2 aes,2 | % 22
  f,2 f,4 f,4 | % 23
  bes,1 | % 24
  \break
  \mark \default ees,1 | % 25
  ees,2 ees,2 | % 26
  f,1 | % 27
  bes,2 bes,2 | % 28
  ees,2\> ees,4 ees,4 | % 29
  f,2 f,4 f,4 | % 30
  d,2^\markup { \italic "rit." } d,2 | % 31
  ees,1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 1" } { \clef "treble" \time 4/4 \key ees \major \mark \default g'2\mp g'4 f'4 | % 1
  ees'2 g'2 | % 2
  bes'2 bes'4 aes'4 | % 3
  g'2 bes'2 | % 4
  g'4 g'4 g'4 f'4 | % 5
  ees'2 g'2 | % 6
  bes'2 aes'4 f'4 | % 7
  ees'1 | % 8
  \break
  \mark \default c'2 c'4 c'4 | % 9
  d'2 d'2 | % 10
  f'2 f'4 f'4 | % 11
  f'2 f'2 | % 12
  g'2\< g'4 g'4 | % 13
  ees'2 ees'4 ees'4 | % 14
  ees'2 ees'4 ees'4 | % 15
  d'1\! | % 16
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
  \mark \default ees'1 | % 25
  c'2 c'2 | % 26
  c'1 | % 27
  d'2 d'2 | % 28
  g'2\> g'4 g'4 | % 29
  f'2 f'4 f'4 | % 30
  f'2^\markup { \italic "rit." } f'2 | % 31
  g'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 2" } { \clef "treble" \time 4/4 \key ees \major \mark \default g'2\mp g'4 g'4 | % 1
  g'2 g'2 | % 2
  f'2 f'4 f'4 | % 3
  g'2 g'2 | % 4
  g'4 g'4 g'4 g'4 | % 5
  g'2 g'2 | % 6
  f'2 f'4 f'4 | % 7
  g'1 | % 8
  \break
  \mark \default g'2 g'4 g'4 | % 9
  g'2 g'2 | % 10
  aes'2 aes'4 aes'4 | % 11
  aes'2 aes'2 | % 12
  c''2\< c''4 c''4 | % 13
  c''2 c''4 c''4 | % 14
  bes'2 bes'4 bes'4 | % 15
  bes'1\! | % 16
  \break
  \mark \default g'2\f g'4 g'4 | % 17
  g'2 g'2 | % 18
  f'2 f'4 f'4 | % 19
  ees'2 ees'2 | % 20
  c'2 c'4 c'4 | % 21
  c'2 c'2 | % 22
  c'2 c'4 c'4 | % 23
  d'1 | % 24
  \break
  \mark \default g'1 | % 25
  g'2 g'2 | % 26
  aes'1 | % 27
  bes'2 bes'2 | % 28
  c''2\> c''4 c''4 | % 29
  c''2 c''4 c''4 | % 30
  bes'2^\markup { \italic "rit." } bes'2 | % 31
  bes'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 3" } { \clef "treble" \time 4/4 \key ees \major \mark \default bes2\mp bes4 bes4 | % 1
  bes2 bes2 | % 2
  bes2 bes4 bes4 | % 3
  bes2 bes2 | % 4
  bes4 bes4 bes4 bes4 | % 5
  bes2 bes2 | % 6
  bes2 bes4 bes4 | % 7
  bes1 | % 8
  \break
  \mark \default g2 g4 aes4 | % 9
  bes2 g2 | % 10
  f2 f4 g4 | % 11
  aes2 f2 | % 12
  g2\< g4 f4 | % 13
  aes2 aes4 g4 | % 14
  g2 aes4 aes4 | % 15
  f1\! | % 16
  \break
  \mark \default bes2\f bes4 bes4 | % 17
  bes2 bes2 | % 18
  bes2 bes4 bes4 | % 19
  bes2 bes2 | % 20
  g2 g4 g4 | % 21
  aes2 aes2 | % 22
  aes2 aes4 aes4 | % 23
  bes1 | % 24
  \break
  \mark \default g1 | % 25
  g2 f2 | % 26
  f1 | % 27
  f2 ees2 | % 28
  c'2\> c'4 bes4 | % 29
  aes2 g4 f4 | % 30
  bes2^\markup { \italic "rit." } f2 | % 31
  ees1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "B. Cl." } { \clef "bass" \time 4/4 \key ees \major \mark \default bes2\mp bes4 bes4 | % 1
  bes2 bes2 | % 2
  bes2 bes4 bes4 | % 3
  bes2 bes2 | % 4
  bes4 bes4 bes4 bes4 | % 5
  bes2 bes2 | % 6
  bes2 bes4 bes4 | % 7
  bes1 | % 8
  \break
  \mark \default g,2 g,4 g,4 | % 9
  g,2 g,2 | % 10
  aes,2 aes,4 aes,4 | % 11
  aes,2 aes,2 | % 12
  c2\< c4 c4 | % 13
  c2 c4 c4 | % 14
  bes,2 bes,4 bes,4 | % 15
  bes,1\! | % 16
  \break
  \mark \default bes2\f bes4 bes4 | % 17
  bes2 bes2 | % 18
  bes2 bes4 bes4 | % 19
  bes2 bes2 | % 20
  g2 g4 g4 | % 21
  aes2 aes2 | % 22
  aes2 aes4 aes4 | % 23
  bes1 | % 24
  \break
  \mark \default g,1 | % 25
  g,2 g,2 | % 26
  aes,1 | % 27
  bes,2 bes,2 | % 28
  c2\> c4 c4 | % 29
  c2 c4 c4 | % 30
  bes,2^\markup { \italic "rit." } bes,2 | % 31
  bes,1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "A. Sx. 1" } { \clef "treble" \time 4/4 \key ees \major \mark \default g'2\mp g'4 g'4 | % 1
  g'2 g'2 | % 2
  f'2 f'4 f'4 | % 3
  g'2 g'2 | % 4
  g'4 g'4 g'4 g'4 | % 5
  g'2 g'2 | % 6
  f'2 f'4 f'4 | % 7
  g'1 | % 8
  \break
  \mark \default g2 g4 g4 | % 9
  g2 g2 | % 10
  aes2 aes4 aes4 | % 11
  aes2 aes2 | % 12
  c'2\< c'4 c'4 | % 13
  c'2 c'4 c'4 | % 14
  bes2 bes4 bes4 | % 15
  bes1\! | % 16
  \break
  \mark \default g'2\f g'4 g'4 | % 17
  g'2 g'2 | % 18
  f'2 f'4 f'4 | % 19
  ees'2 ees'2 | % 20
  c'2 c'4 c'4 | % 21
  c'2 c'2 | % 22
  c'2 c'4 c'4 | % 23
  d'1 | % 24
  \break
  \mark \default g1 | % 25
  g2 g2 | % 26
  aes1 | % 27
  bes2 bes2 | % 28
  c'2\> c'4 c'4 | % 29
  c'2 c'4 c'4 | % 30
  bes2^\markup { \italic "rit." } bes2 | % 31
  bes1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "A. Sx. 2" } { \clef "treble" \time 4/4 \key ees \major \mark \default bes2\mp bes4 bes4 | % 1
  bes2 bes2 | % 2
  bes2 bes4 bes4 | % 3
  bes2 bes2 | % 4
  bes4 bes4 bes4 bes4 | % 5
  bes2 bes2 | % 6
  bes2 bes4 bes4 | % 7
  bes1 | % 8
  \break
  \mark \default c'2 c'4 c'4 | % 9
  d'2 d'2 | % 10
  f'2 f'4 f'4 | % 11
  f'2 f'2 | % 12
  g'2\< g'4 g'4 | % 13
  ees'2 ees'4 ees'4 | % 14
  ees'2 ees'4 ees'4 | % 15
  d'1\! | % 16
  \break
  \mark \default bes2\f bes4 bes4 | % 17
  bes2 bes2 | % 18
  bes2 bes4 bes4 | % 19
  bes2 bes2 | % 20
  g2 g4 g4 | % 21
  aes2 aes2 | % 22
  aes2 aes4 aes4 | % 23
  bes1 | % 24
  \break
  \mark \default ees'1 | % 25
  c'2 c'2 | % 26
  c'1 | % 27
  d'2 d'2 | % 28
  g'2\> g'4 g'4 | % 29
  f'2 f'4 f'4 | % 30
  f'2^\markup { \italic "rit." } f'2 | % 31
  g'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "T. Sx." } { \clef "treble_8" \time 4/4 \key ees \major \mark \default bes2\mp bes4 bes4 | % 1
  bes2 bes2 | % 2
  bes2 bes4 bes4 | % 3
  bes2 bes2 | % 4
  bes4 bes4 bes4 bes4 | % 5
  bes2 bes2 | % 6
  bes2 bes4 bes4 | % 7
  bes1 | % 8
  \break
  \mark \default g2 g4 g4 | % 9
  g2 g2 | % 10
  aes2 aes4 aes4 | % 11
  aes2 aes2 | % 12
  c'2\< c'4 c'4 | % 13
  c'2 c'4 c'4 | % 14
  bes2 bes4 bes4 | % 15
  bes1\! | % 16
  \break
  \mark \default bes2\f bes4 bes4 | % 17
  bes2 bes2 | % 18
  bes2 bes4 bes4 | % 19
  bes2 bes2 | % 20
  g2 g4 g4 | % 21
  aes2 aes2 | % 22
  aes2 aes4 aes4 | % 23
  bes1 | % 24
  \break
  \mark \default g1 | % 25
  g2 g2 | % 26
  aes1 | % 27
  bes2 bes2 | % 28
  c'2\> c'4 c'4 | % 29
  c'2 c'4 c'4 | % 30
  bes2^\markup { \italic "rit." } bes2 | % 31
  bes1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "B. Sx." } { \clef "bass" \time 4/4 \key ees \major \mark \default ees2\mp ees4 ees4 | % 1
  ees2 ees2 | % 2
  d2 d4 d4 | % 3
  ees2 ees2 | % 4
  ees4 ees4 ees4 ees4 | % 5
  ees2 ees2 | % 6
  d2 d4 d4 | % 7
  ees1 | % 8
  \break
  \mark \default ees,2 ees,4 ees,4 | % 9
  g,2 g,2 | % 10
  f,2 f,4 f,4 | % 11
  f,2 f,2 | % 12
  ees,2\< ees,4 ees,4 | % 13
  aes,2 aes,4 aes,4 | % 14
  ees,2 ees,4 ees,4 | % 15
  bes,1\! | % 16
  \break
  \mark \default ees,2\f ees,4 ees,4 | % 17
  ees,2 ees,2 | % 18
  d,2 d,4 d,4 | % 19
  ees,2 ees,2 | % 20
  ees,2 ees,4 ees,4 | % 21
  aes,2 aes,2 | % 22
  f,2 f,4 f,4 | % 23
  bes,1 | % 24
  \break
  \mark \default ees,1 | % 25
  ees,2 ees,2 | % 26
  f,1 | % 27
  bes,2 bes,2 | % 28
  ees,2\> ees,4 ees,4 | % 29
  f,2 f,4 f,4 | % 30
  d,2^\markup { \italic "rit." } d,2 | % 31
  ees,1\!\mp | % 32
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
  \mark \default c'2 c'4 c'4 | % 9
  d'2 d'2 | % 10
  f'2 f'4 f'4 | % 11
  f'2 f'2 | % 12
  g'2\< g'4 g'4 | % 13
  ees'2 ees'4 ees'4 | % 14
  ees'2 ees'4 ees'4 | % 15
  d'1\! | % 16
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
  \mark \default ees'1 | % 25
  c'2 c'2 | % 26
  c'1 | % 27
  d'2 d'2 | % 28
  g'2\> g'4 g'4 | % 29
  f'2 f'4 f'4 | % 30
  f'2^\markup { \italic "rit." } f'2 | % 31
  g'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tpt. 2" } { \clef "treble" \time 4/4 \key ees \major \mark \default g'2\mp g'4 g'4 | % 1
  g'2 g'2 | % 2
  f'2 f'4 f'4 | % 3
  g'2 g'2 | % 4
  g'4 g'4 g'4 g'4 | % 5
  g'2 g'2 | % 6
  f'2 f'4 f'4 | % 7
  g'1 | % 8
  \break
  \mark \default g'2 g'4 g'4 | % 9
  g'2 g'2 | % 10
  aes'2 aes'4 aes'4 | % 11
  aes'2 aes'2 | % 12
  c''2\< c''4 c''4 | % 13
  c''2 c''4 c''4 | % 14
  bes'2 bes'4 bes'4 | % 15
  bes'1\! | % 16
  \break
  \mark \default g'2\f g'4 g'4 | % 17
  g'2 g'2 | % 18
  f'2 f'4 f'4 | % 19
  ees'2 ees'2 | % 20
  c'2 c'4 c'4 | % 21
  c'2 c'2 | % 22
  c'2 c'4 c'4 | % 23
  d'1 | % 24
  \break
  \mark \default g'1 | % 25
  g'2 g'2 | % 26
  aes'1 | % 27
  bes'2 bes'2 | % 28
  c''2\> c''4 c''4 | % 29
  c''2 c''4 c''4 | % 30
  bes'2^\markup { \italic "rit." } bes'2 | % 31
  bes'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tpt. 3" } { \clef "treble" \time 4/4 \key ees \major \mark \default bes2\mp bes4 bes4 | % 1
  bes2 bes2 | % 2
  bes2 bes4 bes4 | % 3
  bes2 bes2 | % 4
  bes4 bes4 bes4 bes4 | % 5
  bes2 bes2 | % 6
  bes2 bes4 bes4 | % 7
  bes1 | % 8
  \break
  \mark \default g'2 g'4 aes'4 | % 9
  bes'2 g'2 | % 10
  f'2 f'4 g'4 | % 11
  aes'2 f'2 | % 12
  g'2\< g'4 f'4 | % 13
  aes'2 aes'4 g'4 | % 14
  g'2 aes'4 aes'4 | % 15
  f'1\! | % 16
  \break
  \mark \default bes'2\f bes'4 bes'4 | % 17
  bes'2 bes'2 | % 18
  bes'2 bes'4 bes'4 | % 19
  bes'2 bes'2 | % 20
  g'2 g'4 g'4 | % 21
  aes'2 aes'2 | % 22
  aes'2 aes'4 aes'4 | % 23
  bes'1 | % 24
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
\new Staff \with { instrumentName = "Hn. 1" } { \clef "treble" \time 4/4 \key ees \major \mark \default g'2\mp g'4 g'4 | % 1
  g'2 g'2 | % 2
  f'2 f'4 f'4 | % 3
  g'2 g'2 | % 4
  g'4 g'4 g'4 g'4 | % 5
  g'2 g'2 | % 6
  f'2 f'4 f'4 | % 7
  g'1 | % 8
  \break
  \mark \default g2 g4 g4 | % 9
  g2 g2 | % 10
  aes2 aes4 aes4 | % 11
  aes2 aes2 | % 12
  c'2\< c'4 c'4 | % 13
  c'2 c'4 c'4 | % 14
  bes2 bes4 bes4 | % 15
  bes1\! | % 16
  \break
  \mark \default g'2\f g'4 g'4 | % 17
  g'2 g'2 | % 18
  f'2 f'4 f'4 | % 19
  ees'2 ees'2 | % 20
  c'2 c'4 c'4 | % 21
  c'2 c'2 | % 22
  c'2 c'4 c'4 | % 23
  d'1 | % 24
  \break
  \mark \default g1 | % 25
  g2 g2 | % 26
  aes1 | % 27
  bes2 bes2 | % 28
  c'2\> c'4 c'4 | % 29
  c'2 c'4 c'4 | % 30
  bes2^\markup { \italic "rit." } bes2 | % 31
  bes1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Hn. 2" } { \clef "treble" \time 4/4 \key ees \major \mark \default bes2\mp bes4 bes4 | % 1
  bes2 bes2 | % 2
  bes2 bes4 bes4 | % 3
  bes2 bes2 | % 4
  bes4 bes4 bes4 bes4 | % 5
  bes2 bes2 | % 6
  bes2 bes4 bes4 | % 7
  bes1 | % 8
  \break
  \mark \default c'2 c'4 c'4 | % 9
  d'2 d'2 | % 10
  f'2 f'4 f'4 | % 11
  f'2 f'2 | % 12
  g'2\< g'4 g'4 | % 13
  ees'2 ees'4 ees'4 | % 14
  ees'2 ees'4 ees'4 | % 15
  d'1\! | % 16
  \break
  \mark \default bes2\f bes4 bes4 | % 17
  bes2 bes2 | % 18
  bes2 bes4 bes4 | % 19
  bes2 bes2 | % 20
  g2 g4 g4 | % 21
  aes2 aes2 | % 22
  aes2 aes4 aes4 | % 23
  bes1 | % 24
  \break
  \mark \default ees'1 | % 25
  c'2 c'2 | % 26
  c'1 | % 27
  d'2 d'2 | % 28
  g'2\> g'4 g'4 | % 29
  f'2 f'4 f'4 | % 30
  f'2^\markup { \italic "rit." } f'2 | % 31
  g'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 1" } { \clef "bass" \time 4/4 \key ees \major \mark \default g2\mp g4 g4 | % 1
  g2 g2 | % 2
  f2 f4 f4 | % 3
  g2 g2 | % 4
  g4 g4 g4 g4 | % 5
  g2 g2 | % 6
  f2 f4 f4 | % 7
  g1 | % 8
  \break
  \mark \default c2 c4 c4 | % 9
  d2 d2 | % 10
  f2 f4 f4 | % 11
  f2 f2 | % 12
  g2\< g4 g4 | % 13
  ees2 ees4 ees4 | % 14
  ees2 ees4 ees4 | % 15
  d1\! | % 16
  \break
  \mark \default g2\f g4 g4 | % 17
  g2 g2 | % 18
  f2 f4 f4 | % 19
  ees2 ees2 | % 20
  c2 c4 c4 | % 21
  c2 c2 | % 22
  c2 c4 c4 | % 23
  d1 | % 24
  \break
  \mark \default ees1 | % 25
  c2 c2 | % 26
  c1 | % 27
  d2 d2 | % 28
  g2\> g4 g4 | % 29
  f2 f4 f4 | % 30
  f2^\markup { \italic "rit." } f2 | % 31
  g1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 2" } { \clef "bass" \time 4/4 \key ees \major \mark \default bes,2\mp bes,4 bes,4 | % 1
  bes,2 bes,2 | % 2
  bes,2 bes,4 bes,4 | % 3
  bes,2 bes,2 | % 4
  bes,4 bes,4 bes,4 bes,4 | % 5
  bes,2 bes,2 | % 6
  bes,2 bes,4 bes,4 | % 7
  bes,1 | % 8
  \break
  \mark \default g,2 g,4 g,4 | % 9
  g,2 g,2 | % 10
  aes,2 aes,4 aes,4 | % 11
  aes,2 aes,2 | % 12
  c2\< c4 c4 | % 13
  c2 c4 c4 | % 14
  bes,2 bes,4 bes,4 | % 15
  bes,1\! | % 16
  \break
  \mark \default bes2\f bes4 bes4 | % 17
  bes2 bes2 | % 18
  bes2 bes4 bes4 | % 19
  bes2 bes2 | % 20
  g2 g4 g4 | % 21
  aes2 aes2 | % 22
  aes2 aes4 aes4 | % 23
  bes1 | % 24
  \break
  \mark \default g,1 | % 25
  g,2 g,2 | % 26
  aes,1 | % 27
  bes,2 bes,2 | % 28
  c2\> c4 c4 | % 29
  c2 c4 c4 | % 30
  bes,2^\markup { \italic "rit." } bes,2 | % 31
  bes,1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 3" } { \clef "bass" \time 4/4 \key ees \major \mark \default ees2\mp ees4 ees4 | % 1
  ees2 ees2 | % 2
  d2 d4 d4 | % 3
  ees2 ees2 | % 4
  ees4 ees4 ees4 ees4 | % 5
  ees2 ees2 | % 6
  d2 d4 d4 | % 7
  ees1 | % 8
  \break
  \mark \default ees2 ees4 ees4 | % 9
  g2 g2 | % 10
  f2 f4 f4 | % 11
  f2 f2 | % 12
  ees2\< ees4 ees4 | % 13
  aes2 aes4 aes4 | % 14
  ees2 ees4 ees4 | % 15
  bes1\! | % 16
  \break
  \mark \default ees2\f ees4 ees4 | % 17
  ees2 ees2 | % 18
  d2 d4 d4 | % 19
  ees2 ees2 | % 20
  ees2 ees4 ees4 | % 21
  aes2 aes2 | % 22
  f2 f4 f4 | % 23
  bes1 | % 24
  \break
  \mark \default ees1 | % 25
  ees2 ees2 | % 26
  f1 | % 27
  bes2 bes2 | % 28
  ees2\> ees4 ees4 | % 29
  f2 f4 f4 | % 30
  d2^\markup { \italic "rit." } d2 | % 31
  ees1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Euph." } { \clef "bass" \time 4/4 \key ees \major \mark \default bes,2\mp bes,4 bes,4 | % 1
  bes,2 bes,2 | % 2
  bes,2 bes,4 bes,4 | % 3
  bes,2 bes,2 | % 4
  bes,4 bes,4 bes,4 bes,4 | % 5
  bes,2 bes,2 | % 6
  bes,2 bes,4 bes,4 | % 7
  bes,1 | % 8
  \break
  \mark \default g,2 g,4 g,4 | % 9
  g,2 g,2 | % 10
  aes,2 aes,4 aes,4 | % 11
  aes,2 aes,2 | % 12
  c2\< c4 c4 | % 13
  c2 c4 c4 | % 14
  bes,2 bes,4 bes,4 | % 15
  bes,1\! | % 16
  \break
  \mark \default bes2\f bes4 bes4 | % 17
  bes2 bes2 | % 18
  bes2 bes4 bes4 | % 19
  bes2 bes2 | % 20
  g2 g4 g4 | % 21
  aes2 aes2 | % 22
  aes2 aes4 aes4 | % 23
  bes1 | % 24
  \break
  \mark \default g,1 | % 25
  g,2 g,2 | % 26
  aes,1 | % 27
  bes,2 bes,2 | % 28
  c2\> c4 c4 | % 29
  c2 c4 c4 | % 30
  bes,2^\markup { \italic "rit." } bes,2 | % 31
  bes,1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Euph. TC" } { \clef "bass" \time 4/4 \key ees \major \mark \default bes,2\mp bes,4 bes,4 | % 1
  bes,2 bes,2 | % 2
  bes,2 bes,4 bes,4 | % 3
  bes,2 bes,2 | % 4
  bes,4 bes,4 bes,4 bes,4 | % 5
  bes,2 bes,2 | % 6
  bes,2 bes,4 bes,4 | % 7
  bes,1 | % 8
  \break
  \mark \default g,2 g,4 g,4 | % 9
  g,2 g,2 | % 10
  aes,2 aes,4 aes,4 | % 11
  aes,2 aes,2 | % 12
  c2\< c4 c4 | % 13
  c2 c4 c4 | % 14
  bes,2 bes,4 bes,4 | % 15
  bes,1\! | % 16
  \break
  \mark \default bes2\f bes4 bes4 | % 17
  bes2 bes2 | % 18
  bes2 bes4 bes4 | % 19
  bes2 bes2 | % 20
  g2 g4 g4 | % 21
  aes2 aes2 | % 22
  aes2 aes4 aes4 | % 23
  bes1 | % 24
  \break
  \mark \default g,1 | % 25
  g,2 g,2 | % 26
  aes,1 | % 27
  bes,2 bes,2 | % 28
  c2\> c4 c4 | % 29
  c2 c4 c4 | % 30
  bes,2^\markup { \italic "rit." } bes,2 | % 31
  bes,1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tuba" } { \clef "bass" \time 4/4 \key ees \major \mark \default ees,2\mp ees,4 ees,4 | % 1
  ees,2 ees,2 | % 2
  d,2 d,4 d,4 | % 3
  ees,2 ees,2 | % 4
  ees,4 ees,4 ees,4 ees,4 | % 5
  ees,2 ees,2 | % 6
  d,2 d,4 d,4 | % 7
  ees,1 | % 8
  \break
  \mark \default ees,2 ees,4 ees,4 | % 9
  g,2 g,2 | % 10
  f,2 f,4 f,4 | % 11
  f,2 f,2 | % 12
  ees,2\< ees,4 ees,4 | % 13
  aes,2 aes,4 aes,4 | % 14
  ees,2 ees,4 ees,4 | % 15
  bes,1\! | % 16
  \break
  \mark \default ees,2\f ees,4 ees,4 | % 17
  ees,2 ees,2 | % 18
  d,2 d,4 d,4 | % 19
  ees,2 ees,2 | % 20
  ees,2 ees,4 ees,4 | % 21
  aes,2 aes,2 | % 22
  f,2 f,4 f,4 | % 23
  bes,1 | % 24
  \break
  \mark \default ees,1 | % 25
  ees,2 ees,2 | % 26
  f,1 | % 27
  bes,2 bes,2 | % 28
  ees,2\> ees,4 ees,4 | % 29
  f,2 f,4 f,4 | % 30
  d,2^\markup { \italic "rit." } d,2 | % 31
  ees,1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bass" } { \clef "bass" \time 4/4 \key ees \major \mark \default ees,2\mp ees,4 ees,4 | % 1
  ees,2 ees,2 | % 2
  d,2 d,4 d,4 | % 3
  ees,2 ees,2 | % 4
  ees,4 ees,4 ees,4 ees,4 | % 5
  ees,2 ees,2 | % 6
  d,2 d,4 d,4 | % 7
  ees,1 | % 8
  \break
  \mark \default ees,2 ees,4 ees,4 | % 9
  g,2 g,2 | % 10
  f,2 f,4 f,4 | % 11
  f,2 f,2 | % 12
  ees,2\< ees,4 ees,4 | % 13
  aes,2 aes,4 aes,4 | % 14
  ees,2 ees,4 ees,4 | % 15
  bes,1\! | % 16
  \break
  \mark \default ees,2\f ees,4 ees,4 | % 17
  ees,2 ees,2 | % 18
  d,2 d,4 d,4 | % 19
  ees,2 ees,2 | % 20
  ees,2 ees,4 ees,4 | % 21
  aes,2 aes,2 | % 22
  f,2 f,4 f,4 | % 23
  bes,1 | % 24
  \break
  \mark \default ees,1 | % 25
  ees,2 ees,2 | % 26
  f,1 | % 27
  bes,2 bes,2 | % 28
  ees,2\> ees,4 ees,4 | % 29
  f,2 f,4 f,4 | % 30
  d,2^\markup { \italic "rit." } d,2 | % 31
  ees,1\!\mp | % 32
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
\new Staff \with { instrumentName = "Mal." } { \clef "treble" \time 4/4 \key ees \major \mark \default g''4--\mp r4 ees''4-- r4 | % 1
  g'4-- r4 g''4-- r4 | % 2
  bes'4-- r4 f''4-- r4 | % 3
  g'4-- r4 g''4-- r4 | % 4
  g''4-- r4 ees''4-- r4 | % 5
  g'4-- r4 g''4-- r4 | % 6
  bes'4-- r4 f''4-- r4 | % 7
  g'4-- r4 g''4-- r4 | % 8
  \break
  \mark \default g''4-- r4 ees''4-- r4 | % 9
  g'4-- r4 g''4-- r4 | % 10
  aes''4-- r4 f''4-- r4 | % 11
  aes'4-- r4 aes''4-- r4 | % 12
  g''4--\< r4 ees''4-- r4 | % 13
  aes'4-- r4 aes''4-- r4 | % 14
  g''4-- r4 ees''4-- r4 | % 15
  d''4--\! r4 bes'4-- r4 | % 16
  \break
  \mark \default g''4--\f r4 ees''4-- r4 | % 17
  g'4-- r4 g''4-- r4 | % 18
  bes'4-- r4 f''4-- r4 | % 19
  g'4-- r4 g''4-- r4 | % 20
  g''4-- r4 ees''4-- r4 | % 21
  aes'4-- r4 aes''4-- r4 | % 22
  aes''4-- r4 f''4-- r4 | % 23
  d''4-- r4 bes'4-- r4 | % 24
  \break
  \mark \default g''4-- r4 ees''4-- r4 | % 25
  g'4-- r4 g''4-- r4 | % 26
  aes''4-- r4 f''4-- r4 | % 27
  d''4-- r4 bes'4-- r4 | % 28
  g''4--\> r4 ees''4-- r4 | % 29
  aes'4-- r4 aes''4-- r4 | % 30
  bes'4--^\markup { \italic "rit." } r4 f''4-- r4 | % 31
  g'4--\!\mp r4 g''4-- r4 | % 32
 \bar "|." }
\new DrumStaff \with { instrumentName = "S.D." \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table #'((snare default #f 0) (sidestick cross #f 0))) \override Clef.stencil = ##f } \drummode { \time 4/4 \mark \default R1*4/4 | % 1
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
  \mark \default r4 sn4\f r4 sn4 | % 17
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
  r2 sn8\!\mp sn8 sn8 sn8-> | % 32
 \bar "|." }
\new DrumStaff \with { instrumentName = "B.D./Aux" \override StaffSymbol.line-positions = #'(-1 1) drumStyleTable = #(alist->hash-table #'((bassdrum default #f -1) (crashcymbal cross #f 1) (ridecymbal cross #f 1))) \override Clef.stencil = ##f } \drummode { \time 4/4 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default bd2\mp bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2\< bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1\! | % 16
  \break
  \mark \default cymc2->\f r2 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  \break
  \mark \default bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2\> bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2^\markup { \italic "rit." } bd4 bd4 | % 31
  cymc2->\!\mp r2 | % 32
 \bar "|." } >> >> } }

\bookpart { \header { title = "No. 6"  footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \header { piece = "No. 6" opus = "Aim each short note at the long note it leads to, and let the long note sing. The music grows to its loudest point in the third phrase and then settles into the ending: pace your volume." } << \new StaffGroup << \new Staff \with { instrumentName = "Fl. 1" } { \clef "treble" \time 4/4 \key f \major \tempo "Andante" 4 = 76 \mark \default a'4\mp g'4 a'2 | % 1
  f'2 a'2 | % 2
  g'4 f'4 g'2 | % 3
  e'2 g'2 | % 4
  a'2 a'2 | % 5
  f'2 a'2 | % 6
  c''4 bes'4 g'2 | % 7
  f'1 | % 8
  \break
  \mark \default f''4 f''4 f''2 | % 9
  c''2 c''2 | % 10
  d''4 d''4 d''2 | % 11
  d''2 d''2 | % 12
  d''4\< d''4 d''2 | % 13
  d''4 d''4 d''2 | % 14
  c''4 c''4 c''2 | % 15
  c''1\! | % 16
  \break
  \mark \default a'4\f g'4 a'2 | % 17
  f'2 a'2 | % 18
  c''4 bes'4 c''2 | % 19
  a'2 c''2 | % 20
  d''4 c''4 d''2 | % 21
  bes'2 d''2 | % 22
  d'4 g'4 bes'2 | % 23
  c''1 | % 24
  \break
  \mark \default f''2 f''2 | % 25
  f''1 | % 26
  g''2 g''2 | % 27
  g''1 | % 28
  f''4\> f''4 f''2 | % 29
  g''4 g''4 g''2 | % 30
  g''2^\markup { \italic "rit." } g''2 | % 31
  f''1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Fl. 2" } { \clef "treble" \time 4/4 \key f \major \mark \default c''4\mp c''4 c''2 | % 1
  d''2 d''2 | % 2
  d''4 d''4 d''2 | % 3
  c''2 c''2 | % 4
  c''2 c''2 | % 5
  c''2 c''2 | % 6
  c''4 c''4 c''2 | % 7
  c''1 | % 8
  \break
  \mark \default a'4 bes'4 a'2 | % 9
  c''2 a'2 | % 10
  g'4 a'4 g'2 | % 11
  bes'2 g'2 | % 12
  a'4\< g'4 a'2 | % 13
  bes'4 a'4 bes'2 | % 14
  a'4 bes'4 bes'2 | % 15
  c''1\! | % 16
  \break
  \mark \default c''4\f c''4 c''2 | % 17
  c''2 c''2 | % 18
  c''4 c''4 c''2 | % 19
  c''2 c''2 | % 20
  d''4 d''4 d''2 | % 21
  d''2 d''2 | % 22
  d''4 d''4 d''2 | % 23
  c''1 | % 24
  \break
  \mark \default a'2 g'2 | % 25
  a'1 | % 26
  g'2 f'2 | % 27
  g'1 | % 28
  d'4\> g'4 c''2 | % 29
  bes'4 a'4 g'2 | % 30
  c''2^\markup { \italic "rit." } g'2 | % 31
  f'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Ob. 1" } { \clef "treble" \time 4/4 \key f \major \mark \default c''4\mp c''4 c''2 | % 1
  d''2 d''2 | % 2
  d''4 d''4 d''2 | % 3
  c''2 c''2 | % 4
  c''2 c''2 | % 5
  c''2 c''2 | % 6
  c''4 c''4 c''2 | % 7
  c''1 | % 8
  \break
  \mark \default a'4 a'4 a'2 | % 9
  a'2 a'2 | % 10
  bes'4 bes'4 bes'2 | % 11
  g'2 g'2 | % 12
  f'4\< f'4 f'2 | % 13
  f'4 f'4 f'2 | % 14
  f'4 f'4 f'2 | % 15
  g'1\! | % 16
  \break
  \mark \default c''4\f c''4 c''2 | % 17
  c''2 c''2 | % 18
  c''4 c''4 c''2 | % 19
  c''2 c''2 | % 20
  d''4 d''4 d''2 | % 21
  d''2 d''2 | % 22
  d''4 d''4 d''2 | % 23
  c''1 | % 24
  \break
  \mark \default a'2 a'2 | % 25
  a'1 | % 26
  bes'2 bes'2 | % 27
  c''1 | % 28
  a'4\> a'4 a'2 | % 29
  g'4 g'4 g'2 | % 30
  g'2^\markup { \italic "rit." } g'2 | % 31
  a'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Ob. 2" } { \clef "treble" \time 4/4 \key f \major \mark \default a'4\mp a'4 a'2 | % 1
  a'2 a'2 | % 2
  g'4 g'4 g'2 | % 3
  g'2 g'2 | % 4
  a'2 a'2 | % 5
  a'2 a'2 | % 6
  g'4 g'4 g'2 | % 7
  a'1 | % 8
  \break
  \mark \default f'4 f'4 f'2 | % 9
  c'2 c'2 | % 10
  d'4 d'4 d'2 | % 11
  d'2 d'2 | % 12
  d'4\< d'4 d'2 | % 13
  d'4 d'4 d'2 | % 14
  c'4 c'4 c'2 | % 15
  c'1\! | % 16
  \break
  \mark \default a'4\f a'4 a'2 | % 17
  a'2 a'2 | % 18
  g'4 g'4 g'2 | % 19
  f'2 f'2 | % 20
  f'4 f'4 f'2 | % 21
  bes'2 bes'2 | % 22
  bes'4 bes'4 bes'2 | % 23
  g'1 | % 24
  \break
  \mark \default f'2 f'2 | % 25
  f'1 | % 26
  g'2 g'2 | % 27
  g'1 | % 28
  f'4\> f'4 f'2 | % 29
  g'4 g'4 g'2 | % 30
  g'2^\markup { \italic "rit." } g'2 | % 31
  f'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bsn. 1" } { \clef "bass" \time 4/4 \key f \major \mark \default a4\mp a4 a2 | % 1
  a2 a2 | % 2
  g4 g4 g2 | % 3
  g2 g2 | % 4
  a2 a2 | % 5
  a2 a2 | % 6
  g4 g4 g2 | % 7
  a1 | % 8
  \break
  \mark \default a4 a4 a2 | % 9
  a2 a2 | % 10
  bes4 bes4 bes2 | % 11
  g2 g2 | % 12
  f4\< f4 f2 | % 13
  f4 f4 f2 | % 14
  f4 f4 f2 | % 15
  g1\! | % 16
  \break
  \mark \default a4\f a4 a2 | % 17
  a2 a2 | % 18
  g4 g4 g2 | % 19
  f2 f2 | % 20
  f4 f4 f2 | % 21
  bes2 bes2 | % 22
  bes4 bes4 bes2 | % 23
  g1 | % 24
  \break
  \mark \default a2 a2 | % 25
  a1 | % 26
  bes2 bes2 | % 27
  c'1 | % 28
  a4\> a4 a2 | % 29
  g4 g4 g2 | % 30
  g2^\markup { \italic "rit." } g2 | % 31
  a1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bsn. 2" } { \clef "bass" \time 4/4 \key f \major \mark \default f,4\mp f,4 f,2 | % 1
  d,2 d,2 | % 2
  bes,4 bes,4 bes,2 | % 3
  e,2 e,2 | % 4
  f,2 f,2 | % 5
  f,2 f,2 | % 6
  e,4 e,4 e,2 | % 7
  f,1 | % 8
  \break
  \mark \default d,4 d,4 d,2 | % 9
  a,2 a,2 | % 10
  g,4 g,4 g,2 | % 11
  g,2 g,2 | % 12
  d,4\< d,4 d,2 | % 13
  bes,4 bes,4 bes,2 | % 14
  f,4 f,4 f,2 | % 15
  e,1\! | % 16
  \break
  \mark \default f,4\f f,4 f,2 | % 17
  f,2 f,2 | % 18
  e,4 e,4 e,2 | % 19
  f,2 f,2 | % 20
  d,4 d,4 d,2 | % 21
  bes,2 bes,2 | % 22
  g,4 g,4 g,2 | % 23
  e,1 | % 24
  \break
  \mark \default f,2 f,2 | % 25
  d,1 | % 26
  g,2 g,2 | % 27
  e,1 | % 28
  d,4\> d,4 d,2 | % 29
  g,4 g,4 g,2 | % 30
  e,2^\markup { \italic "rit." } e,2 | % 31
  f,1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 1" } { \clef "treble" \time 4/4 \key f \major \mark \default a'4\mp g'4 a'2 | % 1
  f'2 a'2 | % 2
  g'4 f'4 g'2 | % 3
  e'2 g'2 | % 4
  a'2 a'2 | % 5
  f'2 a'2 | % 6
  c''4 bes'4 g'2 | % 7
  f'1 | % 8
  \break
  \mark \default f''4 f''4 f''2 | % 9
  c''2 c''2 | % 10
  d''4 d''4 d''2 | % 11
  d''2 d''2 | % 12
  d''4\< d''4 d''2 | % 13
  d''4 d''4 d''2 | % 14
  c''4 c''4 c''2 | % 15
  c''1\! | % 16
  \break
  \mark \default a'4\f g'4 a'2 | % 17
  f'2 a'2 | % 18
  c''4 bes'4 c''2 | % 19
  a'2 c''2 | % 20
  d''4 c''4 d''2 | % 21
  bes'2 d''2 | % 22
  d'4 g'4 bes'2 | % 23
  c''1 | % 24
  \break
  \mark \default f'2 f'2 | % 25
  f'1 | % 26
  g'2 g'2 | % 27
  g'1 | % 28
  f'4\> f'4 f'2 | % 29
  g'4 g'4 g'2 | % 30
  g'2^\markup { \italic "rit." } g'2 | % 31
  f'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 2" } { \clef "treble" \time 4/4 \key f \major \mark \default c''4\mp c''4 c''2 | % 1
  d''2 d''2 | % 2
  d''4 d''4 d''2 | % 3
  c''2 c''2 | % 4
  c''2 c''2 | % 5
  c''2 c''2 | % 6
  c''4 c''4 c''2 | % 7
  c''1 | % 8
  \break
  \mark \default a'4 a'4 a'2 | % 9
  a'2 a'2 | % 10
  bes'4 bes'4 bes'2 | % 11
  g'2 g'2 | % 12
  f'4\< f'4 f'2 | % 13
  f'4 f'4 f'2 | % 14
  f'4 f'4 f'2 | % 15
  g'1\! | % 16
  \break
  \mark \default c''4\f c''4 c''2 | % 17
  c''2 c''2 | % 18
  c''4 c''4 c''2 | % 19
  c''2 c''2 | % 20
  d''4 d''4 d''2 | % 21
  d''2 d''2 | % 22
  d''4 d''4 d''2 | % 23
  c''1 | % 24
  \break
  \mark \default a'2 a'2 | % 25
  a'1 | % 26
  bes'2 bes'2 | % 27
  c''1 | % 28
  a'4\> a'4 a'2 | % 29
  g'4 g'4 g'2 | % 30
  g'2^\markup { \italic "rit." } g'2 | % 31
  a'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 3" } { \clef "treble" \time 4/4 \key f \major \mark \default a4\mp a4 a2 | % 1
  a2 a2 | % 2
  g4 g4 g2 | % 3
  g2 g2 | % 4
  a2 a2 | % 5
  a2 a2 | % 6
  g4 g4 g2 | % 7
  a1 | % 8
  \break
  \mark \default a4 bes4 a2 | % 9
  c'2 a2 | % 10
  g4 a4 g2 | % 11
  bes2 g2 | % 12
  a4\< g4 a2 | % 13
  bes4 a4 bes2 | % 14
  a4 bes4 bes2 | % 15
  c'1\! | % 16
  \break
  \mark \default a4\f a4 a2 | % 17
  a2 a2 | % 18
  g4 g4 g2 | % 19
  f2 f2 | % 20
  f4 f4 f2 | % 21
  bes2 bes2 | % 22
  bes4 bes4 bes2 | % 23
  g1 | % 24
  \break
  \mark \default a2 g2 | % 25
  a1 | % 26
  g2 f2 | % 27
  g1 | % 28
  d4\> g4 c'2 | % 29
  bes4 a4 g2 | % 30
  c'2^\markup { \italic "rit." } g2 | % 31
  f1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "B. Cl." } { \clef "bass" \time 4/4 \key f \major \mark \default a4\mp a4 a2 | % 1
  a2 a2 | % 2
  g4 g4 g2 | % 3
  g2 g2 | % 4
  a2 a2 | % 5
  a2 a2 | % 6
  g4 g4 g2 | % 7
  a1 | % 8
  \break
  \mark \default a4 a4 a2 | % 9
  a2 a2 | % 10
  bes4 bes4 bes2 | % 11
  g2 g2 | % 12
  f4\< f4 f2 | % 13
  f4 f4 f2 | % 14
  f4 f4 f2 | % 15
  g1\! | % 16
  \break
  \mark \default a4\f a4 a2 | % 17
  a2 a2 | % 18
  g4 g4 g2 | % 19
  f2 f2 | % 20
  f4 f4 f2 | % 21
  bes2 bes2 | % 22
  bes4 bes4 bes2 | % 23
  g1 | % 24
  \break
  \mark \default a,2 a,2 | % 25
  a,1 | % 26
  bes,2 bes,2 | % 27
  c1 | % 28
  a,4\> a,4 a,2 | % 29
  g,4 g,4 g,2 | % 30
  g,2^\markup { \italic "rit." } g,2 | % 31
  a,1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "A. Sx. 1" } { \clef "treble" \time 4/4 \key f \major \mark \default c'4\mp c'4 c'2 | % 1
  d'2 d'2 | % 2
  d'4 d'4 d'2 | % 3
  c'2 c'2 | % 4
  c'2 c'2 | % 5
  c'2 c'2 | % 6
  c'4 c'4 c'2 | % 7
  c'1 | % 8
  \break
  \mark \default a'4 a'4 a'2 | % 9
  a'2 a'2 | % 10
  bes'4 bes'4 bes'2 | % 11
  g'2 g'2 | % 12
  f'4\< f'4 f'2 | % 13
  f'4 f'4 f'2 | % 14
  f'4 f'4 f'2 | % 15
  g'1\! | % 16
  \break
  \mark \default c'4\f c'4 c'2 | % 17
  c'2 c'2 | % 18
  c'4 c'4 c'2 | % 19
  c'2 c'2 | % 20
  d'4 d'4 d'2 | % 21
  d'2 d'2 | % 22
  d'4 d'4 d'2 | % 23
  c'1 | % 24
  \break
  \mark \default a2 a2 | % 25
  a1 | % 26
  bes2 bes2 | % 27
  c'1 | % 28
  a4\> a4 a2 | % 29
  g4 g4 g2 | % 30
  g2^\markup { \italic "rit." } g2 | % 31
  a1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "A. Sx. 2" } { \clef "treble" \time 4/4 \key f \major \mark \default a4\mp a4 a2 | % 1
  a2 a2 | % 2
  g4 g4 g2 | % 3
  g2 g2 | % 4
  a2 a2 | % 5
  a2 a2 | % 6
  g4 g4 g2 | % 7
  a1 | % 8
  \break
  \mark \default f'4 f'4 f'2 | % 9
  c'2 c'2 | % 10
  d'4 d'4 d'2 | % 11
  d'2 d'2 | % 12
  d'4\< d'4 d'2 | % 13
  d'4 d'4 d'2 | % 14
  c'4 c'4 c'2 | % 15
  c'1\! | % 16
  \break
  \mark \default a'4\f a'4 a'2 | % 17
  a'2 a'2 | % 18
  g'4 g'4 g'2 | % 19
  f'2 f'2 | % 20
  f'4 f'4 f'2 | % 21
  bes'2 bes'2 | % 22
  bes'4 bes'4 bes'2 | % 23
  g'1 | % 24
  \break
  \mark \default f'2 f'2 | % 25
  f'1 | % 26
  g'2 g'2 | % 27
  g'1 | % 28
  f'4\> f'4 f'2 | % 29
  g'4 g'4 g'2 | % 30
  g'2^\markup { \italic "rit." } g'2 | % 31
  f'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "T. Sx." } { \clef "treble_8" \time 4/4 \key f \major \mark \default a4\mp a4 a2 | % 1
  a2 a2 | % 2
  g4 g4 g2 | % 3
  g2 g2 | % 4
  a2 a2 | % 5
  a2 a2 | % 6
  g4 g4 g2 | % 7
  a1 | % 8
  \break
  \mark \default a4 a4 a2 | % 9
  a2 a2 | % 10
  bes4 bes4 bes2 | % 11
  g2 g2 | % 12
  f4\< f4 f2 | % 13
  f4 f4 f2 | % 14
  f4 f4 f2 | % 15
  g1\! | % 16
  \break
  \mark \default a4\f a4 a2 | % 17
  a2 a2 | % 18
  g4 g4 g2 | % 19
  f2 f2 | % 20
  f4 f4 f2 | % 21
  bes2 bes2 | % 22
  bes4 bes4 bes2 | % 23
  g1 | % 24
  \break
  \mark \default a2 a2 | % 25
  a1 | % 26
  bes2 bes2 | % 27
  c'1 | % 28
  a4\> a4 a2 | % 29
  g4 g4 g2 | % 30
  g2^\markup { \italic "rit." } g2 | % 31
  a1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "B. Sx." } { \clef "bass" \time 4/4 \key f \major \mark \default f,4\mp f,4 f,2 | % 1
  d,2 d,2 | % 2
  bes,4 bes,4 bes,2 | % 3
  e,2 e,2 | % 4
  f,2 f,2 | % 5
  f,2 f,2 | % 6
  e,4 e,4 e,2 | % 7
  f,1 | % 8
  \break
  \mark \default d,4 d,4 d,2 | % 9
  a,2 a,2 | % 10
  g,4 g,4 g,2 | % 11
  g,2 g,2 | % 12
  d,4\< d,4 d,2 | % 13
  bes,4 bes,4 bes,2 | % 14
  f,4 f,4 f,2 | % 15
  e,1\! | % 16
  \break
  \mark \default f,4\f f,4 f,2 | % 17
  f,2 f,2 | % 18
  e,4 e,4 e,2 | % 19
  f,2 f,2 | % 20
  d,4 d,4 d,2 | % 21
  bes,2 bes,2 | % 22
  g,4 g,4 g,2 | % 23
  e,1 | % 24
  \break
  \mark \default f,2 f,2 | % 25
  d,1 | % 26
  g,2 g,2 | % 27
  e,1 | % 28
  d,4\> d,4 d,2 | % 29
  g,4 g,4 g,2 | % 30
  e,2^\markup { \italic "rit." } e,2 | % 31
  f,1\!\mp | % 32
 \bar "|." } >>
\new StaffGroup << \new Staff \with { instrumentName = "Tpt. 1" } { \clef "treble" \time 4/4 \key f \major \mark \default a'4\mp g'4 a'2 | % 1
  f'2 a'2 | % 2
  g'4 f'4 g'2 | % 3
  e'2 g'2 | % 4
  a'2 a'2 | % 5
  f'2 a'2 | % 6
  c''4 bes'4 g'2 | % 7
  f'1 | % 8
  \break
  \mark \default f'4 f'4 f'2 | % 9
  c'2 c'2 | % 10
  d'4 d'4 d'2 | % 11
  d'2 d'2 | % 12
  d'4\< d'4 d'2 | % 13
  d'4 d'4 d'2 | % 14
  c'4 c'4 c'2 | % 15
  c'1\! | % 16
  \break
  \mark \default a'4\f g'4 a'2 | % 17
  f'2 a'2 | % 18
  c''4 bes'4 c''2 | % 19
  a'2 c''2 | % 20
  d''4 c''4 d''2 | % 21
  bes'2 d''2 | % 22
  d'4 g'4 bes'2 | % 23
  c''1 | % 24
  \break
  \mark \default f'2 f'2 | % 25
  f'1 | % 26
  g'2 g'2 | % 27
  g'1 | % 28
  f'4\> f'4 f'2 | % 29
  g'4 g'4 g'2 | % 30
  g'2^\markup { \italic "rit." } g'2 | % 31
  f'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tpt. 2" } { \clef "treble" \time 4/4 \key f \major \mark \default c''4\mp c''4 c''2 | % 1
  d''2 d''2 | % 2
  d''4 d''4 d''2 | % 3
  c''2 c''2 | % 4
  c''2 c''2 | % 5
  c''2 c''2 | % 6
  c''4 c''4 c''2 | % 7
  c''1 | % 8
  \break
  \mark \default a'4 a'4 a'2 | % 9
  a'2 a'2 | % 10
  bes'4 bes'4 bes'2 | % 11
  g'2 g'2 | % 12
  f'4\< f'4 f'2 | % 13
  f'4 f'4 f'2 | % 14
  f'4 f'4 f'2 | % 15
  g'1\! | % 16
  \break
  \mark \default c''4\f c''4 c''2 | % 17
  c''2 c''2 | % 18
  c''4 c''4 c''2 | % 19
  c''2 c''2 | % 20
  d''4 d''4 d''2 | % 21
  d''2 d''2 | % 22
  d''4 d''4 d''2 | % 23
  c''1 | % 24
  \break
  \mark \default a'2 a'2 | % 25
  a'1 | % 26
  bes'2 bes'2 | % 27
  c''1 | % 28
  a'4\> a'4 a'2 | % 29
  g'4 g'4 g'2 | % 30
  g'2^\markup { \italic "rit." } g'2 | % 31
  a'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tpt. 3" } { \clef "treble" \time 4/4 \key f \major \mark \default a'4\mp a'4 a'2 | % 1
  a'2 a'2 | % 2
  g'4 g'4 g'2 | % 3
  g'2 g'2 | % 4
  a'2 a'2 | % 5
  a'2 a'2 | % 6
  g'4 g'4 g'2 | % 7
  a'1 | % 8
  \break
  \mark \default a'4 bes'4 a'2 | % 9
  c''2 a'2 | % 10
  g'4 a'4 g'2 | % 11
  bes'2 g'2 | % 12
  a'4\< g'4 a'2 | % 13
  bes'4 a'4 bes'2 | % 14
  a'4 bes'4 bes'2 | % 15
  c''1\! | % 16
  \break
  \mark \default a'4\f a'4 a'2 | % 17
  a'2 a'2 | % 18
  g'4 g'4 g'2 | % 19
  f'2 f'2 | % 20
  f'4 f'4 f'2 | % 21
  bes'2 bes'2 | % 22
  bes'4 bes'4 bes'2 | % 23
  g'1 | % 24
  \break
  \mark \default a'2 g'2 | % 25
  a'1 | % 26
  g'2 f'2 | % 27
  g'1 | % 28
  d'4\> g'4 c''2 | % 29
  bes'4 a'4 g'2 | % 30
  c''2^\markup { \italic "rit." } g'2 | % 31
  f'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Hn. 1" } { \clef "treble" \time 4/4 \key f \major \mark \default c'4\mp c'4 c'2 | % 1
  d'2 d'2 | % 2
  d'4 d'4 d'2 | % 3
  c'2 c'2 | % 4
  c'2 c'2 | % 5
  c'2 c'2 | % 6
  c'4 c'4 c'2 | % 7
  c'1 | % 8
  \break
  \mark \default a4 a4 a2 | % 9
  a2 a2 | % 10
  bes4 bes4 bes2 | % 11
  g2 g2 | % 12
  f4\< f4 f2 | % 13
  f4 f4 f2 | % 14
  f4 f4 f2 | % 15
  g1\! | % 16
  \break
  \mark \default c'4\f c'4 c'2 | % 17
  c'2 c'2 | % 18
  c'4 c'4 c'2 | % 19
  c'2 c'2 | % 20
  d'4 d'4 d'2 | % 21
  d'2 d'2 | % 22
  d'4 d'4 d'2 | % 23
  c'1 | % 24
  \break
  \mark \default a2 a2 | % 25
  a1 | % 26
  bes2 bes2 | % 27
  c'1 | % 28
  a4\> a4 a2 | % 29
  g4 g4 g2 | % 30
  g2^\markup { \italic "rit." } g2 | % 31
  a1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Hn. 2" } { \clef "treble" \time 4/4 \key f \major \mark \default a4\mp a4 a2 | % 1
  a2 a2 | % 2
  g4 g4 g2 | % 3
  g2 g2 | % 4
  a2 a2 | % 5
  a2 a2 | % 6
  g4 g4 g2 | % 7
  a1 | % 8
  \break
  \mark \default f'4 f'4 f'2 | % 9
  c'2 c'2 | % 10
  d'4 d'4 d'2 | % 11
  d'2 d'2 | % 12
  d'4\< d'4 d'2 | % 13
  d'4 d'4 d'2 | % 14
  c'4 c'4 c'2 | % 15
  c'1\! | % 16
  \break
  \mark \default a4\f a4 a2 | % 17
  a2 a2 | % 18
  g4 g4 g2 | % 19
  f2 f2 | % 20
  f4 f4 f2 | % 21
  bes2 bes2 | % 22
  bes4 bes4 bes2 | % 23
  g1 | % 24
  \break
  \mark \default f2 f2 | % 25
  f1 | % 26
  g2 g2 | % 27
  g1 | % 28
  f4\> f4 f2 | % 29
  g4 g4 g2 | % 30
  g2^\markup { \italic "rit." } g2 | % 31
  f1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 1" } { \clef "bass" \time 4/4 \key f \major \mark \default c4\mp c4 c2 | % 1
  d2 d2 | % 2
  d4 d4 d2 | % 3
  c2 c2 | % 4
  c2 c2 | % 5
  c2 c2 | % 6
  c4 c4 c2 | % 7
  c1 | % 8
  \break
  \mark \default f4 f4 f2 | % 9
  c2 c2 | % 10
  d4 d4 d2 | % 11
  d2 d2 | % 12
  d4\< d4 d2 | % 13
  d4 d4 d2 | % 14
  c4 c4 c2 | % 15
  c1\! | % 16
  \break
  \mark \default c4\f c4 c2 | % 17
  c2 c2 | % 18
  c4 c4 c2 | % 19
  c2 c2 | % 20
  d4 d4 d2 | % 21
  d2 d2 | % 22
  d4 d4 d2 | % 23
  c1 | % 24
  \break
  \mark \default f2 f2 | % 25
  f1 | % 26
  g2 g2 | % 27
  g1 | % 28
  f4\> f4 f2 | % 29
  g4 g4 g2 | % 30
  g2^\markup { \italic "rit." } g2 | % 31
  f1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 2" } { \clef "bass" \time 4/4 \key f \major \mark \default a4\mp a4 a2 | % 1
  a2 a2 | % 2
  g4 g4 g2 | % 3
  g2 g2 | % 4
  a2 a2 | % 5
  a2 a2 | % 6
  g4 g4 g2 | % 7
  a1 | % 8
  \break
  \mark \default a4 a4 a2 | % 9
  a2 a2 | % 10
  bes4 bes4 bes2 | % 11
  g2 g2 | % 12
  f4\< f4 f2 | % 13
  f4 f4 f2 | % 14
  f4 f4 f2 | % 15
  g1\! | % 16
  \break
  \mark \default a4\f a4 a2 | % 17
  a2 a2 | % 18
  g4 g4 g2 | % 19
  f2 f2 | % 20
  f4 f4 f2 | % 21
  bes2 bes2 | % 22
  bes4 bes4 bes2 | % 23
  g1 | % 24
  \break
  \mark \default a,2 a,2 | % 25
  a,1 | % 26
  bes,2 bes,2 | % 27
  c1 | % 28
  a,4\> a,4 a,2 | % 29
  g,4 g,4 g,2 | % 30
  g,2^\markup { \italic "rit." } g,2 | % 31
  a,1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 3" } { \clef "bass" \time 4/4 \key f \major \mark \default f4\mp f4 f2 | % 1
  d2 d2 | % 2
  bes4 bes4 bes2 | % 3
  e2 e2 | % 4
  f2 f2 | % 5
  f2 f2 | % 6
  e4 e4 e2 | % 7
  f1 | % 8
  \break
  \mark \default d4 d4 d2 | % 9
  a2 a2 | % 10
  g4 g4 g2 | % 11
  g2 g2 | % 12
  d4\< d4 d2 | % 13
  bes4 bes4 bes2 | % 14
  f4 f4 f2 | % 15
  e1\! | % 16
  \break
  \mark \default f4\f f4 f2 | % 17
  f2 f2 | % 18
  e4 e4 e2 | % 19
  f2 f2 | % 20
  d4 d4 d2 | % 21
  bes2 bes2 | % 22
  g4 g4 g2 | % 23
  e1 | % 24
  \break
  \mark \default f2 f2 | % 25
  d1 | % 26
  g2 g2 | % 27
  e1 | % 28
  d4\> d4 d2 | % 29
  g4 g4 g2 | % 30
  e2^\markup { \italic "rit." } e2 | % 31
  f1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Euph." } { \clef "bass" \time 4/4 \key f \major \mark \default a4\mp a4 a2 | % 1
  a2 a2 | % 2
  g4 g4 g2 | % 3
  g2 g2 | % 4
  a2 a2 | % 5
  a2 a2 | % 6
  g4 g4 g2 | % 7
  a1 | % 8
  \break
  \mark \default a4 a4 a2 | % 9
  a2 a2 | % 10
  bes4 bes4 bes2 | % 11
  g2 g2 | % 12
  f4\< f4 f2 | % 13
  f4 f4 f2 | % 14
  f4 f4 f2 | % 15
  g1\! | % 16
  \break
  \mark \default a4\f a4 a2 | % 17
  a2 a2 | % 18
  g4 g4 g2 | % 19
  f2 f2 | % 20
  f4 f4 f2 | % 21
  bes2 bes2 | % 22
  bes4 bes4 bes2 | % 23
  g1 | % 24
  \break
  \mark \default a,2 a,2 | % 25
  a,1 | % 26
  bes,2 bes,2 | % 27
  c1 | % 28
  a,4\> a,4 a,2 | % 29
  g,4 g,4 g,2 | % 30
  g,2^\markup { \italic "rit." } g,2 | % 31
  a,1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Euph. TC" } { \clef "bass" \time 4/4 \key f \major \mark \default a4\mp a4 a2 | % 1
  a2 a2 | % 2
  g4 g4 g2 | % 3
  g2 g2 | % 4
  a2 a2 | % 5
  a2 a2 | % 6
  g4 g4 g2 | % 7
  a1 | % 8
  \break
  \mark \default a4 a4 a2 | % 9
  a2 a2 | % 10
  bes4 bes4 bes2 | % 11
  g2 g2 | % 12
  f4\< f4 f2 | % 13
  f4 f4 f2 | % 14
  f4 f4 f2 | % 15
  g1\! | % 16
  \break
  \mark \default a4\f a4 a2 | % 17
  a2 a2 | % 18
  g4 g4 g2 | % 19
  f2 f2 | % 20
  f4 f4 f2 | % 21
  bes2 bes2 | % 22
  bes4 bes4 bes2 | % 23
  g1 | % 24
  \break
  \mark \default a,2 a,2 | % 25
  a,1 | % 26
  bes,2 bes,2 | % 27
  c1 | % 28
  a,4\> a,4 a,2 | % 29
  g,4 g,4 g,2 | % 30
  g,2^\markup { \italic "rit." } g,2 | % 31
  a,1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tuba" } { \clef "bass" \time 4/4 \key f \major \mark \default f,4\mp f,4 f,2 | % 1
  d,2 d,2 | % 2
  bes,4 bes,4 bes,2 | % 3
  e,2 e,2 | % 4
  f,2 f,2 | % 5
  f,2 f,2 | % 6
  e,4 e,4 e,2 | % 7
  f,1 | % 8
  \break
  \mark \default d,4 d,4 d,2 | % 9
  a,2 a,2 | % 10
  g,4 g,4 g,2 | % 11
  g,2 g,2 | % 12
  d,4\< d,4 d,2 | % 13
  bes,4 bes,4 bes,2 | % 14
  f,4 f,4 f,2 | % 15
  e,1\! | % 16
  \break
  \mark \default f,4\f f,4 f,2 | % 17
  f,2 f,2 | % 18
  e,4 e,4 e,2 | % 19
  f,2 f,2 | % 20
  d,4 d,4 d,2 | % 21
  bes,2 bes,2 | % 22
  g,4 g,4 g,2 | % 23
  e,1 | % 24
  \break
  \mark \default f,2 f,2 | % 25
  d,1 | % 26
  g,2 g,2 | % 27
  e,1 | % 28
  d,4\> d,4 d,2 | % 29
  g,4 g,4 g,2 | % 30
  e,2^\markup { \italic "rit." } e,2 | % 31
  f,1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bass" } { \clef "bass" \time 4/4 \key f \major \mark \default f,4\mp f,4 f,2 | % 1
  d,2 d,2 | % 2
  bes,4 bes,4 bes,2 | % 3
  e,2 e,2 | % 4
  f,2 f,2 | % 5
  f,2 f,2 | % 6
  e,4 e,4 e,2 | % 7
  f,1 | % 8
  \break
  \mark \default d,4 d,4 d,2 | % 9
  a,2 a,2 | % 10
  g,4 g,4 g,2 | % 11
  g,2 g,2 | % 12
  d,4\< d,4 d,2 | % 13
  bes,4 bes,4 bes,2 | % 14
  f,4 f,4 f,2 | % 15
  e,1\! | % 16
  \break
  \mark \default f,4\f f,4 f,2 | % 17
  f,2 f,2 | % 18
  e,4 e,4 e,2 | % 19
  f,2 f,2 | % 20
  d,4 d,4 d,2 | % 21
  bes,2 bes,2 | % 22
  g,4 g,4 g,2 | % 23
  e,1 | % 24
  \break
  \mark \default f,2 f,2 | % 25
  d,1 | % 26
  g,2 g,2 | % 27
  e,1 | % 28
  d,4\> d,4 d,2 | % 29
  g,4 g,4 g,2 | % 30
  e,2^\markup { \italic "rit." } e,2 | % 31
  f,1\!\mp | % 32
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
  c1-- | % 19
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
\new Staff \with { instrumentName = "Mal." } { \clef "treble" \time 4/4 \key f \major \mark \default a''4--\mp r4 f''4-- r4 | % 1
  a'4-- r4 a''4-- r4 | % 2
  g''4-- r4 d''4-- r4 | % 3
  g'4-- r4 g''4-- r4 | % 4
  a''4-- r4 f''4-- r4 | % 5
  a'4-- r4 a''4-- r4 | % 6
  g''4-- r4 e''4-- r4 | % 7
  a'4-- r4 a''4-- r4 | % 8
  \break
  \mark \default a''4-- r4 f''4-- r4 | % 9
  a'4-- r4 a''4-- r4 | % 10
  g''4-- r4 d''4-- r4 | % 11
  g'4-- r4 g''4-- r4 | % 12
  a''4--\< r4 f''4-- r4 | % 13
  d''4-- r4 bes'4-- r4 | % 14
  a''4-- r4 f''4-- r4 | % 15
  g'4--\! r4 g''4-- r4 | % 16
  \break
  \mark \default a''4--\f r4 f''4-- r4 | % 17
  a'4-- r4 a''4-- r4 | % 18
  g''4-- r4 e''4-- r4 | % 19
  a'4-- r4 a''4-- r4 | % 20
  a''4-- r4 f''4-- r4 | % 21
  d''4-- r4 bes'4-- r4 | % 22
  g''4-- r4 d''4-- r4 | % 23
  g'4-- r4 g''4-- r4 | % 24
  \break
  \mark \default a''4-- r4 f''4-- r4 | % 25
  a'4-- r4 a''4-- r4 | % 26
  g''4-- r4 d''4-- r4 | % 27
  g'4-- r4 g''4-- r4 | % 28
  a''4--\> r4 f''4-- r4 | % 29
  g'4-- r4 g''4-- r4 | % 30
  g''4--^\markup { \italic "rit." } r4 e''4-- r4 | % 31
  a'4--\!\mp r4 a''4-- r4 | % 32
 \bar "|." }
\new DrumStaff \with { instrumentName = "S.D." \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table #'((snare default #f 0) (sidestick cross #f 0))) \override Clef.stencil = ##f } \drummode { \time 4/4 \mark \default R1*4/4 | % 1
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
  \mark \default r4 sn4\f r4 sn4 | % 17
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
  r2 sn8\!\mp sn8 sn8 sn8-> | % 32
 \bar "|." }
\new DrumStaff \with { instrumentName = "B.D./Aux" \override StaffSymbol.line-positions = #'(-1 1) drumStyleTable = #(alist->hash-table #'((bassdrum default #f -1) (crashcymbal cross #f 1) (ridecymbal cross #f 1))) \override Clef.stencil = ##f } \drummode { \time 4/4 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default bd2\mp bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2\< bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1\! | % 16
  \break
  \mark \default cymc2->\f r2 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  \break
  \mark \default bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2\> bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2^\markup { \italic "rit." } bd4 bd4 | % 31
  cymc2->\!\mp r2 | % 32
 \bar "|." } >> >> } }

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
  \mark \default d''4 d''4 d''2 | % 9
  d''1 | % 10
  c''4 c''4 c''2 | % 11
  c''1 | % 12
  c''4\< c''4 c''2 | % 13
  d''4 d''4 d''2 | % 14
  c''4 c''4 c''2 | % 15
  c''1\! | % 16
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
\new Staff \with { instrumentName = "Fl. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default d''4\mp d''4 d''2 | % 1
  d''1 | % 2
  c''4 c''4 c''2 | % 3
  c''1 | % 4
  c''2 c''2 | % 5
  d''1 | % 6
  c''4 c''4 c''2 | % 7
  d''1 | % 8
  \break
  \mark \default f'4 ees'4 d'2 | % 9
  f'1 | % 10
  ees'4 d'4 c'2 | % 11
  ees'1 | % 12
  f'4\< g'4 a'2 | % 13
  g'4 a'4 bes'2 | % 14
  g'4 f'4 ees'2 | % 15
  f'1\! | % 16
  \break
  \mark \default c''4\f c''4 c''2 | % 17
  d''1 | % 18
  c''4 c''4 c''2 | % 19
  c''1 | % 20
  d''4 d''4 d''2 | % 21
  ees''1 | % 22
  ees''4 ees''4 ees''2 | % 23
  c''1 | % 24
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
\new Staff \with { instrumentName = "Ob. 1" } { \clef "treble" \time 4/4 \key bes \major \mark \default d''4\mp d''4 d''2 | % 1
  d''1 | % 2
  c''4 c''4 c''2 | % 3
  c''1 | % 4
  c''2 c''2 | % 5
  d''1 | % 6
  c''4 c''4 c''2 | % 7
  d''1 | % 8
  \break
  \mark \default f'4 f'4 f'2 | % 9
  f'1 | % 10
  g'4 g'4 g'2 | % 11
  g'1 | % 12
  f'4\< f'4 f'2 | % 13
  bes'4 bes'4 bes'2 | % 14
  g'4 g'4 g'2 | % 15
  a'1\! | % 16
  \break
  \mark \default c''4\f c''4 c''2 | % 17
  d''1 | % 18
  c''4 c''4 c''2 | % 19
  c''1 | % 20
  d''4 d''4 d''2 | % 21
  ees''1 | % 22
  ees''4 ees''4 ees''2 | % 23
  c''1 | % 24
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
\new Staff \with { instrumentName = "Ob. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default f'4\mp f'4 f'2 | % 1
  f'1 | % 2
  f'4 f'4 f'2 | % 3
  f'1 | % 4
  f'2 f'2 | % 5
  f'1 | % 6
  f'4 f'4 f'2 | % 7
  f'1 | % 8
  \break
  \mark \default d''4 d''4 d''2 | % 9
  d''1 | % 10
  c''4 c''4 c''2 | % 11
  c''1 | % 12
  c''4\< c''4 c''2 | % 13
  d''4 d''4 d''2 | % 14
  c''4 c''4 c''2 | % 15
  c''1\! | % 16
  \break
  \mark \default a'4\f a'4 a'2 | % 17
  f'1 | % 18
  f'4 f'4 f'2 | % 19
  f'1 | % 20
  f'4 f'4 f'2 | % 21
  g'1 | % 22
  c''4 c''4 c''2 | % 23
  a'1 | % 24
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
\new Staff \with { instrumentName = "Bsn. 1" } { \clef "bass" \time 4/4 \key bes \major \mark \default f4\mp f4 f2 | % 1
  f1 | % 2
  f4 f4 f2 | % 3
  f1 | % 4
  f2 f2 | % 5
  f1 | % 6
  f4 f4 f2 | % 7
  f1 | % 8
  \break
  \mark \default f4 f4 f2 | % 9
  f1 | % 10
  g4 g4 g2 | % 11
  g1 | % 12
  f4\< f4 f2 | % 13
  bes4 bes4 bes2 | % 14
  g4 g4 g2 | % 15
  a1\! | % 16
  \break
  \mark \default a4\f a4 a2 | % 17
  f1 | % 18
  f4 f4 f2 | % 19
  f1 | % 20
  f4 f4 f2 | % 21
  g1 | % 22
  c'4 c'4 c'2 | % 23
  a1 | % 24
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
\new Staff \with { instrumentName = "Bsn. 2" } { \clef "bass" \time 4/4 \key bes \major \mark \default bes,4\mp bes,4 bes,2 | % 1
  bes,1 | % 2
  f,4 f,4 f,2 | % 3
  f,1 | % 4
  a,2 a,2 | % 5
  bes,1 | % 6
  a,4 a,4 a,2 | % 7
  bes,1 | % 8
  \break
  \mark \default bes,4 bes,4 bes,2 | % 9
  bes,1 | % 10
  ees,4 ees,4 ees,2 | % 11
  ees,1 | % 12
  a,4\< a,4 a,2 | % 13
  g,4 g,4 g,2 | % 14
  ees,4 ees,4 ees,2 | % 15
  f,1\! | % 16
  \break
  \mark \default f,4\f f,4 f,2 | % 17
  bes,1 | % 18
  f,4 f,4 f,2 | % 19
  f,1 | % 20
  bes,4 bes,4 bes,2 | % 21
  ees,1 | % 22
  ees,4 ees,4 ees,2 | % 23
  f,1 | % 24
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
  \mark \default d''4 d''4 d''2 | % 9
  d''1 | % 10
  c''4 c''4 c''2 | % 11
  c''1 | % 12
  c''4\< c''4 c''2 | % 13
  d''4 d''4 d''2 | % 14
  c''4 c''4 c''2 | % 15
  c''1\! | % 16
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
\new Staff \with { instrumentName = "Cl. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default d''4\mp d''4 d''2 | % 1
  d''1 | % 2
  c''4 c''4 c''2 | % 3
  c''1 | % 4
  c''2 c''2 | % 5
  d''1 | % 6
  c''4 c''4 c''2 | % 7
  d''1 | % 8
  \break
  \mark \default f'4 f'4 f'2 | % 9
  f'1 | % 10
  g'4 g'4 g'2 | % 11
  g'1 | % 12
  f'4\< f'4 f'2 | % 13
  bes'4 bes'4 bes'2 | % 14
  g'4 g'4 g'2 | % 15
  a'1\! | % 16
  \break
  \mark \default c''4\f c''4 c''2 | % 17
  d''1 | % 18
  c''4 c''4 c''2 | % 19
  c''1 | % 20
  d''4 d''4 d''2 | % 21
  ees''1 | % 22
  ees''4 ees''4 ees''2 | % 23
  c''1 | % 24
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
\new Staff \with { instrumentName = "Cl. 3" } { \clef "treble" \time 4/4 \key bes \major \mark \default f'4\mp f'4 f'2 | % 1
  f'1 | % 2
  f'4 f'4 f'2 | % 3
  f'1 | % 4
  f'2 f'2 | % 5
  f'1 | % 6
  f'4 f'4 f'2 | % 7
  f'1 | % 8
  \break
  \mark \default f'4 ees'4 d'2 | % 9
  f'1 | % 10
  ees'4 d'4 c'2 | % 11
  ees'1 | % 12
  f'4\< g'4 a'2 | % 13
  g'4 a'4 bes'2 | % 14
  g'4 f'4 ees'2 | % 15
  f'1\! | % 16
  \break
  \mark \default a4\f a4 a2 | % 17
  f1 | % 18
  f4 f4 f2 | % 19
  f1 | % 20
  f4 f4 f2 | % 21
  g1 | % 22
  c'4 c'4 c'2 | % 23
  a1 | % 24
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
\new Staff \with { instrumentName = "B. Cl." } { \clef "bass" \time 4/4 \key bes \major \mark \default f4\mp f4 f2 | % 1
  f1 | % 2
  f4 f4 f2 | % 3
  f1 | % 4
  f2 f2 | % 5
  f1 | % 6
  f4 f4 f2 | % 7
  f1 | % 8
  \break
  \mark \default f4 f4 f2 | % 9
  f1 | % 10
  g4 g4 g2 | % 11
  g1 | % 12
  f4\< f4 f2 | % 13
  bes4 bes4 bes2 | % 14
  g4 g4 g2 | % 15
  a1\! | % 16
  \break
  \mark \default a,4\f a,4 a,2 | % 17
  f,1 | % 18
  f,4 f,4 f,2 | % 19
  f,1 | % 20
  f,4 f,4 f,2 | % 21
  g,1 | % 22
  c4 c4 c2 | % 23
  a,1 | % 24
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
\new Staff \with { instrumentName = "A. Sx. 1" } { \clef "treble" \time 4/4 \key bes \major \mark \default d'4\mp d'4 d'2 | % 1
  d'1 | % 2
  c'4 c'4 c'2 | % 3
  c'1 | % 4
  c'2 c'2 | % 5
  d'1 | % 6
  c'4 c'4 c'2 | % 7
  d'1 | % 8
  \break
  \mark \default f'4 f'4 f'2 | % 9
  f'1 | % 10
  g'4 g'4 g'2 | % 11
  g'1 | % 12
  f'4\< f'4 f'2 | % 13
  bes'4 bes'4 bes'2 | % 14
  g'4 g'4 g'2 | % 15
  a'1\! | % 16
  \break
  \mark \default c'4\f c'4 c'2 | % 17
  d'1 | % 18
  c'4 c'4 c'2 | % 19
  c'1 | % 20
  d'4 d'4 d'2 | % 21
  ees'1 | % 22
  ees'4 ees'4 ees'2 | % 23
  c'1 | % 24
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
\new Staff \with { instrumentName = "A. Sx. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default f'4\mp f'4 f'2 | % 1
  f'1 | % 2
  f'4 f'4 f'2 | % 3
  f'1 | % 4
  f'2 f'2 | % 5
  f'1 | % 6
  f'4 f'4 f'2 | % 7
  f'1 | % 8
  \break
  \mark \default d'4 d'4 d'2 | % 9
  d'1 | % 10
  c'4 c'4 c'2 | % 11
  c'1 | % 12
  c'4\< c'4 c'2 | % 13
  d'4 d'4 d'2 | % 14
  c'4 c'4 c'2 | % 15
  c'1\! | % 16
  \break
  \mark \default a4\f a4 a2 | % 17
  f1 | % 18
  f4 f4 f2 | % 19
  f1 | % 20
  f4 f4 f2 | % 21
  g1 | % 22
  c'4 c'4 c'2 | % 23
  a1 | % 24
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
\new Staff \with { instrumentName = "T. Sx." } { \clef "treble_8" \time 4/4 \key bes \major \mark \default f4\mp f4 f2 | % 1
  f1 | % 2
  f4 f4 f2 | % 3
  f1 | % 4
  f2 f2 | % 5
  f1 | % 6
  f4 f4 f2 | % 7
  f1 | % 8
  \break
  \mark \default f4 f4 f2 | % 9
  f1 | % 10
  g4 g4 g2 | % 11
  g1 | % 12
  f4\< f4 f2 | % 13
  bes4 bes4 bes2 | % 14
  g4 g4 g2 | % 15
  a1\! | % 16
  \break
  \mark \default a4\f a4 a2 | % 17
  f1 | % 18
  f4 f4 f2 | % 19
  f1 | % 20
  f4 f4 f2 | % 21
  g1 | % 22
  c'4 c'4 c'2 | % 23
  a1 | % 24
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
\new Staff \with { instrumentName = "B. Sx." } { \clef "bass" \time 4/4 \key bes \major \mark \default bes,4\mp bes,4 bes,2 | % 1
  bes,1 | % 2
  f,4 f,4 f,2 | % 3
  f,1 | % 4
  a,2 a,2 | % 5
  bes,1 | % 6
  a,4 a,4 a,2 | % 7
  bes,1 | % 8
  \break
  \mark \default bes,4 bes,4 bes,2 | % 9
  bes,1 | % 10
  ees,4 ees,4 ees,2 | % 11
  ees,1 | % 12
  a,4\< a,4 a,2 | % 13
  g,4 g,4 g,2 | % 14
  ees,4 ees,4 ees,2 | % 15
  f,1\! | % 16
  \break
  \mark \default f,4\f f,4 f,2 | % 17
  bes,1 | % 18
  f,4 f,4 f,2 | % 19
  f,1 | % 20
  bes,4 bes,4 bes,2 | % 21
  ees,1 | % 22
  ees,4 ees,4 ees,2 | % 23
  f,1 | % 24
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
\new StaffGroup << \new Staff \with { instrumentName = "Tpt. 1" } { \clef "treble" \time 4/4 \key bes \major \mark \default f'4\mp g'4 a'2 | % 1
  f'1 | % 2
  a'4 bes'4 c''2 | % 3
  a'1 | % 4
  f'2 a'2 | % 5
  f'1 | % 6
  f'4 a'4 c''2 | % 7
  bes'1 | % 8
  \break
  \mark \default d''4 d''4 d''2 | % 9
  d''1 | % 10
  c''4 c''4 c''2 | % 11
  c''1 | % 12
  c''4\< c''4 c''2 | % 13
  d''4 d''4 d''2 | % 14
  c''4 c''4 c''2 | % 15
  c''1\! | % 16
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
\new Staff \with { instrumentName = "Tpt. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default d''4\mp d''4 d''2 | % 1
  d''1 | % 2
  c''4 c''4 c''2 | % 3
  c''1 | % 4
  c''2 c''2 | % 5
  d''1 | % 6
  c''4 c''4 c''2 | % 7
  d''1 | % 8
  \break
  \mark \default f'4 f'4 f'2 | % 9
  f'1 | % 10
  g'4 g'4 g'2 | % 11
  g'1 | % 12
  f'4\< f'4 f'2 | % 13
  bes'4 bes'4 bes'2 | % 14
  g'4 g'4 g'2 | % 15
  a'1\! | % 16
  \break
  \mark \default c''4\f c''4 c''2 | % 17
  d''1 | % 18
  c''4 c''4 c''2 | % 19
  c''1 | % 20
  d''4 d''4 d''2 | % 21
  ees''1 | % 22
  ees''4 ees''4 ees''2 | % 23
  c''1 | % 24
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
\new Staff \with { instrumentName = "Tpt. 3" } { \clef "treble" \time 4/4 \key bes \major \mark \default f'4\mp f'4 f'2 | % 1
  f'1 | % 2
  f'4 f'4 f'2 | % 3
  f'1 | % 4
  f'2 f'2 | % 5
  f'1 | % 6
  f'4 f'4 f'2 | % 7
  f'1 | % 8
  \break
  \mark \default f'4 ees'4 d'2 | % 9
  f'1 | % 10
  ees'4 d'4 c'2 | % 11
  ees'1 | % 12
  f'4\< g'4 a'2 | % 13
  g'4 a'4 bes'2 | % 14
  g'4 f'4 ees'2 | % 15
  f'1\! | % 16
  \break
  \mark \default a'4\f a'4 a'2 | % 17
  f'1 | % 18
  f'4 f'4 f'2 | % 19
  f'1 | % 20
  f'4 f'4 f'2 | % 21
  g'1 | % 22
  c''4 c''4 c''2 | % 23
  a'1 | % 24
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
\new Staff \with { instrumentName = "Hn. 1" } { \clef "treble" \time 4/4 \key bes \major \mark \default d'4\mp d'4 d'2 | % 1
  d'1 | % 2
  c'4 c'4 c'2 | % 3
  c'1 | % 4
  c'2 c'2 | % 5
  d'1 | % 6
  c'4 c'4 c'2 | % 7
  d'1 | % 8
  \break
  \mark \default f4 f4 f2 | % 9
  f1 | % 10
  g4 g4 g2 | % 11
  g1 | % 12
  f4\< f4 f2 | % 13
  bes4 bes4 bes2 | % 14
  g4 g4 g2 | % 15
  a1\! | % 16
  \break
  \mark \default c'4\f c'4 c'2 | % 17
  d'1 | % 18
  c'4 c'4 c'2 | % 19
  c'1 | % 20
  d'4 d'4 d'2 | % 21
  ees'1 | % 22
  ees'4 ees'4 ees'2 | % 23
  c'1 | % 24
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
\new Staff \with { instrumentName = "Hn. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default f4\mp f4 f2 | % 1
  f1 | % 2
  f4 f4 f2 | % 3
  f1 | % 4
  f2 f2 | % 5
  f1 | % 6
  f4 f4 f2 | % 7
  f1 | % 8
  \break
  \mark \default d'4 d'4 d'2 | % 9
  d'1 | % 10
  c'4 c'4 c'2 | % 11
  c'1 | % 12
  c'4\< c'4 c'2 | % 13
  d'4 d'4 d'2 | % 14
  c'4 c'4 c'2 | % 15
  c'1\! | % 16
  \break
  \mark \default a4\f a4 a2 | % 17
  f1 | % 18
  f4 f4 f2 | % 19
  f1 | % 20
  f4 f4 f2 | % 21
  g1 | % 22
  c'4 c'4 c'2 | % 23
  a1 | % 24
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
\new Staff \with { instrumentName = "Tbn. 1" } { \clef "bass" \time 4/4 \key bes \major \mark \default d4\mp d4 d2 | % 1
  d1 | % 2
  c4 c4 c2 | % 3
  c1 | % 4
  c2 c2 | % 5
  d1 | % 6
  c4 c4 c2 | % 7
  d1 | % 8
  \break
  \mark \default d4 d4 d2 | % 9
  d1 | % 10
  c4 c4 c2 | % 11
  c1 | % 12
  c4\< c4 c2 | % 13
  d4 d4 d2 | % 14
  c4 c4 c2 | % 15
  c1\! | % 16
  \break
  \mark \default c4\f c4 c2 | % 17
  d1 | % 18
  c4 c4 c2 | % 19
  c1 | % 20
  d4 d4 d2 | % 21
  ees1 | % 22
  ees4 ees4 ees2 | % 23
  c1 | % 24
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
\new Staff \with { instrumentName = "Tbn. 2" } { \clef "bass" \time 4/4 \key bes \major \mark \default f4\mp f4 f2 | % 1
  f1 | % 2
  f4 f4 f2 | % 3
  f1 | % 4
  f2 f2 | % 5
  f1 | % 6
  f4 f4 f2 | % 7
  f1 | % 8
  \break
  \mark \default f4 f4 f2 | % 9
  f1 | % 10
  g4 g4 g2 | % 11
  g1 | % 12
  f4\< f4 f2 | % 13
  bes4 bes4 bes2 | % 14
  g4 g4 g2 | % 15
  a1\! | % 16
  \break
  \mark \default a,4\f a,4 a,2 | % 17
  f,1 | % 18
  f,4 f,4 f,2 | % 19
  f,1 | % 20
  f,4 f,4 f,2 | % 21
  g,1 | % 22
  c4 c4 c2 | % 23
  a,1 | % 24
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
\new Staff \with { instrumentName = "Tbn. 3" } { \clef "bass" \time 4/4 \key bes \major \mark \default bes,4\mp bes,4 bes,2 | % 1
  bes,1 | % 2
  f,4 f,4 f,2 | % 3
  f,1 | % 4
  a,2 a,2 | % 5
  bes,1 | % 6
  a,4 a,4 a,2 | % 7
  bes,1 | % 8
  \break
  \mark \default bes4 bes4 bes2 | % 9
  bes1 | % 10
  ees4 ees4 ees2 | % 11
  ees1 | % 12
  a4\< a4 a2 | % 13
  g4 g4 g2 | % 14
  ees4 ees4 ees2 | % 15
  f1\! | % 16
  \break
  \mark \default f4\f f4 f2 | % 17
  bes1 | % 18
  f4 f4 f2 | % 19
  f1 | % 20
  bes4 bes4 bes2 | % 21
  ees1 | % 22
  ees4 ees4 ees2 | % 23
  f1 | % 24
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
\new Staff \with { instrumentName = "Euph." } { \clef "bass" \time 4/4 \key bes \major \mark \default f4\mp f4 f2 | % 1
  f1 | % 2
  f4 f4 f2 | % 3
  f1 | % 4
  f2 f2 | % 5
  f1 | % 6
  f4 f4 f2 | % 7
  f1 | % 8
  \break
  \mark \default f4 f4 f2 | % 9
  f1 | % 10
  g4 g4 g2 | % 11
  g1 | % 12
  f4\< f4 f2 | % 13
  bes4 bes4 bes2 | % 14
  g4 g4 g2 | % 15
  a1\! | % 16
  \break
  \mark \default a,4\f a,4 a,2 | % 17
  f,1 | % 18
  f,4 f,4 f,2 | % 19
  f,1 | % 20
  f,4 f,4 f,2 | % 21
  g,1 | % 22
  c4 c4 c2 | % 23
  a,1 | % 24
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
\new Staff \with { instrumentName = "Euph. TC" } { \clef "bass" \time 4/4 \key bes \major \mark \default f4\mp f4 f2 | % 1
  f1 | % 2
  f4 f4 f2 | % 3
  f1 | % 4
  f2 f2 | % 5
  f1 | % 6
  f4 f4 f2 | % 7
  f1 | % 8
  \break
  \mark \default f4 f4 f2 | % 9
  f1 | % 10
  g4 g4 g2 | % 11
  g1 | % 12
  f4\< f4 f2 | % 13
  bes4 bes4 bes2 | % 14
  g4 g4 g2 | % 15
  a1\! | % 16
  \break
  \mark \default a,4\f a,4 a,2 | % 17
  f,1 | % 18
  f,4 f,4 f,2 | % 19
  f,1 | % 20
  f,4 f,4 f,2 | % 21
  g,1 | % 22
  c4 c4 c2 | % 23
  a,1 | % 24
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
\new Staff \with { instrumentName = "Tuba" } { \clef "bass" \time 4/4 \key bes \major \mark \default bes,4\mp bes,4 bes,2 | % 1
  bes,1 | % 2
  f,4 f,4 f,2 | % 3
  f,1 | % 4
  a,2 a,2 | % 5
  bes,1 | % 6
  a,4 a,4 a,2 | % 7
  bes,1 | % 8
  \break
  \mark \default bes,4 bes,4 bes,2 | % 9
  bes,1 | % 10
  ees,4 ees,4 ees,2 | % 11
  ees,1 | % 12
  a,4\< a,4 a,2 | % 13
  g,4 g,4 g,2 | % 14
  ees,4 ees,4 ees,2 | % 15
  f,1\! | % 16
  \break
  \mark \default f,4\f f,4 f,2 | % 17
  bes,1 | % 18
  f,4 f,4 f,2 | % 19
  f,1 | % 20
  bes,4 bes,4 bes,2 | % 21
  ees,1 | % 22
  ees,4 ees,4 ees,2 | % 23
  f,1 | % 24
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
\new Staff \with { instrumentName = "Bass" } { \clef "bass" \time 4/4 \key bes \major \mark \default bes,4\mp bes,4 bes,2 | % 1
  bes,1 | % 2
  f,4 f,4 f,2 | % 3
  f,1 | % 4
  a,2 a,2 | % 5
  bes,1 | % 6
  a,4 a,4 a,2 | % 7
  bes,1 | % 8
  \break
  \mark \default bes,4 bes,4 bes,2 | % 9
  bes,1 | % 10
  ees,4 ees,4 ees,2 | % 11
  ees,1 | % 12
  a,4\< a,4 a,2 | % 13
  g,4 g,4 g,2 | % 14
  ees,4 ees,4 ees,2 | % 15
  f,1\! | % 16
  \break
  \mark \default f,4\f f,4 f,2 | % 17
  bes,1 | % 18
  f,4 f,4 f,2 | % 19
  f,1 | % 20
  bes,4 bes,4 bes,2 | % 21
  ees,1 | % 22
  ees,4 ees,4 ees,2 | % 23
  f,1 | % 24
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
\new Staff \with { instrumentName = "Mal." } { \clef "treble" \time 4/4 \key bes \major \mark \default bes'4--\mp r4 f''4-- r4 | % 1
  d''4-- r4 bes'4-- r4 | % 2
  a''4-- r4 f''4-- r4 | % 3
  a'4-- r4 a''4-- r4 | % 4
  a''4-- r4 f''4-- r4 | % 5
  d''4-- r4 bes'4-- r4 | % 6
  a''4-- r4 f''4-- r4 | % 7
  d''4-- r4 bes'4-- r4 | % 8
  \break
  \mark \default bes'4-- r4 f''4-- r4 | % 9
  d''4-- r4 bes'4-- r4 | % 10
  g''4-- r4 ees''4-- r4 | % 11
  g'4-- r4 g''4-- r4 | % 12
  a''4--\< r4 f''4-- r4 | % 13
  g'4-- r4 g''4-- r4 | % 14
  g''4-- r4 ees''4-- r4 | % 15
  a'4--\! r4 a''4-- r4 | % 16
  \break
  \mark \default a''4--\f r4 f''4-- r4 | % 17
  d''4-- r4 bes'4-- r4 | % 18
  a''4-- r4 f''4-- r4 | % 19
  a'4-- r4 a''4-- r4 | % 20
  bes'4-- r4 f''4-- r4 | % 21
  g'4-- r4 g''4-- r4 | % 22
  g''4-- r4 ees''4-- r4 | % 23
  a'4-- r4 a''4-- r4 | % 24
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
\new DrumStaff \with { instrumentName = "S.D." \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table #'((snare default #f 0) (sidestick cross #f 0))) \override Clef.stencil = ##f } \drummode { \time 4/4 \mark \default R1*4/4 | % 1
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
  \mark \default r4 sn4\f r4 sn4 | % 17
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
  r2 sn8\!\mp sn8 sn8 sn8-> | % 32
 \bar "|." }
\new DrumStaff \with { instrumentName = "B.D./Aux" \override StaffSymbol.line-positions = #'(-1 1) drumStyleTable = #(alist->hash-table #'((bassdrum default #f -1) (crashcymbal cross #f 1) (ridecymbal cross #f 1))) \override Clef.stencil = ##f } \drummode { \time 4/4 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default bd2\mp bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2\< bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1\! | % 16
  \break
  \mark \default cymc2->\f r2 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  \break
  \mark \default bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2\> bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2^\markup { \italic "rit." } bd4 bd4 | % 31
  cymc2->\!\mp r2 | % 32
 \bar "|." } >> >> } }

\bookpart { \header { title = "No. 8"  footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \header { piece = "No. 8" opus = "Aim each short note at the long note it leads to, and let the long note sing. The opening idea comes back in every phrase, so listen for it in the other parts and match its shape." } << \new StaffGroup << \new Staff \with { instrumentName = "Fl. 1" } { \clef "treble" \time 4/4 \key f \major \tempo "Moderato" 4 = 84 \mark \default a'4\mp g'4 f'4 e'4 | % 1
  g'1 | % 2
  g'4 f'4 e'4 d'4 | % 3
  f'1 | % 4
  a'2 f'4 e'4 | % 5
  g'1 | % 6
  c''4 bes'4 a'4 g'4 | % 7
  f'1 | % 8
  \break
  \mark \default f''4 f''4 f''4 f''4 | % 9
  d''1 | % 10
  d''4 d''4 d''4 d''4 | % 11
  e''1 | % 12
  f''4\< f''4 f''4 f''4 | % 13
  g''4 g''4 g''4 g''4 | % 14
  g''4 g''4 g''4 g''4 | % 15
  g''1\! | % 16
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
  \mark \default c''2 c''2 | % 25
  d''2 d''2 | % 26
  d''2 d''2 | % 27
  c''2 c''2 | % 28
  d''4\> d''4 d''4 d''4 | % 29
  d''4 d''4 d''4 d''4 | % 30
  c''2^\markup { \italic "rit." } c''2 | % 31
  c''1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Fl. 2" } { \clef "treble" \time 4/4 \key f \major \mark \default f''4\mp f''4 f''4 f''4 | % 1
  d''1 | % 2
  c''4 c''4 c''4 c''4 | % 3
  f''1 | % 4
  f''2 f''4 f''4 | % 5
  g''1 | % 6
  g''4 g''4 g''4 g''4 | % 7
  f''1 | % 8
  \break
  \mark \default a'4 bes'4 c''4 d''4 | % 9
  bes'1 | % 10
  g'4 a'4 bes'4 c''4 | % 11
  a'1 | % 12
  a'4\< g'4 f'4 e'4 | % 13
  bes'4 a'4 g'4 f'4 | % 14
  d'4 f'4 g'4 bes'4 | % 15
  c''1\! | % 16
  \break
  \mark \default c''4\f c''4 c''4 c''4 | % 17
  c''1 | % 18
  c''4 c''4 c''4 c''4 | % 19
  d''1 | % 20
  d''4 d''4 d''4 d''4 | % 21
  f''1 | % 22
  d''4 d''4 d''4 d''4 | % 23
  c''1 | % 24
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
\new Staff \with { instrumentName = "Ob. 1" } { \clef "treble" \time 4/4 \key f \major \mark \default f'4\mp f'4 f'4 f'4 | % 1
  d'1 | % 2
  c'4 c'4 c'4 c'4 | % 3
  f'1 | % 4
  f'2 f'4 f'4 | % 5
  g'1 | % 6
  g'4 g'4 g'4 g'4 | % 7
  f'1 | % 8
  \break
  \mark \default c''4 c''4 c''4 c''4 | % 9
  bes'1 | % 10
  bes'4 bes'4 bes'4 bes'4 | % 11
  c''1 | % 12
  a'4\< a'4 a'4 a'4 | % 13
  g'4 g'4 g'4 g'4 | % 14
  bes'4 bes'4 bes'4 bes'4 | % 15
  c''1\! | % 16
  \break
  \mark \default c'4\f c'4 c'4 c'4 | % 17
  c'1 | % 18
  c'4 c'4 c'4 c'4 | % 19
  d'1 | % 20
  d'4 d'4 d'4 d'4 | % 21
  f'1 | % 22
  d'4 d'4 d'4 d'4 | % 23
  c'1 | % 24
  \break
  \mark \default a'2 a'2 | % 25
  bes'2 bes'2 | % 26
  g'2 g'2 | % 27
  g'2 g'2 | % 28
  a'4\> a'4 a'4 a'4 | % 29
  g'4 g'4 g'4 g'4 | % 30
  g'2^\markup { \italic "rit." } g'2 | % 31
  a'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Ob. 2" } { \clef "treble" \time 4/4 \key f \major \mark \default a'4\mp a'4 a'4 a'4 | % 1
  bes'1 | % 2
  g'4 g'4 g'4 g'4 | % 3
  a'1 | % 4
  a'2 a'4 a'4 | % 5
  bes'1 | % 6
  c''4 c''4 c''4 c''4 | % 7
  a'1 | % 8
  \break
  \mark \default f'4 f'4 f'4 f'4 | % 9
  d'1 | % 10
  d'4 d'4 d'4 d'4 | % 11
  e'1 | % 12
  f'4\< f'4 f'4 f'4 | % 13
  g'4 g'4 g'4 g'4 | % 14
  g'4 g'4 g'4 g'4 | % 15
  g'1\! | % 16
  \break
  \mark \default f'4\f f'4 f'4 f'4 | % 17
  g'1 | % 18
  a'4 a'4 a'4 a'4 | % 19
  bes'1 | % 20
  bes'4 bes'4 bes'4 bes'4 | % 21
  a'1 | % 22
  bes'4 bes'4 bes'4 bes'4 | % 23
  g'1 | % 24
  \break
  \mark \default c'2 c'2 | % 25
  d'2 d'2 | % 26
  d'2 d'2 | % 27
  c'2 c'2 | % 28
  d'4\> d'4 d'4 d'4 | % 29
  d'4 d'4 d'4 d'4 | % 30
  c'2^\markup { \italic "rit." } c'2 | % 31
  c'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bsn. 1" } { \clef "bass" \time 4/4 \key f \major \mark \default a4\mp a4 a4 a4 | % 1
  bes1 | % 2
  g4 g4 g4 g4 | % 3
  a1 | % 4
  a2 a4 a4 | % 5
  bes1 | % 6
  c'4 c'4 c'4 c'4 | % 7
  a1 | % 8
  \break
  \mark \default c'4 c'4 c'4 c'4 | % 9
  bes1 | % 10
  bes4 bes4 bes4 bes4 | % 11
  c'1 | % 12
  a4\< a4 a4 a4 | % 13
  g4 g4 g4 g4 | % 14
  bes4 bes4 bes4 bes4 | % 15
  c'1\! | % 16
  \break
  \mark \default f4\f f4 f4 f4 | % 17
  g1 | % 18
  a4 a4 a4 a4 | % 19
  bes1 | % 20
  bes4 bes4 bes4 bes4 | % 21
  a1 | % 22
  bes4 bes4 bes4 bes4 | % 23
  g1 | % 24
  \break
  \mark \default a2 a2 | % 25
  bes2 bes2 | % 26
  g2 g2 | % 27
  g2 g2 | % 28
  a4\> a4 a4 a4 | % 29
  g4 g4 g4 g4 | % 30
  g2^\markup { \italic "rit." } g2 | % 31
  a1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bsn. 2" } { \clef "bass" \time 4/4 \key f \major \mark \default f,4\mp f,4 f,4 f,4 | % 1
  g,1 | % 2
  e,4 e,4 e,4 e,4 | % 3
  f,1 | % 4
  d,2 d,4 d,4 | % 5
  g,1 | % 6
  e,4 e,4 e,4 e,4 | % 7
  f,1 | % 8
  \break
  \mark \default f,4 f,4 f,4 f,4 | % 9
  bes,1 | % 10
  bes,4 bes,4 bes,4 bes,4 | % 11
  a,1 | % 12
  d,4\< d,4 d,4 d,4 | % 13
  g,4 g,4 g,4 g,4 | % 14
  g,4 g,4 g,4 g,4 | % 15
  e,1\! | % 16
  \break
  \mark \default f,4\f f,4 f,4 f,4 | % 17
  e,1 | % 18
  f,4 f,4 f,4 f,4 | % 19
  bes,1 | % 20
  bes,4 bes,4 bes,4 bes,4 | % 21
  f,1 | % 22
  g,4 g,4 g,4 g,4 | % 23
  e,1 | % 24
  \break
  \mark \default f,2 f,2 | % 25
  bes,2 bes,2 | % 26
  bes,2 bes,2 | % 27
  e,2 e,2 | % 28
  f,4\> f,4 f,4 f,4 | % 29
  g,4 g,4 g,4 g,4 | % 30
  e,2^\markup { \italic "rit." } e,2 | % 31
  f,1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 1" } { \clef "treble" \time 4/4 \key f \major \mark \default a'4\mp g'4 f'4 e'4 | % 1
  g'1 | % 2
  g'4 f'4 e'4 d'4 | % 3
  f'1 | % 4
  a'2 f'4 e'4 | % 5
  g'1 | % 6
  c''4 bes'4 a'4 g'4 | % 7
  f'1 | % 8
  \break
  \mark \default f'4 f'4 f'4 f'4 | % 9
  d'1 | % 10
  d'4 d'4 d'4 d'4 | % 11
  e'1 | % 12
  f'4\< f'4 f'4 f'4 | % 13
  g'4 g'4 g'4 g'4 | % 14
  g'4 g'4 g'4 g'4 | % 15
  g'1\! | % 16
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
  \mark \default c''2 c''2 | % 25
  d''2 d''2 | % 26
  d''2 d''2 | % 27
  c''2 c''2 | % 28
  d''4\> d''4 d''4 d''4 | % 29
  d''4 d''4 d''4 d''4 | % 30
  c''2^\markup { \italic "rit." } c''2 | % 31
  c''1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 2" } { \clef "treble" \time 4/4 \key f \major \mark \default f'4\mp f'4 f'4 f'4 | % 1
  d'1 | % 2
  c'4 c'4 c'4 c'4 | % 3
  f'1 | % 4
  f'2 f'4 f'4 | % 5
  g'1 | % 6
  g'4 g'4 g'4 g'4 | % 7
  f'1 | % 8
  \break
  \mark \default c''4 c''4 c''4 c''4 | % 9
  bes'1 | % 10
  bes'4 bes'4 bes'4 bes'4 | % 11
  c''1 | % 12
  a'4\< a'4 a'4 a'4 | % 13
  g'4 g'4 g'4 g'4 | % 14
  bes'4 bes'4 bes'4 bes'4 | % 15
  c''1\! | % 16
  \break
  \mark \default c''4\f c''4 c''4 c''4 | % 17
  c''1 | % 18
  c''4 c''4 c''4 c''4 | % 19
  d''1 | % 20
  d''4 d''4 d''4 d''4 | % 21
  f''1 | % 22
  d''4 d''4 d''4 d''4 | % 23
  c''1 | % 24
  \break
  \mark \default a'2 a'2 | % 25
  bes'2 bes'2 | % 26
  g'2 g'2 | % 27
  g'2 g'2 | % 28
  a'4\> a'4 a'4 a'4 | % 29
  g'4 g'4 g'4 g'4 | % 30
  g'2^\markup { \italic "rit." } g'2 | % 31
  a'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 3" } { \clef "treble" \time 4/4 \key f \major \mark \default a4\mp a4 a4 a4 | % 1
  bes1 | % 2
  g4 g4 g4 g4 | % 3
  a1 | % 4
  a2 a4 a4 | % 5
  bes1 | % 6
  c'4 c'4 c'4 c'4 | % 7
  a1 | % 8
  \break
  \mark \default a4 bes4 c'4 d'4 | % 9
  bes1 | % 10
  g4 a4 bes4 c'4 | % 11
  a1 | % 12
  a4\< g4 f4 e4 | % 13
  bes4 a4 g4 f4 | % 14
  d4 f4 g4 bes4 | % 15
  c'1\! | % 16
  \break
  \mark \default f4\f f4 f4 f4 | % 17
  g1 | % 18
  a4 a4 a4 a4 | % 19
  bes1 | % 20
  bes4 bes4 bes4 bes4 | % 21
  a1 | % 22
  bes4 bes4 bes4 bes4 | % 23
  g1 | % 24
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
\new Staff \with { instrumentName = "B. Cl." } { \clef "bass" \time 4/4 \key f \major \mark \default a,4\mp a,4 a,4 a,4 | % 1
  bes,1 | % 2
  g,4 g,4 g,4 g,4 | % 3
  a,1 | % 4
  a,2 a,4 a,4 | % 5
  bes,1 | % 6
  c4 c4 c4 c4 | % 7
  a,1 | % 8
  \break
  \mark \default c4 c4 c4 c4 | % 9
  bes,1 | % 10
  bes,4 bes,4 bes,4 bes,4 | % 11
  c1 | % 12
  a,4\< a,4 a,4 a,4 | % 13
  g,4 g,4 g,4 g,4 | % 14
  bes,4 bes,4 bes,4 bes,4 | % 15
  c1\! | % 16
  \break
  \mark \default f4\f f4 f4 f4 | % 17
  g1 | % 18
  a4 a4 a4 a4 | % 19
  bes1 | % 20
  bes4 bes4 bes4 bes4 | % 21
  a1 | % 22
  bes4 bes4 bes4 bes4 | % 23
  g1 | % 24
  \break
  \mark \default a2 a2 | % 25
  bes2 bes2 | % 26
  g2 g2 | % 27
  g2 g2 | % 28
  a4\> a4 a4 a4 | % 29
  g4 g4 g4 g4 | % 30
  g2^\markup { \italic "rit." } g2 | % 31
  a1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "A. Sx. 1" } { \clef "treble" \time 4/4 \key f \major \mark \default f'4\mp f'4 f'4 f'4 | % 1
  d'1 | % 2
  c'4 c'4 c'4 c'4 | % 3
  f'1 | % 4
  f'2 f'4 f'4 | % 5
  g'1 | % 6
  g'4 g'4 g'4 g'4 | % 7
  f'1 | % 8
  \break
  \mark \default c'4 c'4 c'4 c'4 | % 9
  bes1 | % 10
  bes4 bes4 bes4 bes4 | % 11
  c'1 | % 12
  a4\< a4 a4 a4 | % 13
  g4 g4 g4 g4 | % 14
  bes4 bes4 bes4 bes4 | % 15
  c'1\! | % 16
  \break
  \mark \default c'4\f c'4 c'4 c'4 | % 17
  c'1 | % 18
  c'4 c'4 c'4 c'4 | % 19
  d'1 | % 20
  d'4 d'4 d'4 d'4 | % 21
  f'1 | % 22
  d'4 d'4 d'4 d'4 | % 23
  c'1 | % 24
  \break
  \mark \default a'2 a'2 | % 25
  bes'2 bes'2 | % 26
  g'2 g'2 | % 27
  g'2 g'2 | % 28
  a'4\> a'4 a'4 a'4 | % 29
  g'4 g'4 g'4 g'4 | % 30
  g'2^\markup { \italic "rit." } g'2 | % 31
  a'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "A. Sx. 2" } { \clef "treble" \time 4/4 \key f \major \mark \default a4\mp a4 a4 a4 | % 1
  bes1 | % 2
  g4 g4 g4 g4 | % 3
  a1 | % 4
  a2 a4 a4 | % 5
  bes1 | % 6
  c'4 c'4 c'4 c'4 | % 7
  a1 | % 8
  \break
  \mark \default f'4 f'4 f'4 f'4 | % 9
  d'1 | % 10
  d'4 d'4 d'4 d'4 | % 11
  e'1 | % 12
  f'4\< f'4 f'4 f'4 | % 13
  g'4 g'4 g'4 g'4 | % 14
  g'4 g'4 g'4 g'4 | % 15
  g'1\! | % 16
  \break
  \mark \default f4\f f4 f4 f4 | % 17
  g1 | % 18
  a4 a4 a4 a4 | % 19
  bes1 | % 20
  bes4 bes4 bes4 bes4 | % 21
  a1 | % 22
  bes4 bes4 bes4 bes4 | % 23
  g1 | % 24
  \break
  \mark \default c'2 c'2 | % 25
  d'2 d'2 | % 26
  d'2 d'2 | % 27
  c'2 c'2 | % 28
  d'4\> d'4 d'4 d'4 | % 29
  d'4 d'4 d'4 d'4 | % 30
  c'2^\markup { \italic "rit." } c'2 | % 31
  c'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "T. Sx." } { \clef "treble_8" \time 4/4 \key f \major \mark \default a4\mp a4 a4 a4 | % 1
  bes1 | % 2
  g4 g4 g4 g4 | % 3
  a1 | % 4
  a2 a4 a4 | % 5
  bes1 | % 6
  c'4 c'4 c'4 c'4 | % 7
  a1 | % 8
  \break
  \mark \default c'4 c'4 c'4 c'4 | % 9
  bes1 | % 10
  bes4 bes4 bes4 bes4 | % 11
  c'1 | % 12
  a4\< a4 a4 a4 | % 13
  g4 g4 g4 g4 | % 14
  bes4 bes4 bes4 bes4 | % 15
  c'1\! | % 16
  \break
  \mark \default f4\f f4 f4 f4 | % 17
  g1 | % 18
  a4 a4 a4 a4 | % 19
  bes1 | % 20
  bes4 bes4 bes4 bes4 | % 21
  a1 | % 22
  bes4 bes4 bes4 bes4 | % 23
  g1 | % 24
  \break
  \mark \default a2 a2 | % 25
  bes2 bes2 | % 26
  g2 g2 | % 27
  g2 g2 | % 28
  a4\> a4 a4 a4 | % 29
  g4 g4 g4 g4 | % 30
  g2^\markup { \italic "rit." } g2 | % 31
  a1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "B. Sx." } { \clef "bass" \time 4/4 \key f \major \mark \default f,4\mp f,4 f,4 f,4 | % 1
  g,1 | % 2
  e,4 e,4 e,4 e,4 | % 3
  f,1 | % 4
  d,2 d,4 d,4 | % 5
  g,1 | % 6
  e,4 e,4 e,4 e,4 | % 7
  f,1 | % 8
  \break
  \mark \default f,4 f,4 f,4 f,4 | % 9
  bes,1 | % 10
  bes,4 bes,4 bes,4 bes,4 | % 11
  a,1 | % 12
  d,4\< d,4 d,4 d,4 | % 13
  g,4 g,4 g,4 g,4 | % 14
  g,4 g,4 g,4 g,4 | % 15
  e,1\! | % 16
  \break
  \mark \default f,4\f f,4 f,4 f,4 | % 17
  e,1 | % 18
  f,4 f,4 f,4 f,4 | % 19
  bes,1 | % 20
  bes,4 bes,4 bes,4 bes,4 | % 21
  f,1 | % 22
  g,4 g,4 g,4 g,4 | % 23
  e,1 | % 24
  \break
  \mark \default f,2 f,2 | % 25
  bes,2 bes,2 | % 26
  bes,2 bes,2 | % 27
  e,2 e,2 | % 28
  f,4\> f,4 f,4 f,4 | % 29
  g,4 g,4 g,4 g,4 | % 30
  e,2^\markup { \italic "rit." } e,2 | % 31
  f,1\!\mp | % 32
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
  \mark \default f'4 f'4 f'4 f'4 | % 9
  d'1 | % 10
  d'4 d'4 d'4 d'4 | % 11
  e'1 | % 12
  f'4\< f'4 f'4 f'4 | % 13
  g'4 g'4 g'4 g'4 | % 14
  g'4 g'4 g'4 g'4 | % 15
  g'1\! | % 16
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
  \mark \default c''2 c''2 | % 25
  d''2 d''2 | % 26
  d''2 d''2 | % 27
  c''2 c''2 | % 28
  d''4\> d''4 d''4 d''4 | % 29
  d''4 d''4 d''4 d''4 | % 30
  c''2^\markup { \italic "rit." } c''2 | % 31
  c''1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tpt. 2" } { \clef "treble" \time 4/4 \key f \major \mark \default f'4\mp f'4 f'4 f'4 | % 1
  d'1 | % 2
  c'4 c'4 c'4 c'4 | % 3
  f'1 | % 4
  f'2 f'4 f'4 | % 5
  g'1 | % 6
  g'4 g'4 g'4 g'4 | % 7
  f'1 | % 8
  \break
  \mark \default c''4 c''4 c''4 c''4 | % 9
  bes'1 | % 10
  bes'4 bes'4 bes'4 bes'4 | % 11
  c''1 | % 12
  a'4\< a'4 a'4 a'4 | % 13
  g'4 g'4 g'4 g'4 | % 14
  bes'4 bes'4 bes'4 bes'4 | % 15
  c''1\! | % 16
  \break
  \mark \default c'4\f c'4 c'4 c'4 | % 17
  c'1 | % 18
  c'4 c'4 c'4 c'4 | % 19
  d'1 | % 20
  d'4 d'4 d'4 d'4 | % 21
  f'1 | % 22
  d'4 d'4 d'4 d'4 | % 23
  c'1 | % 24
  \break
  \mark \default a'2 a'2 | % 25
  bes'2 bes'2 | % 26
  g'2 g'2 | % 27
  g'2 g'2 | % 28
  a'4\> a'4 a'4 a'4 | % 29
  g'4 g'4 g'4 g'4 | % 30
  g'2^\markup { \italic "rit." } g'2 | % 31
  a'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tpt. 3" } { \clef "treble" \time 4/4 \key f \major \mark \default a'4\mp a'4 a'4 a'4 | % 1
  bes'1 | % 2
  g'4 g'4 g'4 g'4 | % 3
  a'1 | % 4
  a'2 a'4 a'4 | % 5
  bes'1 | % 6
  c''4 c''4 c''4 c''4 | % 7
  a'1 | % 8
  \break
  \mark \default a'4 bes'4 c''4 d''4 | % 9
  bes'1 | % 10
  g'4 a'4 bes'4 c''4 | % 11
  a'1 | % 12
  a'4\< g'4 f'4 e'4 | % 13
  bes'4 a'4 g'4 f'4 | % 14
  d'4 f'4 g'4 bes'4 | % 15
  c''1\! | % 16
  \break
  \mark \default f'4\f f'4 f'4 f'4 | % 17
  g'1 | % 18
  a'4 a'4 a'4 a'4 | % 19
  bes'1 | % 20
  bes'4 bes'4 bes'4 bes'4 | % 21
  a'1 | % 22
  bes'4 bes'4 bes'4 bes'4 | % 23
  g'1 | % 24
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
\new Staff \with { instrumentName = "Hn. 1" } { \clef "treble" \time 4/4 \key f \major \mark \default f'4\mp f'4 f'4 f'4 | % 1
  d'1 | % 2
  c'4 c'4 c'4 c'4 | % 3
  f'1 | % 4
  f'2 f'4 f'4 | % 5
  g'1 | % 6
  g'4 g'4 g'4 g'4 | % 7
  f'1 | % 8
  \break
  \mark \default c'4 c'4 c'4 c'4 | % 9
  bes1 | % 10
  bes4 bes4 bes4 bes4 | % 11
  c'1 | % 12
  a4\< a4 a4 a4 | % 13
  g4 g4 g4 g4 | % 14
  bes4 bes4 bes4 bes4 | % 15
  c'1\! | % 16
  \break
  \mark \default c'4\f c'4 c'4 c'4 | % 17
  c'1 | % 18
  c'4 c'4 c'4 c'4 | % 19
  d'1 | % 20
  d'4 d'4 d'4 d'4 | % 21
  f'1 | % 22
  d'4 d'4 d'4 d'4 | % 23
  c'1 | % 24
  \break
  \mark \default a2 a2 | % 25
  bes2 bes2 | % 26
  g2 g2 | % 27
  g2 g2 | % 28
  a4\> a4 a4 a4 | % 29
  g4 g4 g4 g4 | % 30
  g2^\markup { \italic "rit." } g2 | % 31
  a1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Hn. 2" } { \clef "treble" \time 4/4 \key f \major \mark \default a4\mp a4 a4 a4 | % 1
  bes1 | % 2
  g4 g4 g4 g4 | % 3
  a1 | % 4
  a2 a4 a4 | % 5
  bes1 | % 6
  c'4 c'4 c'4 c'4 | % 7
  a1 | % 8
  \break
  \mark \default f'4 f'4 f'4 f'4 | % 9
  d'1 | % 10
  d'4 d'4 d'4 d'4 | % 11
  e'1 | % 12
  f'4\< f'4 f'4 f'4 | % 13
  g'4 g'4 g'4 g'4 | % 14
  g'4 g'4 g'4 g'4 | % 15
  g'1\! | % 16
  \break
  \mark \default f4\f f4 f4 f4 | % 17
  g1 | % 18
  a4 a4 a4 a4 | % 19
  bes1 | % 20
  bes4 bes4 bes4 bes4 | % 21
  a1 | % 22
  bes4 bes4 bes4 bes4 | % 23
  g1 | % 24
  \break
  \mark \default c'2 c'2 | % 25
  d'2 d'2 | % 26
  d'2 d'2 | % 27
  c'2 c'2 | % 28
  d'4\> d'4 d'4 d'4 | % 29
  d'4 d'4 d'4 d'4 | % 30
  c'2^\markup { \italic "rit." } c'2 | % 31
  c'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 1" } { \clef "bass" \time 4/4 \key f \major \mark \default f4\mp f4 f4 f4 | % 1
  d1 | % 2
  c4 c4 c4 c4 | % 3
  f1 | % 4
  f2 f4 f4 | % 5
  g1 | % 6
  g4 g4 g4 g4 | % 7
  f1 | % 8
  \break
  \mark \default f4 f4 f4 f4 | % 9
  d1 | % 10
  d4 d4 d4 d4 | % 11
  e1 | % 12
  f4\< f4 f4 f4 | % 13
  g4 g4 g4 g4 | % 14
  g4 g4 g4 g4 | % 15
  g1\! | % 16
  \break
  \mark \default c4\f c4 c4 c4 | % 17
  c1 | % 18
  c4 c4 c4 c4 | % 19
  d1 | % 20
  d4 d4 d4 d4 | % 21
  f1 | % 22
  d4 d4 d4 d4 | % 23
  c1 | % 24
  \break
  \mark \default c2 c2 | % 25
  d2 d2 | % 26
  d2 d2 | % 27
  c2 c2 | % 28
  d4\> d4 d4 d4 | % 29
  d4 d4 d4 d4 | % 30
  c2^\markup { \italic "rit." } c2 | % 31
  c1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 2" } { \clef "bass" \time 4/4 \key f \major \mark \default a,4\mp a,4 a,4 a,4 | % 1
  bes,1 | % 2
  g,4 g,4 g,4 g,4 | % 3
  a,1 | % 4
  a,2 a,4 a,4 | % 5
  bes,1 | % 6
  c4 c4 c4 c4 | % 7
  a,1 | % 8
  \break
  \mark \default c4 c4 c4 c4 | % 9
  bes,1 | % 10
  bes,4 bes,4 bes,4 bes,4 | % 11
  c1 | % 12
  a,4\< a,4 a,4 a,4 | % 13
  g,4 g,4 g,4 g,4 | % 14
  bes,4 bes,4 bes,4 bes,4 | % 15
  c1\! | % 16
  \break
  \mark \default f4\f f4 f4 f4 | % 17
  g1 | % 18
  a4 a4 a4 a4 | % 19
  bes1 | % 20
  bes4 bes4 bes4 bes4 | % 21
  a1 | % 22
  bes4 bes4 bes4 bes4 | % 23
  g1 | % 24
  \break
  \mark \default a2 a2 | % 25
  bes2 bes2 | % 26
  g2 g2 | % 27
  g2 g2 | % 28
  a4\> a4 a4 a4 | % 29
  g4 g4 g4 g4 | % 30
  g2^\markup { \italic "rit." } g2 | % 31
  a1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 3" } { \clef "bass" \time 4/4 \key f \major \mark \default f4\mp f4 f4 f4 | % 1
  g1 | % 2
  e4 e4 e4 e4 | % 3
  f1 | % 4
  d2 d4 d4 | % 5
  g1 | % 6
  e4 e4 e4 e4 | % 7
  f1 | % 8
  \break
  \mark \default f4 f4 f4 f4 | % 9
  bes1 | % 10
  bes4 bes4 bes4 bes4 | % 11
  a1 | % 12
  d4\< d4 d4 d4 | % 13
  g4 g4 g4 g4 | % 14
  g4 g4 g4 g4 | % 15
  e1\! | % 16
  \break
  \mark \default f4\f f4 f4 f4 | % 17
  e1 | % 18
  f4 f4 f4 f4 | % 19
  bes1 | % 20
  bes4 bes4 bes4 bes4 | % 21
  f1 | % 22
  g4 g4 g4 g4 | % 23
  e1 | % 24
  \break
  \mark \default f2 f2 | % 25
  bes2 bes2 | % 26
  bes2 bes2 | % 27
  e2 e2 | % 28
  f4\> f4 f4 f4 | % 29
  g4 g4 g4 g4 | % 30
  e2^\markup { \italic "rit." } e2 | % 31
  f1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Euph." } { \clef "bass" \time 4/4 \key f \major \mark \default a,4\mp a,4 a,4 a,4 | % 1
  bes,1 | % 2
  g,4 g,4 g,4 g,4 | % 3
  a,1 | % 4
  a,2 a,4 a,4 | % 5
  bes,1 | % 6
  c4 c4 c4 c4 | % 7
  a,1 | % 8
  \break
  \mark \default c4 c4 c4 c4 | % 9
  bes,1 | % 10
  bes,4 bes,4 bes,4 bes,4 | % 11
  c1 | % 12
  a,4\< a,4 a,4 a,4 | % 13
  g,4 g,4 g,4 g,4 | % 14
  bes,4 bes,4 bes,4 bes,4 | % 15
  c1\! | % 16
  \break
  \mark \default f4\f f4 f4 f4 | % 17
  g1 | % 18
  a4 a4 a4 a4 | % 19
  bes1 | % 20
  bes4 bes4 bes4 bes4 | % 21
  a1 | % 22
  bes4 bes4 bes4 bes4 | % 23
  g1 | % 24
  \break
  \mark \default a2 a2 | % 25
  bes2 bes2 | % 26
  g2 g2 | % 27
  g2 g2 | % 28
  a4\> a4 a4 a4 | % 29
  g4 g4 g4 g4 | % 30
  g2^\markup { \italic "rit." } g2 | % 31
  a1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Euph. TC" } { \clef "bass" \time 4/4 \key f \major \mark \default a,4\mp a,4 a,4 a,4 | % 1
  bes,1 | % 2
  g,4 g,4 g,4 g,4 | % 3
  a,1 | % 4
  a,2 a,4 a,4 | % 5
  bes,1 | % 6
  c4 c4 c4 c4 | % 7
  a,1 | % 8
  \break
  \mark \default c4 c4 c4 c4 | % 9
  bes,1 | % 10
  bes,4 bes,4 bes,4 bes,4 | % 11
  c1 | % 12
  a,4\< a,4 a,4 a,4 | % 13
  g,4 g,4 g,4 g,4 | % 14
  bes,4 bes,4 bes,4 bes,4 | % 15
  c1\! | % 16
  \break
  \mark \default f4\f f4 f4 f4 | % 17
  g1 | % 18
  a4 a4 a4 a4 | % 19
  bes1 | % 20
  bes4 bes4 bes4 bes4 | % 21
  a1 | % 22
  bes4 bes4 bes4 bes4 | % 23
  g1 | % 24
  \break
  \mark \default a2 a2 | % 25
  bes2 bes2 | % 26
  g2 g2 | % 27
  g2 g2 | % 28
  a4\> a4 a4 a4 | % 29
  g4 g4 g4 g4 | % 30
  g2^\markup { \italic "rit." } g2 | % 31
  a1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tuba" } { \clef "bass" \time 4/4 \key f \major \mark \default f,4\mp f,4 f,4 f,4 | % 1
  g,1 | % 2
  e,4 e,4 e,4 e,4 | % 3
  f,1 | % 4
  d,2 d,4 d,4 | % 5
  g,1 | % 6
  e,4 e,4 e,4 e,4 | % 7
  f,1 | % 8
  \break
  \mark \default f,4 f,4 f,4 f,4 | % 9
  bes,1 | % 10
  bes,4 bes,4 bes,4 bes,4 | % 11
  a,1 | % 12
  d,4\< d,4 d,4 d,4 | % 13
  g,4 g,4 g,4 g,4 | % 14
  g,4 g,4 g,4 g,4 | % 15
  e,1\! | % 16
  \break
  \mark \default f,4\f f,4 f,4 f,4 | % 17
  e,1 | % 18
  f,4 f,4 f,4 f,4 | % 19
  bes,1 | % 20
  bes,4 bes,4 bes,4 bes,4 | % 21
  f,1 | % 22
  g,4 g,4 g,4 g,4 | % 23
  e,1 | % 24
  \break
  \mark \default f,2 f,2 | % 25
  bes,2 bes,2 | % 26
  bes,2 bes,2 | % 27
  e,2 e,2 | % 28
  f,4\> f,4 f,4 f,4 | % 29
  g,4 g,4 g,4 g,4 | % 30
  e,2^\markup { \italic "rit." } e,2 | % 31
  f,1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bass" } { \clef "bass" \time 4/4 \key f \major \mark \default f,4\mp f,4 f,4 f,4 | % 1
  g,1 | % 2
  e,4 e,4 e,4 e,4 | % 3
  f,1 | % 4
  d,2 d,4 d,4 | % 5
  g,1 | % 6
  e,4 e,4 e,4 e,4 | % 7
  f,1 | % 8
  \break
  \mark \default f,4 f,4 f,4 f,4 | % 9
  bes,1 | % 10
  bes,4 bes,4 bes,4 bes,4 | % 11
  a,1 | % 12
  d,4\< d,4 d,4 d,4 | % 13
  g,4 g,4 g,4 g,4 | % 14
  g,4 g,4 g,4 g,4 | % 15
  e,1\! | % 16
  \break
  \mark \default f,4\f f,4 f,4 f,4 | % 17
  e,1 | % 18
  f,4 f,4 f,4 f,4 | % 19
  bes,1 | % 20
  bes,4 bes,4 bes,4 bes,4 | % 21
  f,1 | % 22
  g,4 g,4 g,4 g,4 | % 23
  e,1 | % 24
  \break
  \mark \default f,2 f,2 | % 25
  bes,2 bes,2 | % 26
  bes,2 bes,2 | % 27
  e,2 e,2 | % 28
  f,4\> f,4 f,4 f,4 | % 29
  g,4 g,4 g,4 g,4 | % 30
  e,2^\markup { \italic "rit." } e,2 | % 31
  f,1\!\mp | % 32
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
\new Staff \with { instrumentName = "Mal." } { \clef "treble" \time 4/4 \key f \major \mark \default a''4--\mp r4 f''4-- r4 | % 1
  g'4-- r4 g''4-- r4 | % 2
  g''4-- r4 e''4-- r4 | % 3
  a'4-- r4 a''4-- r4 | % 4
  a''4-- r4 f''4-- r4 | % 5
  g'4-- r4 g''4-- r4 | % 6
  g''4-- r4 e''4-- r4 | % 7
  a'4-- r4 a''4-- r4 | % 8
  \break
  \mark \default a''4-- r4 f''4-- r4 | % 9
  d''4-- r4 bes'4-- r4 | % 10
  g''4-- r4 d''4-- r4 | % 11
  a'4-- r4 a''4-- r4 | % 12
  a''4--\< r4 f''4-- r4 | % 13
  g'4-- r4 g''4-- r4 | % 14
  g''4-- r4 d''4-- r4 | % 15
  g'4--\! r4 g''4-- r4 | % 16
  \break
  \mark \default a''4--\f r4 f''4-- r4 | % 17
  g'4-- r4 g''4-- r4 | % 18
  a''4-- r4 f''4-- r4 | % 19
  d''4-- r4 bes'4-- r4 | % 20
  bes'4-- r4 f''4-- r4 | % 21
  a'4-- r4 a''4-- r4 | % 22
  g''4-- r4 d''4-- r4 | % 23
  g'4-- r4 g''4-- r4 | % 24
  \break
  \mark \default a''4-- r4 f''4-- r4 | % 25
  d''4-- r4 bes'4-- r4 | % 26
  g''4-- r4 d''4-- r4 | % 27
  g'4-- r4 g''4-- r4 | % 28
  a''4--\> r4 f''4-- r4 | % 29
  g'4-- r4 g''4-- r4 | % 30
  g''4--^\markup { \italic "rit." } r4 e''4-- r4 | % 31
  a'4--\!\mp r4 a''4-- r4 | % 32
 \bar "|." }
\new DrumStaff \with { instrumentName = "S.D." \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table #'((snare default #f 0) (sidestick cross #f 0))) \override Clef.stencil = ##f } \drummode { \time 4/4 \mark \default R1*4/4 | % 1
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
  \mark \default r4 sn4\f r4 sn4 | % 17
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
  r2 sn8\!\mp sn8 sn8 sn8-> | % 32
 \bar "|." }
\new DrumStaff \with { instrumentName = "B.D./Aux" \override StaffSymbol.line-positions = #'(-1 1) drumStyleTable = #(alist->hash-table #'((bassdrum default #f -1) (crashcymbal cross #f 1) (ridecymbal cross #f 1))) \override Clef.stencil = ##f } \drummode { \time 4/4 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default bd2\mp bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2\< bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1\! | % 16
  \break
  \mark \default cymc2->\f r2 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  \break
  \mark \default bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2\> bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2^\markup { \italic "rit." } bd4 bd4 | % 31
  cymc2->\!\mp r2 | % 32
 \bar "|." } >> >> } }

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
  \mark \default c''4 c''4 c''2 | % 9
  c''1 | % 10
  f''4 f''4 f''2 | % 11
  f''1 | % 12
  ees''4\< ees''4 ees''2 | % 13
  c''4 c''4 c''2 | % 14
  c''4 c''4 c''2 | % 15
  d''1\! | % 16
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
  \mark \default g''2 g''2 | % 25
  g''1 | % 26
  f''2 f''2 | % 27
  ees''1 | % 28
  ees''4\> ees''4 ees''2 | % 29
  f''4 f''4 f''2 | % 30
  f''2^\markup { \italic "rit." } f''2 | % 31
  g''1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Fl. 2" } { \clef "treble" \time 4/4 \key ees \major \mark \default g''4\mp g''4 g''2 | % 1
  g''1 | % 2
  f''4 f''4 f''2 | % 3
  ees''1 | % 4
  ees''2 ees''2 | % 5
  g''1 | % 6
  f''4 f''4 f''2 | % 7
  g''1 | % 8
  \break
  \mark \default g'4 f'4 ees'2 | % 9
  ees'1 | % 10
  f'4 ees'4 d'2 | % 11
  d'1 | % 12
  g'4\< aes'4 bes'2 | % 13
  aes'4 bes'4 c''2 | % 14
  c''4 bes'4 aes'2 | % 15
  bes'1\! | % 16
  \break
  \mark \default g''4\f g''4 g''2 | % 17
  g''1 | % 18
  g''4 g''4 g''2 | % 19
  g''1 | % 20
  g''4 g''4 g''2 | % 21
  ees''1 | % 22
  f''4 f''4 f''2 | % 23
  d''1 | % 24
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
\new Staff \with { instrumentName = "Ob. 1" } { \clef "treble" \time 4/4 \key ees \major \mark \default g'4\mp g'4 g'2 | % 1
  g'1 | % 2
  f'4 f'4 f'2 | % 3
  ees'1 | % 4
  ees'2 ees'2 | % 5
  g'1 | % 6
  f'4 f'4 f'2 | % 7
  g'1 | % 8
  \break
  \mark \default g'4 g'4 g'2 | % 9
  aes'1 | % 10
  f'4 f'4 f'2 | % 11
  bes'1 | % 12
  bes'4\< bes'4 bes'2 | % 13
  aes'4 aes'4 aes'2 | % 14
  aes'4 aes'4 aes'2 | % 15
  bes'1\! | % 16
  \break
  \mark \default g'4\f g'4 g'2 | % 17
  g'1 | % 18
  g'4 g'4 g'2 | % 19
  g'1 | % 20
  g'4 g'4 g'2 | % 21
  ees'1 | % 22
  f'4 f'4 f'2 | % 23
  d'1 | % 24
  \break
  \mark \default bes'2 bes'2 | % 25
  bes'1 | % 26
  c''2 c''2 | % 27
  c''1 | % 28
  c''4\> c''4 c''2 | % 29
  c''4 c''4 c''2 | % 30
  bes'2^\markup { \italic "rit." } bes'2 | % 31
  bes'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Ob. 2" } { \clef "treble" \time 4/4 \key ees \major \mark \default bes'4\mp bes'4 bes'2 | % 1
  bes'1 | % 2
  c''4 c''4 c''2 | % 3
  c''1 | % 4
  bes'2 bes'2 | % 5
  bes'1 | % 6
  bes'4 bes'4 bes'2 | % 7
  bes'1 | % 8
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
  \mark \default bes'4\f bes'4 bes'2 | % 17
  bes'1 | % 18
  bes'4 bes'4 bes'2 | % 19
  bes'1 | % 20
  c''4 c''4 c''2 | % 21
  c''1 | % 22
  f'4 f'4 f'2 | % 23
  f'1 | % 24
  \break
  \mark \default g'2 g'2 | % 25
  g'1 | % 26
  f'2 f'2 | % 27
  ees'1 | % 28
  ees'4\> ees'4 ees'2 | % 29
  f'4 f'4 f'2 | % 30
  f'2^\markup { \italic "rit." } f'2 | % 31
  g'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bsn. 1" } { \clef "bass" \time 4/4 \key ees \major \mark \default bes,4\mp bes,4 bes,2 | % 1
  bes,1 | % 2
  c4 c4 c2 | % 3
  c1 | % 4
  bes,2 bes,2 | % 5
  bes,1 | % 6
  bes,4 bes,4 bes,2 | % 7
  bes,1 | % 8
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
  \mark \default bes4\f bes4 bes2 | % 17
  bes1 | % 18
  bes4 bes4 bes2 | % 19
  bes1 | % 20
  c'4 c'4 c'2 | % 21
  c'1 | % 22
  f4 f4 f2 | % 23
  f1 | % 24
  \break
  \mark \default bes,2 bes,2 | % 25
  bes,1 | % 26
  c2 c2 | % 27
  c1 | % 28
  c4\> c4 c2 | % 29
  c4 c4 c2 | % 30
  bes,2^\markup { \italic "rit." } bes,2 | % 31
  bes,1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bsn. 2" } { \clef "bass" \time 4/4 \key ees \major \mark \default ees,4\mp ees,4 ees,2 | % 1
  ees,1 | % 2
  aes,4 aes,4 aes,2 | % 3
  aes,1 | % 4
  ees,2 ees,2 | % 5
  ees,1 | % 6
  d,4 d,4 d,2 | % 7
  ees,1 | % 8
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
  \mark \default ees,4\f ees,4 ees,2 | % 17
  ees,1 | % 18
  g,4 g,4 g,2 | % 19
  g,1 | % 20
  ees,4 ees,4 ees,2 | % 21
  aes,1 | % 22
  aes,4 aes,4 aes,2 | % 23
  bes,1 | % 24
  \break
  \mark \default ees,2 ees,2 | % 25
  ees,1 | % 26
  aes,2 aes,2 | % 27
  aes,1 | % 28
  aes,4\> aes,4 aes,2 | % 29
  f,4 f,4 f,2 | % 30
  d,2^\markup { \italic "rit." } d,2 | % 31
  ees,1\!\mp | % 32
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
  \mark \default c''4 c''4 c''2 | % 9
  c''1 | % 10
  f''4 f''4 f''2 | % 11
  f''1 | % 12
  ees''4\< ees''4 ees''2 | % 13
  c''4 c''4 c''2 | % 14
  c''4 c''4 c''2 | % 15
  d''1\! | % 16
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
  \mark \default g'2 g'2 | % 25
  g'1 | % 26
  f'2 f'2 | % 27
  ees'1 | % 28
  ees'4\> ees'4 ees'2 | % 29
  f'4 f'4 f'2 | % 30
  f'2^\markup { \italic "rit." } f'2 | % 31
  g'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 2" } { \clef "treble" \time 4/4 \key ees \major \mark \default g'4\mp g'4 g'2 | % 1
  g'1 | % 2
  f'4 f'4 f'2 | % 3
  ees'1 | % 4
  ees'2 ees'2 | % 5
  g'1 | % 6
  f'4 f'4 f'2 | % 7
  g'1 | % 8
  \break
  \mark \default g'4 g'4 g'2 | % 9
  aes'1 | % 10
  f'4 f'4 f'2 | % 11
  bes'1 | % 12
  bes'4\< bes'4 bes'2 | % 13
  aes'4 aes'4 aes'2 | % 14
  aes'4 aes'4 aes'2 | % 15
  bes'1\! | % 16
  \break
  \mark \default g'4\f g'4 g'2 | % 17
  g'1 | % 18
  g'4 g'4 g'2 | % 19
  g'1 | % 20
  g'4 g'4 g'2 | % 21
  ees'1 | % 22
  f'4 f'4 f'2 | % 23
  d'1 | % 24
  \break
  \mark \default bes'2 bes'2 | % 25
  bes'1 | % 26
  c''2 c''2 | % 27
  c''1 | % 28
  c''4\> c''4 c''2 | % 29
  c''4 c''4 c''2 | % 30
  bes'2^\markup { \italic "rit." } bes'2 | % 31
  bes'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 3" } { \clef "treble" \time 4/4 \key ees \major \mark \default bes4\mp bes4 bes2 | % 1
  bes1 | % 2
  c'4 c'4 c'2 | % 3
  c'1 | % 4
  bes2 bes2 | % 5
  bes1 | % 6
  bes4 bes4 bes2 | % 7
  bes1 | % 8
  \break
  \mark \default g4 f4 ees2 | % 9
  ees1 | % 10
  f4 ees4 d2 | % 11
  d1 | % 12
  g4\< aes4 bes2 | % 13
  aes4 bes4 c'2 | % 14
  c'4 bes4 aes2 | % 15
  bes1\! | % 16
  \break
  \mark \default bes4\f bes4 bes2 | % 17
  bes1 | % 18
  bes4 bes4 bes2 | % 19
  bes1 | % 20
  c'4 c'4 c'2 | % 21
  c'1 | % 22
  f4 f4 f2 | % 23
  f1 | % 24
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
\new Staff \with { instrumentName = "B. Cl." } { \clef "bass" \time 4/4 \key ees \major \mark \default bes,4\mp bes,4 bes,2 | % 1
  bes,1 | % 2
  c4 c4 c2 | % 3
  c1 | % 4
  bes,2 bes,2 | % 5
  bes,1 | % 6
  bes,4 bes,4 bes,2 | % 7
  bes,1 | % 8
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
  \mark \default bes,4\f bes,4 bes,2 | % 17
  bes,1 | % 18
  bes,4 bes,4 bes,2 | % 19
  bes,1 | % 20
  c4 c4 c2 | % 21
  c1 | % 22
  f,4 f,4 f,2 | % 23
  f,1 | % 24
  \break
  \mark \default bes,2 bes,2 | % 25
  bes,1 | % 26
  c2 c2 | % 27
  c1 | % 28
  c4\> c4 c2 | % 29
  c4 c4 c2 | % 30
  bes,2^\markup { \italic "rit." } bes,2 | % 31
  bes,1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "A. Sx. 1" } { \clef "treble" \time 4/4 \key ees \major \mark \default g'4\mp g'4 g'2 | % 1
  g'1 | % 2
  f'4 f'4 f'2 | % 3
  ees'1 | % 4
  ees'2 ees'2 | % 5
  g'1 | % 6
  f'4 f'4 f'2 | % 7
  g'1 | % 8
  \break
  \mark \default g'4 g'4 g'2 | % 9
  aes'1 | % 10
  f'4 f'4 f'2 | % 11
  bes'1 | % 12
  bes'4\< bes'4 bes'2 | % 13
  aes'4 aes'4 aes'2 | % 14
  aes'4 aes'4 aes'2 | % 15
  bes'1\! | % 16
  \break
  \mark \default g'4\f g'4 g'2 | % 17
  g'1 | % 18
  g'4 g'4 g'2 | % 19
  g'1 | % 20
  g'4 g'4 g'2 | % 21
  ees'1 | % 22
  f'4 f'4 f'2 | % 23
  d'1 | % 24
  \break
  \mark \default bes2 bes2 | % 25
  bes1 | % 26
  c'2 c'2 | % 27
  c'1 | % 28
  c'4\> c'4 c'2 | % 29
  c'4 c'4 c'2 | % 30
  bes2^\markup { \italic "rit." } bes2 | % 31
  bes1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "A. Sx. 2" } { \clef "treble" \time 4/4 \key ees \major \mark \default bes4\mp bes4 bes2 | % 1
  bes1 | % 2
  c'4 c'4 c'2 | % 3
  c'1 | % 4
  bes2 bes2 | % 5
  bes1 | % 6
  bes4 bes4 bes2 | % 7
  bes1 | % 8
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
  \mark \default bes4\f bes4 bes2 | % 17
  bes1 | % 18
  bes4 bes4 bes2 | % 19
  bes1 | % 20
  c'4 c'4 c'2 | % 21
  c'1 | % 22
  f4 f4 f2 | % 23
  f1 | % 24
  \break
  \mark \default g'2 g'2 | % 25
  g'1 | % 26
  f'2 f'2 | % 27
  ees'1 | % 28
  ees'4\> ees'4 ees'2 | % 29
  f'4 f'4 f'2 | % 30
  f'2^\markup { \italic "rit." } f'2 | % 31
  g'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "T. Sx." } { \clef "treble_8" \time 4/4 \key ees \major \mark \default bes4\mp bes4 bes2 | % 1
  bes1 | % 2
  c'4 c'4 c'2 | % 3
  c'1 | % 4
  bes2 bes2 | % 5
  bes1 | % 6
  bes4 bes4 bes2 | % 7
  bes1 | % 8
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
  \mark \default bes4\f bes4 bes2 | % 17
  bes1 | % 18
  bes4 bes4 bes2 | % 19
  bes1 | % 20
  c'4 c'4 c'2 | % 21
  c'1 | % 22
  f4 f4 f2 | % 23
  f1 | % 24
  \break
  \mark \default bes2 bes2 | % 25
  bes1 | % 26
  c'2 c'2 | % 27
  c'1 | % 28
  c'4\> c'4 c'2 | % 29
  c'4 c'4 c'2 | % 30
  bes2^\markup { \italic "rit." } bes2 | % 31
  bes1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "B. Sx." } { \clef "bass" \time 4/4 \key ees \major \mark \default ees,4\mp ees,4 ees,2 | % 1
  ees,1 | % 2
  aes,4 aes,4 aes,2 | % 3
  aes,1 | % 4
  ees,2 ees,2 | % 5
  ees,1 | % 6
  d,4 d,4 d,2 | % 7
  ees,1 | % 8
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
  \mark \default ees,4\f ees,4 ees,2 | % 17
  ees,1 | % 18
  g,4 g,4 g,2 | % 19
  g,1 | % 20
  ees,4 ees,4 ees,2 | % 21
  aes,1 | % 22
  aes,4 aes,4 aes,2 | % 23
  bes,1 | % 24
  \break
  \mark \default ees,2 ees,2 | % 25
  ees,1 | % 26
  aes,2 aes,2 | % 27
  aes,1 | % 28
  aes,4\> aes,4 aes,2 | % 29
  f,4 f,4 f,2 | % 30
  d,2^\markup { \italic "rit." } d,2 | % 31
  ees,1\!\mp | % 32
 \bar "|." } >>
\new StaffGroup << \new Staff \with { instrumentName = "Tpt. 1" } { \clef "treble" \time 4/4 \key ees \major \mark \default g'4\mp aes'4 bes'2 | % 1
  bes'1 | % 2
  f'4 g'4 aes'2 | % 3
  aes'1 | % 4
  g'2 bes'2 | % 5
  bes'1 | % 6
  bes'4 aes'4 f'2 | % 7
  ees'1 | % 8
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
  \mark \default g'4\f aes'4 bes'2 | % 17
  bes'1 | % 18
  bes'4 c''4 d''2 | % 19
  d''1 | % 20
  c''4 d''4 ees''2 | % 21
  ees''1 | % 22
  c''4 bes'4 aes'2 | % 23
  bes'1 | % 24
  \break
  \mark \default g'2 g'2 | % 25
  g'1 | % 26
  f'2 f'2 | % 27
  ees'1 | % 28
  ees'4\> ees'4 ees'2 | % 29
  f'4 f'4 f'2 | % 30
  f'2^\markup { \italic "rit." } f'2 | % 31
  g'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tpt. 2" } { \clef "treble" \time 4/4 \key ees \major \mark \default g'4\mp g'4 g'2 | % 1
  g'1 | % 2
  f'4 f'4 f'2 | % 3
  ees'1 | % 4
  ees'2 ees'2 | % 5
  g'1 | % 6
  f'4 f'4 f'2 | % 7
  g'1 | % 8
  \break
  \mark \default g'4 g'4 g'2 | % 9
  aes'1 | % 10
  f'4 f'4 f'2 | % 11
  bes'1 | % 12
  bes'4\< bes'4 bes'2 | % 13
  aes'4 aes'4 aes'2 | % 14
  aes'4 aes'4 aes'2 | % 15
  bes'1\! | % 16
  \break
  \mark \default g'4\f g'4 g'2 | % 17
  g'1 | % 18
  g'4 g'4 g'2 | % 19
  g'1 | % 20
  g'4 g'4 g'2 | % 21
  ees'1 | % 22
  f'4 f'4 f'2 | % 23
  d'1 | % 24
  \break
  \mark \default bes'2 bes'2 | % 25
  bes'1 | % 26
  c''2 c''2 | % 27
  c''1 | % 28
  c''4\> c''4 c''2 | % 29
  c''4 c''4 c''2 | % 30
  bes'2^\markup { \italic "rit." } bes'2 | % 31
  bes'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tpt. 3" } { \clef "treble" \time 4/4 \key ees \major \mark \default bes4\mp bes4 bes2 | % 1
  bes1 | % 2
  c'4 c'4 c'2 | % 3
  c'1 | % 4
  bes2 bes2 | % 5
  bes1 | % 6
  bes4 bes4 bes2 | % 7
  bes1 | % 8
  \break
  \mark \default g'4 f'4 ees'2 | % 9
  ees'1 | % 10
  f'4 ees'4 d'2 | % 11
  d'1 | % 12
  g'4\< aes'4 bes'2 | % 13
  aes'4 bes'4 c''2 | % 14
  c''4 bes'4 aes'2 | % 15
  bes'1\! | % 16
  \break
  \mark \default bes'4\f bes'4 bes'2 | % 17
  bes'1 | % 18
  bes'4 bes'4 bes'2 | % 19
  bes'1 | % 20
  c''4 c''4 c''2 | % 21
  c''1 | % 22
  f'4 f'4 f'2 | % 23
  f'1 | % 24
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
\new Staff \with { instrumentName = "Hn. 1" } { \clef "treble" \time 4/4 \key ees \major \mark \default g'4\mp g'4 g'2 | % 1
  g'1 | % 2
  f'4 f'4 f'2 | % 3
  ees'1 | % 4
  ees'2 ees'2 | % 5
  g'1 | % 6
  f'4 f'4 f'2 | % 7
  g'1 | % 8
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
  \mark \default g'4\f g'4 g'2 | % 17
  g'1 | % 18
  g'4 g'4 g'2 | % 19
  g'1 | % 20
  g'4 g'4 g'2 | % 21
  ees'1 | % 22
  f'4 f'4 f'2 | % 23
  d'1 | % 24
  \break
  \mark \default bes2 bes2 | % 25
  bes1 | % 26
  c'2 c'2 | % 27
  c'1 | % 28
  c'4\> c'4 c'2 | % 29
  c'4 c'4 c'2 | % 30
  bes2^\markup { \italic "rit." } bes2 | % 31
  bes1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Hn. 2" } { \clef "treble" \time 4/4 \key ees \major \mark \default bes4\mp bes4 bes2 | % 1
  bes1 | % 2
  c'4 c'4 c'2 | % 3
  c'1 | % 4
  bes2 bes2 | % 5
  bes1 | % 6
  bes4 bes4 bes2 | % 7
  bes1 | % 8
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
  \mark \default bes4\f bes4 bes2 | % 17
  bes1 | % 18
  bes4 bes4 bes2 | % 19
  bes1 | % 20
  c'4 c'4 c'2 | % 21
  c'1 | % 22
  f4 f4 f2 | % 23
  f1 | % 24
  \break
  \mark \default g'2 g'2 | % 25
  g'1 | % 26
  f'2 f'2 | % 27
  ees'1 | % 28
  ees'4\> ees'4 ees'2 | % 29
  f'4 f'4 f'2 | % 30
  f'2^\markup { \italic "rit." } f'2 | % 31
  g'1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 1" } { \clef "bass" \time 4/4 \key ees \major \mark \default g4\mp g4 g2 | % 1
  g1 | % 2
  f4 f4 f2 | % 3
  ees1 | % 4
  ees2 ees2 | % 5
  g1 | % 6
  f4 f4 f2 | % 7
  g1 | % 8
  \break
  \mark \default c4 c4 c2 | % 9
  c1 | % 10
  f4 f4 f2 | % 11
  f1 | % 12
  ees4\< ees4 ees2 | % 13
  c4 c4 c2 | % 14
  c4 c4 c2 | % 15
  d1\! | % 16
  \break
  \mark \default g4\f g4 g2 | % 17
  g1 | % 18
  g4 g4 g2 | % 19
  g1 | % 20
  g4 g4 g2 | % 21
  ees1 | % 22
  f4 f4 f2 | % 23
  d1 | % 24
  \break
  \mark \default g2 g2 | % 25
  g1 | % 26
  f2 f2 | % 27
  ees1 | % 28
  ees4\> ees4 ees2 | % 29
  f4 f4 f2 | % 30
  f2^\markup { \italic "rit." } f2 | % 31
  g1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 2" } { \clef "bass" \time 4/4 \key ees \major \mark \default bes,4\mp bes,4 bes,2 | % 1
  bes,1 | % 2
  c4 c4 c2 | % 3
  c1 | % 4
  bes,2 bes,2 | % 5
  bes,1 | % 6
  bes,4 bes,4 bes,2 | % 7
  bes,1 | % 8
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
  \mark \default bes,4\f bes,4 bes,2 | % 17
  bes,1 | % 18
  bes,4 bes,4 bes,2 | % 19
  bes,1 | % 20
  c4 c4 c2 | % 21
  c1 | % 22
  f,4 f,4 f,2 | % 23
  f,1 | % 24
  \break
  \mark \default bes,2 bes,2 | % 25
  bes,1 | % 26
  c2 c2 | % 27
  c1 | % 28
  c4\> c4 c2 | % 29
  c4 c4 c2 | % 30
  bes,2^\markup { \italic "rit." } bes,2 | % 31
  bes,1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 3" } { \clef "bass" \time 4/4 \key ees \major \mark \default ees4\mp ees4 ees2 | % 1
  ees1 | % 2
  aes4 aes4 aes2 | % 3
  aes1 | % 4
  ees2 ees2 | % 5
  ees1 | % 6
  d4 d4 d2 | % 7
  ees1 | % 8
  \break
  \mark \default ees4 ees4 ees2 | % 9
  aes1 | % 10
  d4 d4 d2 | % 11
  bes1 | % 12
  ees4\< ees4 ees2 | % 13
  aes4 aes4 aes2 | % 14
  f4 f4 f2 | % 15
  bes1\! | % 16
  \break
  \mark \default ees4\f ees4 ees2 | % 17
  ees1 | % 18
  g4 g4 g2 | % 19
  g1 | % 20
  ees4 ees4 ees2 | % 21
  aes1 | % 22
  aes4 aes4 aes2 | % 23
  bes1 | % 24
  \break
  \mark \default ees2 ees2 | % 25
  ees1 | % 26
  aes2 aes2 | % 27
  aes1 | % 28
  aes4\> aes4 aes2 | % 29
  f4 f4 f2 | % 30
  d2^\markup { \italic "rit." } d2 | % 31
  ees1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Euph." } { \clef "bass" \time 4/4 \key ees \major \mark \default bes,4\mp bes,4 bes,2 | % 1
  bes,1 | % 2
  c4 c4 c2 | % 3
  c1 | % 4
  bes,2 bes,2 | % 5
  bes,1 | % 6
  bes,4 bes,4 bes,2 | % 7
  bes,1 | % 8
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
  \mark \default bes,4\f bes,4 bes,2 | % 17
  bes,1 | % 18
  bes,4 bes,4 bes,2 | % 19
  bes,1 | % 20
  c4 c4 c2 | % 21
  c1 | % 22
  f,4 f,4 f,2 | % 23
  f,1 | % 24
  \break
  \mark \default bes,2 bes,2 | % 25
  bes,1 | % 26
  c2 c2 | % 27
  c1 | % 28
  c4\> c4 c2 | % 29
  c4 c4 c2 | % 30
  bes,2^\markup { \italic "rit." } bes,2 | % 31
  bes,1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Euph. TC" } { \clef "bass" \time 4/4 \key ees \major \mark \default bes,4\mp bes,4 bes,2 | % 1
  bes,1 | % 2
  c4 c4 c2 | % 3
  c1 | % 4
  bes,2 bes,2 | % 5
  bes,1 | % 6
  bes,4 bes,4 bes,2 | % 7
  bes,1 | % 8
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
  \mark \default bes,4\f bes,4 bes,2 | % 17
  bes,1 | % 18
  bes,4 bes,4 bes,2 | % 19
  bes,1 | % 20
  c4 c4 c2 | % 21
  c1 | % 22
  f,4 f,4 f,2 | % 23
  f,1 | % 24
  \break
  \mark \default bes,2 bes,2 | % 25
  bes,1 | % 26
  c2 c2 | % 27
  c1 | % 28
  c4\> c4 c2 | % 29
  c4 c4 c2 | % 30
  bes,2^\markup { \italic "rit." } bes,2 | % 31
  bes,1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tuba" } { \clef "bass" \time 4/4 \key ees \major \mark \default ees,4\mp ees,4 ees,2 | % 1
  ees,1 | % 2
  aes,4 aes,4 aes,2 | % 3
  aes,1 | % 4
  ees,2 ees,2 | % 5
  ees,1 | % 6
  d,4 d,4 d,2 | % 7
  ees,1 | % 8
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
  \mark \default ees,4\f ees,4 ees,2 | % 17
  ees,1 | % 18
  g,4 g,4 g,2 | % 19
  g,1 | % 20
  ees,4 ees,4 ees,2 | % 21
  aes,1 | % 22
  aes,4 aes,4 aes,2 | % 23
  bes,1 | % 24
  \break
  \mark \default ees,2 ees,2 | % 25
  ees,1 | % 26
  aes,2 aes,2 | % 27
  aes,1 | % 28
  aes,4\> aes,4 aes,2 | % 29
  f,4 f,4 f,2 | % 30
  d,2^\markup { \italic "rit." } d,2 | % 31
  ees,1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bass" } { \clef "bass" \time 4/4 \key ees \major \mark \default ees,4\mp ees,4 ees,2 | % 1
  ees,1 | % 2
  aes,4 aes,4 aes,2 | % 3
  aes,1 | % 4
  ees,2 ees,2 | % 5
  ees,1 | % 6
  d,4 d,4 d,2 | % 7
  ees,1 | % 8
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
  \mark \default ees,4\f ees,4 ees,2 | % 17
  ees,1 | % 18
  g,4 g,4 g,2 | % 19
  g,1 | % 20
  ees,4 ees,4 ees,2 | % 21
  aes,1 | % 22
  aes,4 aes,4 aes,2 | % 23
  bes,1 | % 24
  \break
  \mark \default ees,2 ees,2 | % 25
  ees,1 | % 26
  aes,2 aes,2 | % 27
  aes,1 | % 28
  aes,4\> aes,4 aes,2 | % 29
  f,4 f,4 f,2 | % 30
  d,2^\markup { \italic "rit." } d,2 | % 31
  ees,1\!\mp | % 32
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
\new Staff \with { instrumentName = "Mal." } { \clef "treble" \time 4/4 \key ees \major \mark \default g''4--\mp r4 ees''4-- r4 | % 1
  g'4-- r4 g''4-- r4 | % 2
  aes''4-- r4 f''4-- r4 | % 3
  aes'4-- r4 aes''4-- r4 | % 4
  g''4-- r4 ees''4-- r4 | % 5
  g'4-- r4 g''4-- r4 | % 6
  bes'4-- r4 f''4-- r4 | % 7
  g'4-- r4 g''4-- r4 | % 8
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
  \mark \default g''4--\f r4 ees''4-- r4 | % 17
  g'4-- r4 g''4-- r4 | % 18
  g''4-- r4 d''4-- r4 | % 19
  g'4-- r4 g''4-- r4 | % 20
  g''4-- r4 ees''4-- r4 | % 21
  aes'4-- r4 aes''4-- r4 | % 22
  aes''4-- r4 f''4-- r4 | % 23
  d''4-- r4 bes'4-- r4 | % 24
  \break
  \mark \default g''4-- r4 ees''4-- r4 | % 25
  g'4-- r4 g''4-- r4 | % 26
  aes''4-- r4 f''4-- r4 | % 27
  aes'4-- r4 aes''4-- r4 | % 28
  aes''4--\> r4 ees''4-- r4 | % 29
  aes'4-- r4 aes''4-- r4 | % 30
  bes'4--^\markup { \italic "rit." } r4 f''4-- r4 | % 31
  g'4--\!\mp r4 g''4-- r4 | % 32
 \bar "|." }
\new DrumStaff \with { instrumentName = "S.D." \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table #'((snare default #f 0) (sidestick cross #f 0))) \override Clef.stencil = ##f } \drummode { \time 4/4 \mark \default R1*4/4 | % 1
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
  \mark \default r4 sn4\f r4 sn4 | % 17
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
  r2 sn8\!\mp sn8 sn8 sn8-> | % 32
 \bar "|." }
\new DrumStaff \with { instrumentName = "B.D./Aux" \override StaffSymbol.line-positions = #'(-1 1) drumStyleTable = #(alist->hash-table #'((bassdrum default #f -1) (crashcymbal cross #f 1) (ridecymbal cross #f 1))) \override Clef.stencil = ##f } \drummode { \time 4/4 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default bd2\mp bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2\< bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1\! | % 16
  \break
  \mark \default cymc2->\f r2 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  \break
  \mark \default bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2\> bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2^\markup { \italic "rit." } bd4 bd4 | % 31
  cymc2->\!\mp r2 | % 32
 \bar "|." } >> >> } }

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
  \mark \default f''4 f''4 f''2 | % 9
  ees''2 ees''4 ees''4 | % 10
  ees''4 ees''4 ees''2 | % 11
  d''2 d''4 d''4 | % 12
  d''4\< d''4 d''2 | % 13
  ees''4 ees''4 ees''2 | % 14
  c''4 c''4 c''2 | % 15
  c''1\! | % 16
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
\new Staff \with { instrumentName = "Fl. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default d''4\mp d''4 d''2 | % 1
  ees''2 ees''4 ees''4 | % 2
  c''4 c''4 c''2 | % 3
  c''2 c''4 c''4 | % 4
  d''2 d''2 | % 5
  c''2 c''4 c''4 | % 6
  c''4 c''4 c''2 | % 7
  d''1 | % 8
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
  \mark \default d''4\f d''4 d''2 | % 17
  ees''2 ees''4 ees''4 | % 18
  f''4 f''4 f''2 | % 19
  d''2 d''4 d''4 | % 20
  ees''4 ees''4 ees''2 | % 21
  c''2 c''4 c''4 | % 22
  c''4 c''4 c''2 | % 23
  c''1 | % 24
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
\new Staff \with { instrumentName = "Ob. 1" } { \clef "treble" \time 4/4 \key bes \major \mark \default d''4\mp d''4 d''2 | % 1
  ees''2 ees''4 ees''4 | % 2
  c''4 c''4 c''2 | % 3
  c''2 c''4 c''4 | % 4
  d''2 d''2 | % 5
  c''2 c''4 c''4 | % 6
  c''4 c''4 c''2 | % 7
  d''1 | % 8
  \break
  \mark \default a'4 a'4 a'2 | % 9
  g'2 g'4 g'4 | % 10
  g'4 g'4 g'2 | % 11
  bes'2 bes'4 bes'4 | % 12
  bes'4\< bes'4 bes'2 | % 13
  g'4 g'4 g'2 | % 14
  g'4 g'4 g'2 | % 15
  a'1\! | % 16
  \break
  \mark \default d'4\f d'4 d'2 | % 17
  ees'2 ees'4 ees'4 | % 18
  f'4 f'4 f'2 | % 19
  d'2 d'4 d'4 | % 20
  ees'4 ees'4 ees'2 | % 21
  c'2 c'4 c'4 | % 22
  c'4 c'4 c'2 | % 23
  c'1 | % 24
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
\new Staff \with { instrumentName = "Ob. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default f'4\mp f'4 f'2 | % 1
  g'2 g'4 g'4 | % 2
  g'4 g'4 g'2 | % 3
  a'2 a'4 a'4 | % 4
  bes'2 bes'2 | % 5
  g'2 g'4 g'4 | % 6
  f'4 f'4 f'2 | % 7
  f'1 | % 8
  \break
  \mark \default f'4 f'4 f'2 | % 9
  ees'2 ees'4 ees'4 | % 10
  ees'4 ees'4 ees'2 | % 11
  d'2 d'4 d'4 | % 12
  d'4\< d'4 d'2 | % 13
  ees'4 ees'4 ees'2 | % 14
  c'4 c'4 c'2 | % 15
  c'1\! | % 16
  \break
  \mark \default f'4\f f'4 f'2 | % 17
  g'2 g'4 g'4 | % 18
  f'4 f'4 f'2 | % 19
  bes'2 bes'4 bes'4 | % 20
  g'4 g'4 g'2 | % 21
  f'2 f'4 f'4 | % 22
  g'4 g'4 g'2 | % 23
  a'1 | % 24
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
\new Staff \with { instrumentName = "Bsn. 1" } { \clef "bass" \time 4/4 \key bes \major \mark \default f4\mp f4 f2 | % 1
  g2 g4 g4 | % 2
  g4 g4 g2 | % 3
  a2 a4 a4 | % 4
  bes2 bes2 | % 5
  g2 g4 g4 | % 6
  f4 f4 f2 | % 7
  f1 | % 8
  \break
  \mark \default a4 a4 a2 | % 9
  g2 g4 g4 | % 10
  g4 g4 g2 | % 11
  bes2 bes4 bes4 | % 12
  bes4\< bes4 bes2 | % 13
  g4 g4 g2 | % 14
  g4 g4 g2 | % 15
  a1\! | % 16
  \break
  \mark \default f4\f f4 f2 | % 17
  g2 g4 g4 | % 18
  f4 f4 f2 | % 19
  bes2 bes4 bes4 | % 20
  g4 g4 g2 | % 21
  f2 f4 f4 | % 22
  g4 g4 g2 | % 23
  a1 | % 24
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
\new Staff \with { instrumentName = "Bsn. 2" } { \clef "bass" \time 4/4 \key bes \major \mark \default bes,4\mp bes,4 bes,2 | % 1
  ees,2 ees,4 ees,4 | % 2
  ees,4 ees,4 ees,2 | % 3
  f,2 f,4 f,4 | % 4
  bes,2 bes,2 | % 5
  ees,2 ees,4 ees,4 | % 6
  a,4 a,4 a,2 | % 7
  bes,1 | % 8
  \break
  \mark \default d,4 d,4 d,2 | % 9
  ees,2 ees,4 ees,4 | % 10
  ees,4 ees,4 ees,2 | % 11
  bes,2 bes,4 bes,4 | % 12
  bes,4\< bes,4 bes,2 | % 13
  ees,4 ees,4 ees,2 | % 14
  ees,4 ees,4 ees,2 | % 15
  f,1\! | % 16
  \break
  \mark \default bes,4\f bes,4 bes,2 | % 17
  ees,2 ees,4 ees,4 | % 18
  d,4 d,4 d,2 | % 19
  g,2 g,4 g,4 | % 20
  ees,4 ees,4 ees,2 | % 21
  f,2 f,4 f,4 | % 22
  ees,4 ees,4 ees,2 | % 23
  f,1 | % 24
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
  \mark \default f''4 f''4 f''2 | % 9
  ees''2 ees''4 ees''4 | % 10
  ees''4 ees''4 ees''2 | % 11
  d''2 d''4 d''4 | % 12
  d''4\< d''4 d''2 | % 13
  ees''4 ees''4 ees''2 | % 14
  c''4 c''4 c''2 | % 15
  c''1\! | % 16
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
\new Staff \with { instrumentName = "Cl. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default d''4\mp d''4 d''2 | % 1
  ees''2 ees''4 ees''4 | % 2
  c''4 c''4 c''2 | % 3
  c''2 c''4 c''4 | % 4
  d''2 d''2 | % 5
  c''2 c''4 c''4 | % 6
  c''4 c''4 c''2 | % 7
  d''1 | % 8
  \break
  \mark \default a'4 a'4 a'2 | % 9
  g'2 g'4 g'4 | % 10
  g'4 g'4 g'2 | % 11
  bes'2 bes'4 bes'4 | % 12
  bes'4\< bes'4 bes'2 | % 13
  g'4 g'4 g'2 | % 14
  g'4 g'4 g'2 | % 15
  a'1\! | % 16
  \break
  \mark \default d'4\f d'4 d'2 | % 17
  ees'2 ees'4 ees'4 | % 18
  f'4 f'4 f'2 | % 19
  d'2 d'4 d'4 | % 20
  ees'4 ees'4 ees'2 | % 21
  c'2 c'4 c'4 | % 22
  c'4 c'4 c'2 | % 23
  c'1 | % 24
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
\new Staff \with { instrumentName = "Cl. 3" } { \clef "treble" \time 4/4 \key bes \major \mark \default f4\mp f4 f2 | % 1
  g2 g4 g4 | % 2
  g4 g4 g2 | % 3
  a2 a4 a4 | % 4
  bes2 bes2 | % 5
  g2 g4 g4 | % 6
  f4 f4 f2 | % 7
  f1 | % 8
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
  \mark \default f4\f f4 f2 | % 17
  g2 g4 g4 | % 18
  f4 f4 f2 | % 19
  bes2 bes4 bes4 | % 20
  g4 g4 g2 | % 21
  f2 f4 f4 | % 22
  g4 g4 g2 | % 23
  a1 | % 24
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
\new Staff \with { instrumentName = "B. Cl." } { \clef "bass" \time 4/4 \key bes \major \mark \default f4\mp f4 f2 | % 1
  g2 g4 g4 | % 2
  g4 g4 g2 | % 3
  a2 a4 a4 | % 4
  bes2 bes2 | % 5
  g2 g4 g4 | % 6
  f4 f4 f2 | % 7
  f1 | % 8
  \break
  \mark \default a4 a4 a2 | % 9
  g2 g4 g4 | % 10
  g4 g4 g2 | % 11
  bes2 bes4 bes4 | % 12
  bes4\< bes4 bes2 | % 13
  g4 g4 g2 | % 14
  g4 g4 g2 | % 15
  a1\! | % 16
  \break
  \mark \default f4\f f4 f2 | % 17
  g2 g4 g4 | % 18
  f4 f4 f2 | % 19
  bes2 bes4 bes4 | % 20
  g4 g4 g2 | % 21
  f2 f4 f4 | % 22
  g4 g4 g2 | % 23
  a1 | % 24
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
\new Staff \with { instrumentName = "A. Sx. 1" } { \clef "treble" \time 4/4 \key bes \major \mark \default d'4\mp d'4 d'2 | % 1
  ees'2 ees'4 ees'4 | % 2
  c'4 c'4 c'2 | % 3
  c'2 c'4 c'4 | % 4
  d'2 d'2 | % 5
  c'2 c'4 c'4 | % 6
  c'4 c'4 c'2 | % 7
  d'1 | % 8
  \break
  \mark \default a'4 a'4 a'2 | % 9
  g'2 g'4 g'4 | % 10
  g'4 g'4 g'2 | % 11
  bes'2 bes'4 bes'4 | % 12
  bes'4\< bes'4 bes'2 | % 13
  g'4 g'4 g'2 | % 14
  g'4 g'4 g'2 | % 15
  a'1\! | % 16
  \break
  \mark \default d'4\f d'4 d'2 | % 17
  ees'2 ees'4 ees'4 | % 18
  f'4 f'4 f'2 | % 19
  d'2 d'4 d'4 | % 20
  ees'4 ees'4 ees'2 | % 21
  c'2 c'4 c'4 | % 22
  c'4 c'4 c'2 | % 23
  c'1 | % 24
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
\new Staff \with { instrumentName = "A. Sx. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default f'4\mp f'4 f'2 | % 1
  g'2 g'4 g'4 | % 2
  g'4 g'4 g'2 | % 3
  a'2 a'4 a'4 | % 4
  bes'2 bes'2 | % 5
  g'2 g'4 g'4 | % 6
  f'4 f'4 f'2 | % 7
  f'1 | % 8
  \break
  \mark \default f'4 f'4 f'2 | % 9
  ees'2 ees'4 ees'4 | % 10
  ees'4 ees'4 ees'2 | % 11
  d'2 d'4 d'4 | % 12
  d'4\< d'4 d'2 | % 13
  ees'4 ees'4 ees'2 | % 14
  c'4 c'4 c'2 | % 15
  c'1\! | % 16
  \break
  \mark \default f'4\f f'4 f'2 | % 17
  g'2 g'4 g'4 | % 18
  f'4 f'4 f'2 | % 19
  bes'2 bes'4 bes'4 | % 20
  g'4 g'4 g'2 | % 21
  f'2 f'4 f'4 | % 22
  g'4 g'4 g'2 | % 23
  a'1 | % 24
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
\new Staff \with { instrumentName = "T. Sx." } { \clef "treble_8" \time 4/4 \key bes \major \mark \default f4\mp f4 f2 | % 1
  g2 g4 g4 | % 2
  g4 g4 g2 | % 3
  a2 a4 a4 | % 4
  bes2 bes2 | % 5
  g2 g4 g4 | % 6
  f4 f4 f2 | % 7
  f1 | % 8
  \break
  \mark \default a4 a4 a2 | % 9
  g2 g4 g4 | % 10
  g4 g4 g2 | % 11
  bes2 bes4 bes4 | % 12
  bes4\< bes4 bes2 | % 13
  g4 g4 g2 | % 14
  g4 g4 g2 | % 15
  a1\! | % 16
  \break
  \mark \default f4\f f4 f2 | % 17
  g2 g4 g4 | % 18
  f4 f4 f2 | % 19
  bes2 bes4 bes4 | % 20
  g4 g4 g2 | % 21
  f2 f4 f4 | % 22
  g4 g4 g2 | % 23
  a1 | % 24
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
\new Staff \with { instrumentName = "B. Sx." } { \clef "bass" \time 4/4 \key bes \major \mark \default bes,4\mp bes,4 bes,2 | % 1
  ees,2 ees,4 ees,4 | % 2
  ees,4 ees,4 ees,2 | % 3
  f,2 f,4 f,4 | % 4
  bes,2 bes,2 | % 5
  ees,2 ees,4 ees,4 | % 6
  a,4 a,4 a,2 | % 7
  bes,1 | % 8
  \break
  \mark \default d,4 d,4 d,2 | % 9
  ees,2 ees,4 ees,4 | % 10
  ees,4 ees,4 ees,2 | % 11
  bes,2 bes,4 bes,4 | % 12
  bes,4\< bes,4 bes,2 | % 13
  ees,4 ees,4 ees,2 | % 14
  ees,4 ees,4 ees,2 | % 15
  f,1\! | % 16
  \break
  \mark \default bes,4\f bes,4 bes,2 | % 17
  ees,2 ees,4 ees,4 | % 18
  d,4 d,4 d,2 | % 19
  g,2 g,4 g,4 | % 20
  ees,4 ees,4 ees,2 | % 21
  f,2 f,4 f,4 | % 22
  ees,4 ees,4 ees,2 | % 23
  f,1 | % 24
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
  \mark \default f'4 f'4 f'2 | % 9
  ees'2 ees'4 ees'4 | % 10
  ees'4 ees'4 ees'2 | % 11
  d'2 d'4 d'4 | % 12
  d'4\< d'4 d'2 | % 13
  ees'4 ees'4 ees'2 | % 14
  c'4 c'4 c'2 | % 15
  c'1\! | % 16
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
\new Staff \with { instrumentName = "Tpt. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default d''4\mp d''4 d''2 | % 1
  ees''2 ees''4 ees''4 | % 2
  c''4 c''4 c''2 | % 3
  c''2 c''4 c''4 | % 4
  d''2 d''2 | % 5
  c''2 c''4 c''4 | % 6
  c''4 c''4 c''2 | % 7
  d''1 | % 8
  \break
  \mark \default a'4 a'4 a'2 | % 9
  g'2 g'4 g'4 | % 10
  g'4 g'4 g'2 | % 11
  bes'2 bes'4 bes'4 | % 12
  bes'4\< bes'4 bes'2 | % 13
  g'4 g'4 g'2 | % 14
  g'4 g'4 g'2 | % 15
  a'1\! | % 16
  \break
  \mark \default d'4\f d'4 d'2 | % 17
  ees'2 ees'4 ees'4 | % 18
  f'4 f'4 f'2 | % 19
  d'2 d'4 d'4 | % 20
  ees'4 ees'4 ees'2 | % 21
  c'2 c'4 c'4 | % 22
  c'4 c'4 c'2 | % 23
  c'1 | % 24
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
\new Staff \with { instrumentName = "Tpt. 3" } { \clef "treble" \time 4/4 \key bes \major \mark \default f'4\mp f'4 f'2 | % 1
  g'2 g'4 g'4 | % 2
  g'4 g'4 g'2 | % 3
  a'2 a'4 a'4 | % 4
  bes'2 bes'2 | % 5
  g'2 g'4 g'4 | % 6
  f'4 f'4 f'2 | % 7
  f'1 | % 8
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
  \mark \default f'4\f f'4 f'2 | % 17
  g'2 g'4 g'4 | % 18
  f'4 f'4 f'2 | % 19
  bes'2 bes'4 bes'4 | % 20
  g'4 g'4 g'2 | % 21
  f'2 f'4 f'4 | % 22
  g'4 g'4 g'2 | % 23
  a'1 | % 24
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
\new Staff \with { instrumentName = "Hn. 1" } { \clef "treble" \time 4/4 \key bes \major \mark \default d'4\mp d'4 d'2 | % 1
  ees'2 ees'4 ees'4 | % 2
  c'4 c'4 c'2 | % 3
  c'2 c'4 c'4 | % 4
  d'2 d'2 | % 5
  c'2 c'4 c'4 | % 6
  c'4 c'4 c'2 | % 7
  d'1 | % 8
  \break
  \mark \default a4 a4 a2 | % 9
  g2 g4 g4 | % 10
  g4 g4 g2 | % 11
  bes2 bes4 bes4 | % 12
  bes4\< bes4 bes2 | % 13
  g4 g4 g2 | % 14
  g4 g4 g2 | % 15
  a1\! | % 16
  \break
  \mark \default d'4\f d'4 d'2 | % 17
  ees'2 ees'4 ees'4 | % 18
  f'4 f'4 f'2 | % 19
  d'2 d'4 d'4 | % 20
  ees'4 ees'4 ees'2 | % 21
  c'2 c'4 c'4 | % 22
  c'4 c'4 c'2 | % 23
  c'1 | % 24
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
\new Staff \with { instrumentName = "Hn. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default f4\mp f4 f2 | % 1
  g2 g4 g4 | % 2
  g4 g4 g2 | % 3
  a2 a4 a4 | % 4
  bes2 bes2 | % 5
  g2 g4 g4 | % 6
  f4 f4 f2 | % 7
  f1 | % 8
  \break
  \mark \default f'4 f'4 f'2 | % 9
  ees'2 ees'4 ees'4 | % 10
  ees'4 ees'4 ees'2 | % 11
  d'2 d'4 d'4 | % 12
  d'4\< d'4 d'2 | % 13
  ees'4 ees'4 ees'2 | % 14
  c'4 c'4 c'2 | % 15
  c'1\! | % 16
  \break
  \mark \default f4\f f4 f2 | % 17
  g2 g4 g4 | % 18
  f4 f4 f2 | % 19
  bes2 bes4 bes4 | % 20
  g4 g4 g2 | % 21
  f2 f4 f4 | % 22
  g4 g4 g2 | % 23
  a1 | % 24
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
\new Staff \with { instrumentName = "Tbn. 1" } { \clef "bass" \time 4/4 \key bes \major \mark \default d4\mp d4 d2 | % 1
  ees2 ees4 ees4 | % 2
  c4 c4 c2 | % 3
  c2 c4 c4 | % 4
  d2 d2 | % 5
  c2 c4 c4 | % 6
  c4 c4 c2 | % 7
  d1 | % 8
  \break
  \mark \default f4 f4 f2 | % 9
  ees2 ees4 ees4 | % 10
  ees4 ees4 ees2 | % 11
  d2 d4 d4 | % 12
  d4\< d4 d2 | % 13
  ees4 ees4 ees2 | % 14
  c4 c4 c2 | % 15
  c1\! | % 16
  \break
  \mark \default d4\f d4 d2 | % 17
  ees2 ees4 ees4 | % 18
  f4 f4 f2 | % 19
  d2 d4 d4 | % 20
  ees4 ees4 ees2 | % 21
  c2 c4 c4 | % 22
  c4 c4 c2 | % 23
  c1 | % 24
  \break
  \mark \default d2 d2 | % 25
  d1 | % 26
  c2 c2 | % 27
  c1 | % 28
  d4\> d4 d2 | % 29
  c4 c4 c2 | % 30
  c2^\markup { \italic "rit." } c2 | % 31
  d1\!\mp | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 2" } { \clef "bass" \time 4/4 \key bes \major \mark \default f4\mp f4 f2 | % 1
  g2 g4 g4 | % 2
  g4 g4 g2 | % 3
  a2 a4 a4 | % 4
  bes2 bes2 | % 5
  g2 g4 g4 | % 6
  f4 f4 f2 | % 7
  f1 | % 8
  \break
  \mark \default a4 a4 a2 | % 9
  g2 g4 g4 | % 10
  g4 g4 g2 | % 11
  bes2 bes4 bes4 | % 12
  bes4\< bes4 bes2 | % 13
  g4 g4 g2 | % 14
  g4 g4 g2 | % 15
  a1\! | % 16
  \break
  \mark \default f4\f f4 f2 | % 17
  g2 g4 g4 | % 18
  f4 f4 f2 | % 19
  bes2 bes4 bes4 | % 20
  g4 g4 g2 | % 21
  f2 f4 f4 | % 22
  g4 g4 g2 | % 23
  a1 | % 24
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
\new Staff \with { instrumentName = "Tbn. 3" } { \clef "bass" \time 4/4 \key bes \major \mark \default bes4\mp bes4 bes2 | % 1
  ees2 ees4 ees4 | % 2
  ees4 ees4 ees2 | % 3
  f2 f4 f4 | % 4
  bes2 bes2 | % 5
  ees2 ees4 ees4 | % 6
  a4 a4 a2 | % 7
  bes1 | % 8
  \break
  \mark \default d4 d4 d2 | % 9
  ees2 ees4 ees4 | % 10
  ees4 ees4 ees2 | % 11
  bes2 bes4 bes4 | % 12
  bes4\< bes4 bes2 | % 13
  ees4 ees4 ees2 | % 14
  ees4 ees4 ees2 | % 15
  f1\! | % 16
  \break
  \mark \default bes4\f bes4 bes2 | % 17
  ees2 ees4 ees4 | % 18
  d4 d4 d2 | % 19
  g2 g4 g4 | % 20
  ees4 ees4 ees2 | % 21
  f2 f4 f4 | % 22
  ees4 ees4 ees2 | % 23
  f1 | % 24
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
\new Staff \with { instrumentName = "Euph." } { \clef "bass" \time 4/4 \key bes \major \mark \default f4\mp f4 f2 | % 1
  g2 g4 g4 | % 2
  g4 g4 g2 | % 3
  a2 a4 a4 | % 4
  bes2 bes2 | % 5
  g2 g4 g4 | % 6
  f4 f4 f2 | % 7
  f1 | % 8
  \break
  \mark \default a4 a4 a2 | % 9
  g2 g4 g4 | % 10
  g4 g4 g2 | % 11
  bes2 bes4 bes4 | % 12
  bes4\< bes4 bes2 | % 13
  g4 g4 g2 | % 14
  g4 g4 g2 | % 15
  a1\! | % 16
  \break
  \mark \default f4\f f4 f2 | % 17
  g2 g4 g4 | % 18
  f4 f4 f2 | % 19
  bes2 bes4 bes4 | % 20
  g4 g4 g2 | % 21
  f2 f4 f4 | % 22
  g4 g4 g2 | % 23
  a1 | % 24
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
\new Staff \with { instrumentName = "Euph. TC" } { \clef "bass" \time 4/4 \key bes \major \mark \default f4\mp f4 f2 | % 1
  g2 g4 g4 | % 2
  g4 g4 g2 | % 3
  a2 a4 a4 | % 4
  bes2 bes2 | % 5
  g2 g4 g4 | % 6
  f4 f4 f2 | % 7
  f1 | % 8
  \break
  \mark \default a4 a4 a2 | % 9
  g2 g4 g4 | % 10
  g4 g4 g2 | % 11
  bes2 bes4 bes4 | % 12
  bes4\< bes4 bes2 | % 13
  g4 g4 g2 | % 14
  g4 g4 g2 | % 15
  a1\! | % 16
  \break
  \mark \default f4\f f4 f2 | % 17
  g2 g4 g4 | % 18
  f4 f4 f2 | % 19
  bes2 bes4 bes4 | % 20
  g4 g4 g2 | % 21
  f2 f4 f4 | % 22
  g4 g4 g2 | % 23
  a1 | % 24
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
\new Staff \with { instrumentName = "Tuba" } { \clef "bass" \time 4/4 \key bes \major \mark \default bes,4\mp bes,4 bes,2 | % 1
  ees,2 ees,4 ees,4 | % 2
  ees,4 ees,4 ees,2 | % 3
  f,2 f,4 f,4 | % 4
  bes,2 bes,2 | % 5
  ees,2 ees,4 ees,4 | % 6
  a,4 a,4 a,2 | % 7
  bes,1 | % 8
  \break
  \mark \default d,4 d,4 d,2 | % 9
  ees,2 ees,4 ees,4 | % 10
  ees,4 ees,4 ees,2 | % 11
  bes,2 bes,4 bes,4 | % 12
  bes,4\< bes,4 bes,2 | % 13
  ees,4 ees,4 ees,2 | % 14
  ees,4 ees,4 ees,2 | % 15
  f,1\! | % 16
  \break
  \mark \default bes,4\f bes,4 bes,2 | % 17
  ees,2 ees,4 ees,4 | % 18
  d,4 d,4 d,2 | % 19
  g,2 g,4 g,4 | % 20
  ees,4 ees,4 ees,2 | % 21
  f,2 f,4 f,4 | % 22
  ees,4 ees,4 ees,2 | % 23
  f,1 | % 24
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
\new Staff \with { instrumentName = "Bass" } { \clef "bass" \time 4/4 \key bes \major \mark \default bes,4\mp bes,4 bes,2 | % 1
  ees,2 ees,4 ees,4 | % 2
  ees,4 ees,4 ees,2 | % 3
  f,2 f,4 f,4 | % 4
  bes,2 bes,2 | % 5
  ees,2 ees,4 ees,4 | % 6
  a,4 a,4 a,2 | % 7
  bes,1 | % 8
  \break
  \mark \default d,4 d,4 d,2 | % 9
  ees,2 ees,4 ees,4 | % 10
  ees,4 ees,4 ees,2 | % 11
  bes,2 bes,4 bes,4 | % 12
  bes,4\< bes,4 bes,2 | % 13
  ees,4 ees,4 ees,2 | % 14
  ees,4 ees,4 ees,2 | % 15
  f,1\! | % 16
  \break
  \mark \default bes,4\f bes,4 bes,2 | % 17
  ees,2 ees,4 ees,4 | % 18
  d,4 d,4 d,2 | % 19
  g,2 g,4 g,4 | % 20
  ees,4 ees,4 ees,2 | % 21
  f,2 f,4 f,4 | % 22
  ees,4 ees,4 ees,2 | % 23
  f,1 | % 24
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
\new Staff \with { instrumentName = "Mal." } { \clef "treble" \time 4/4 \key bes \major \mark \default bes'4--\mp r4 f''4-- r4 | % 1
  g'4-- r4 g''4-- r4 | % 2
  g''4-- r4 ees''4-- r4 | % 3
  a'4-- r4 a''4-- r4 | % 4
  bes'4-- r4 f''4-- r4 | % 5
  g'4-- r4 g''4-- r4 | % 6
  a''4-- r4 f''4-- r4 | % 7
  d''4-- r4 bes'4-- r4 | % 8
  \break
  \mark \default a''4-- r4 f''4-- r4 | % 9
  g'4-- r4 g''4-- r4 | % 10
  g''4-- r4 ees''4-- r4 | % 11
  d''4-- r4 bes'4-- r4 | % 12
  bes'4--\< r4 f''4-- r4 | % 13
  g'4-- r4 g''4-- r4 | % 14
  g''4-- r4 ees''4-- r4 | % 15
  a'4--\! r4 a''4-- r4 | % 16
  \break
  \mark \default bes'4--\f r4 f''4-- r4 | % 17
  g'4-- r4 g''4-- r4 | % 18
  a''4-- r4 f''4-- r4 | % 19
  g'4-- r4 g''4-- r4 | % 20
  g''4-- r4 ees''4-- r4 | % 21
  a'4-- r4 a''4-- r4 | % 22
  g''4-- r4 ees''4-- r4 | % 23
  a'4-- r4 a''4-- r4 | % 24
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
\new DrumStaff \with { instrumentName = "S.D." \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table #'((snare default #f 0) (sidestick cross #f 0))) \override Clef.stencil = ##f } \drummode { \time 4/4 \mark \default R1*4/4 | % 1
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
  \mark \default r4 sn4\f r4 sn4 | % 17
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
  r2 sn8\!\mp sn8 sn8 sn8-> | % 32
 \bar "|." }
\new DrumStaff \with { instrumentName = "B.D./Aux" \override StaffSymbol.line-positions = #'(-1 1) drumStyleTable = #(alist->hash-table #'((bassdrum default #f -1) (crashcymbal cross #f 1) (ridecymbal cross #f 1))) \override Clef.stencil = ##f } \drummode { \time 4/4 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default bd2\mp bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2\< bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1\! | % 16
  \break
  \mark \default cymc2->\f r2 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  \break
  \mark \default bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2\> bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2^\markup { \italic "rit." } bd4 bd4 | % 31
  cymc2->\!\mp r2 | % 32
 \bar "|." } >> >> } }

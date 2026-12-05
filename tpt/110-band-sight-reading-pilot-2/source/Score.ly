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
 \score { \header { piece = "No. 1" opus = "Breathe together and keep every long note full and connected, with a steady half-note pulse. Listen across the band so the chords balance." } << \new StaffGroup << \new Staff \with { instrumentName = "Fl. 1" } { \clef "treble" \time 4/4 \key bes \major \tempo "Andante" 4 = 72 \mark \default f'4\mp f'4 bes'2 | % 1
  g'4 g'4 bes'2 | % 2
  c''2 a'2 | % 3
  c''4 bes'4 a'2 | % 4
  f'4 f'4 bes'2 | % 5
  bes'4 bes'4 d''2 | % 6
  ees''4 d''4 c''4 a'4 | % 7
  bes'1 | % 8
  \break
  \mark \default f'4\mf f'4 bes'4 d''4 | % 9
  g'4 g'4 bes'4 ees''4 | % 10
  c''2 a'4 c''4 | % 11
  c''4 bes'4 a'2 | % 12
  f'4 f'4 bes'4 d''4 | % 13
  bes'4 bes'4 d''4 ees''4 | % 14
  ees''4 d''4 c''4 a'4 | % 15
  d''1 | % 16
  \break
  \key g \minor \mark \default d''4\p^\markup { \italic "dolce" } d''4 d''2 | % 17
  ees''4 ees''4 ees''4 ees''4 | % 18
  c''2 c''2 | % 19
  d''4 d''4 d''2 | % 20
  d''4\< d''4 d''2 | % 21
  d''2 d''2 | % 22
  c''4 c''4 c''2 | % 23
  c''1\! | % 24
  \break
  \key bes \major \mark \default f'4\f f'4 bes'4 d''4 | % 25
  g'4 g'4 bes'4 ees''4 | % 26
  c''2 a'4 c''4 | % 27
  c''4 bes'4 a'2 | % 28
  d''2 bes'4 d''4 | % 29
  ees''2 bes'2 | % 30
  ees''4^\markup { \italic "rit." } d''4 c''4 a'4 | % 31
  bes'1\mf | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Fl. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default d''4\mp d''4 d''2 | % 1
  ees''4 ees''4 ees''2 | % 2
  ees''2 c''2 | % 3
  a'4 a'4 a'2 | % 4
  d''4 d''4 d''2 | % 5
  d''4 d''4 d''2 | % 6
  c''4 c''4 c''4 c''4 | % 7
  d''1 | % 8
  \break
  \mark \default d''4\mf d''4 d''4 d''4 | % 9
  ees''4 ees''4 ees''4 ees''4 | % 10
  ees''2 c''4 c''4 | % 11
  a'4 a'4 a'2 | % 12
  d''4 d''4 d''4 d''4 | % 13
  d''4 d''4 d''4 d''4 | % 14
  c''4 c''4 a'4 a'4 | % 15
  bes'1 | % 16
  \break
  \key g \minor \mark \default d'4\p^\markup { \italic "dolce" } g'4 bes'2 | % 17
  bes'4 a'4 g'4 bes'4 | % 18
  c''2 g'2 | % 19
  a'4 fis'4 d'2 | % 20
  d'4\< g'4 bes'2 | % 21
  bes'2 d''2 | % 22
  c''4 ees''4 c''2 | % 23
  a'1\! | % 24
  \break
  \key bes \major \mark \default d''4\f d''4 d''4 d''4 | % 25
  ees''4 ees''4 ees''4 ees''4 | % 26
  ees''2 c''4 c''4 | % 27
  a'4 a'4 a'2 | % 28
  bes'2 bes'4 bes'4 | % 29
  bes'2 bes'2 | % 30
  c''4^\markup { \italic "rit." } c''4 c''4 c''4 | % 31
  d''1\mf | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Ob. 1" } { \clef "treble" \time 4/4 \key bes \major \mark \default f'4\mp f'4 bes'2 | % 1
  g'4 g'4 bes'2 | % 2
  c''2 a'2 | % 3
  c''4 bes'4 a'2 | % 4
  f'4 f'4 bes'2 | % 5
  bes'4 bes'4 d''2 | % 6
  ees''4 d''4 c''4 a'4 | % 7
  bes'1 | % 8
  \break
  \mark \default f'4\mf f'4 bes'4 d''4 | % 9
  g'4 g'4 bes'4 ees''4 | % 10
  c''2 a'4 c''4 | % 11
  c''4 bes'4 a'2 | % 12
  f'4 f'4 bes'4 d''4 | % 13
  bes'4 bes'4 d''4 ees''4 | % 14
  ees''4 d''4 c''4 a'4 | % 15
  d''1 | % 16
  \break
  \key g \minor \mark \default d''4\p^\markup { \italic "dolce" } d''4 d''2 | % 17
  ees''4 ees''4 ees''4 ees''4 | % 18
  c''2 c''2 | % 19
  d''4 d''4 d''2 | % 20
  d''4\< d''4 d''2 | % 21
  d''2 d''2 | % 22
  c''4 c''4 c''2 | % 23
  c''1\! | % 24
  \break
  \key bes \major \mark \default f'4\f f'4 bes'4 d''4 | % 25
  g'4 g'4 bes'4 ees''4 | % 26
  c''2 a'4 c''4 | % 27
  c''4 bes'4 a'2 | % 28
  d''2 bes'4 d''4 | % 29
  ees''2 bes'2 | % 30
  ees''4^\markup { \italic "rit." } d''4 c''4 a'4 | % 31
  bes'1\mf | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Ob. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default d''4\mp d''4 d''2 | % 1
  ees''4 ees''4 ees''2 | % 2
  ees''2 c''2 | % 3
  a'4 a'4 a'2 | % 4
  d''4 d''4 d''2 | % 5
  d''4 d''4 d''2 | % 6
  c''4 c''4 c''4 c''4 | % 7
  d''1 | % 8
  \break
  \mark \default d''4\mf d''4 d''4 d''4 | % 9
  ees''4 ees''4 ees''4 ees''4 | % 10
  ees''2 c''4 c''4 | % 11
  a'4 a'4 a'2 | % 12
  d''4 d''4 d''4 d''4 | % 13
  d''4 d''4 d''4 d''4 | % 14
  c''4 c''4 a'4 a'4 | % 15
  bes'1 | % 16
  \break
  \key g \minor \mark \default d'4\p^\markup { \italic "dolce" } g'4 bes'2 | % 17
  bes'4 a'4 g'4 bes'4 | % 18
  c''2 g'2 | % 19
  a'4 fis'4 d'2 | % 20
  d'4\< g'4 bes'2 | % 21
  bes'2 d''2 | % 22
  c''4 ees''4 c''2 | % 23
  a'1\! | % 24
  \break
  \key bes \major \mark \default d''4\f d''4 d''4 d''4 | % 25
  ees''4 ees''4 ees''4 ees''4 | % 26
  ees''2 c''4 c''4 | % 27
  a'4 a'4 a'2 | % 28
  bes'2 bes'4 bes'4 | % 29
  bes'2 bes'2 | % 30
  c''4^\markup { \italic "rit." } c''4 c''4 c''4 | % 31
  d''1\mf | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bsn. 1" } { \clef "bass" \time 4/4 \key bes \major \mark \default bes4\mp bes4 bes2 | % 1
  g4 g4 g2 | % 2
  g2 f2 | % 3
  f4 f4 f2 | % 4
  f4 f4 f2 | % 5
  g4 g4 g2 | % 6
  g4 g4 a4 a4 | % 7
  bes1 | % 8
  \break
  \mark \default bes4\mf bes4 bes4 bes4 | % 9
  g4 g4 g4 g4 | % 10
  g2 f4 f4 | % 11
  f4 f4 f2 | % 12
  f4 f4 f4 f4 | % 13
  g4 g4 g4 g4 | % 14
  g4 g4 f4 f4 | % 15
  f1 | % 16
  \break
  \key g \minor \mark \default bes4\p^\markup { \italic "dolce" } bes4 bes2 | % 17
  g4 g4 g4 g4 | % 18
  g2 g2 | % 19
  fis4 fis4 fis2 | % 20
  bes4\< bes4 bes2 | % 21
  bes2 bes2 | % 22
  g4 g4 g2 | % 23
  f1\! | % 24
  \break
  \key bes \major \mark \default bes4\f bes4 bes4 bes4 | % 25
  g4 g4 g4 g4 | % 26
  g2 f4 f4 | % 27
  f4 f4 f2 | % 28
  f2 f4 f4 | % 29
  g2 g2 | % 30
  g4^\markup { \italic "rit." } g4 a4 a4 | % 31
  bes1\mf | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bsn. 2" } { \clef "bass" \time 4/4 \key bes \major \mark \default bes,4\mp bes,4 bes,2 | % 1
  ees,4 ees,4 ees,2 | % 2
  ees,2 f,2 | % 3
  f,4 f,4 f,2 | % 4
  bes,4 bes,4 bes,2 | % 5
  g,4 g,4 g,2 | % 6
  ees,4 ees,4 f,4 f,4 | % 7
  bes,1 | % 8
  \break
  \mark \default bes,4\mf bes,4 bes,4 bes,4 | % 9
  ees,4 ees,4 ees,4 ees,4 | % 10
  ees,2 f,4 f,4 | % 11
  f,4 f,4 f,2 | % 12
  bes,4 bes,4 bes,4 bes,4 | % 13
  g,4 g,4 g,4 g,4 | % 14
  ees,4 ees,4 f,4 f,4 | % 15
  bes,1 | % 16
  \break
  \key g \minor \mark \default g,4\p^\markup { \italic "dolce" } g,4 g,2 | % 17
  ees,4 ees,4 ees,4 ees,4 | % 18
  ees,2 ees,2 | % 19
  d,4 d,4 d,2 | % 20
  g,4\< g,4 g,2 | % 21
  bes,2 bes,2 | % 22
  ees,4 ees,4 ees,2 | % 23
  f,1\! | % 24
  \break
  \key bes \major \mark \default bes,4\f bes,4 bes,4 bes,4 | % 25
  ees,4 ees,4 ees,4 ees,4 | % 26
  ees,2 f,4 f,4 | % 27
  f,4 f,4 f,2 | % 28
  bes,2 bes,4 bes,4 | % 29
  ees,2 ees,2 | % 30
  ees,4^\markup { \italic "rit." } ees,4 f,4 f,4 | % 31
  bes,1\mf | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 1" } { \clef "treble" \time 4/4 \key bes \major \mark \default f'4\mp f'4 bes'2 | % 1
  g'4 g'4 bes'2 | % 2
  c''2 a'2 | % 3
  c''4 bes'4 a'2 | % 4
  f'4 f'4 bes'2 | % 5
  bes'4 bes'4 d''2 | % 6
  ees''4 d''4 c''4 a'4 | % 7
  bes'1 | % 8
  \break
  \mark \default f'4\mf f'4 bes'4 d''4 | % 9
  g'4 g'4 bes'4 ees''4 | % 10
  c''2 a'4 c''4 | % 11
  c''4 bes'4 a'2 | % 12
  f'4 f'4 bes'4 d''4 | % 13
  bes'4 bes'4 d''4 ees''4 | % 14
  ees''4 d''4 c''4 a'4 | % 15
  d''1 | % 16
  \break
  \key g \minor \mark \default d''4\p^\markup { \italic "dolce" } d''4 d''2 | % 17
  ees''4 ees''4 ees''4 ees''4 | % 18
  c''2 c''2 | % 19
  d''4 d''4 d''2 | % 20
  d''4\< d''4 d''2 | % 21
  d''2 d''2 | % 22
  c''4 c''4 c''2 | % 23
  c''1\! | % 24
  \break
  \key bes \major \mark \default f'4\f f'4 bes'4 d''4 | % 25
  g'4 g'4 bes'4 ees''4 | % 26
  c''2 a'4 c''4 | % 27
  c''4 bes'4 a'2 | % 28
  d''2 bes'4 d''4 | % 29
  ees''2 bes'2 | % 30
  ees''4^\markup { \italic "rit." } d''4 c''4 a'4 | % 31
  bes'1\mf | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default d''4\mp d''4 d''2 | % 1
  ees''4 ees''4 ees''2 | % 2
  ees''2 c''2 | % 3
  a'4 a'4 a'2 | % 4
  d''4 d''4 d''2 | % 5
  d''4 d''4 d''2 | % 6
  c''4 c''4 c''4 c''4 | % 7
  d''1 | % 8
  \break
  \mark \default d''4\mf d''4 d''4 d''4 | % 9
  ees''4 ees''4 ees''4 ees''4 | % 10
  ees''2 c''4 c''4 | % 11
  a'4 a'4 a'2 | % 12
  d''4 d''4 d''4 d''4 | % 13
  d''4 d''4 d''4 d''4 | % 14
  c''4 c''4 a'4 a'4 | % 15
  bes'1 | % 16
  \break
  \key g \minor \mark \default bes'4\p^\markup { \italic "dolce" } bes'4 bes'2 | % 17
  g'4 g'4 g'4 g'4 | % 18
  g'2 g'2 | % 19
  fis'4 fis'4 fis'2 | % 20
  bes'4\< bes'4 bes'2 | % 21
  bes'2 bes'2 | % 22
  g'4 g'4 g'2 | % 23
  f'1\! | % 24
  \break
  \key bes \major \mark \default d''4\f d''4 d''4 d''4 | % 25
  ees''4 ees''4 ees''4 ees''4 | % 26
  ees''2 c''4 c''4 | % 27
  a'4 a'4 a'2 | % 28
  bes'2 bes'4 bes'4 | % 29
  bes'2 bes'2 | % 30
  c''4^\markup { \italic "rit." } c''4 c''4 c''4 | % 31
  d''1\mf | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 3" } { \clef "treble" \time 4/4 \key bes \major \mark \default bes4\mp bes4 bes2 | % 1
  g4 g4 g2 | % 2
  g2 f2 | % 3
  f4 f4 f2 | % 4
  f4 f4 f2 | % 5
  g4 g4 g2 | % 6
  g4 g4 a4 a4 | % 7
  bes1 | % 8
  \break
  \mark \default bes4\mf bes4 bes4 bes4 | % 9
  g4 g4 g4 g4 | % 10
  g2 f4 f4 | % 11
  f4 f4 f2 | % 12
  f4 f4 f4 f4 | % 13
  g4 g4 g4 g4 | % 14
  g4 g4 f4 f4 | % 15
  f1 | % 16
  \break
  \key g \minor \mark \default d4\p^\markup { \italic "dolce" } g4 bes2 | % 17
  bes4 a4 g4 bes4 | % 18
  c'2 g2 | % 19
  a4 fis4 d2 | % 20
  d4\< g4 bes2 | % 21
  bes2 d'2 | % 22
  c'4 ees'4 c'2 | % 23
  a1\! | % 24
  \break
  \key bes \major \mark \default bes4\f bes4 bes4 bes4 | % 25
  g4 g4 g4 g4 | % 26
  g2 f4 f4 | % 27
  f4 f4 f2 | % 28
  f2 f4 f4 | % 29
  g2 g2 | % 30
  g4^\markup { \italic "rit." } g4 a4 a4 | % 31
  bes1\mf | % 32
 \bar "|." }
\new Staff \with { instrumentName = "B. Cl." } { \clef "bass" \time 4/4 \key bes \major \mark \default bes4\mp bes4 bes2 | % 1
  g4 g4 g2 | % 2
  g2 f2 | % 3
  f4 f4 f2 | % 4
  f4 f4 f2 | % 5
  g4 g4 g2 | % 6
  g4 g4 a4 a4 | % 7
  bes1 | % 8
  \break
  \mark \default bes4\mf bes4 bes4 bes4 | % 9
  g4 g4 g4 g4 | % 10
  g2 f4 f4 | % 11
  f4 f4 f2 | % 12
  f4 f4 f4 f4 | % 13
  g4 g4 g4 g4 | % 14
  g4 g4 f4 f4 | % 15
  f1 | % 16
  \break
  \key g \minor \mark \default bes4\p^\markup { \italic "dolce" } bes4 bes2 | % 17
  g4 g4 g4 g4 | % 18
  g2 g2 | % 19
  fis4 fis4 fis2 | % 20
  bes4\< bes4 bes2 | % 21
  bes2 bes2 | % 22
  g4 g4 g2 | % 23
  f1\! | % 24
  \break
  \key bes \major \mark \default bes4\f bes4 bes4 bes4 | % 25
  g4 g4 g4 g4 | % 26
  g2 f4 f4 | % 27
  f4 f4 f2 | % 28
  f2 f4 f4 | % 29
  g2 g2 | % 30
  g4^\markup { \italic "rit." } g4 a4 a4 | % 31
  bes1\mf | % 32
 \bar "|." }
\new Staff \with { instrumentName = "A. Sx. 1" } { \clef "treble" \time 4/4 \key bes \major \mark \default d'4\mp d'4 d'2 | % 1
  ees'4 ees'4 ees'2 | % 2
  ees'2 c'2 | % 3
  a4 a4 a2 | % 4
  d'4 d'4 d'2 | % 5
  d'4 d'4 d'2 | % 6
  c'4 c'4 c'4 c'4 | % 7
  d'1 | % 8
  \break
  \mark \default d'4\mf d'4 d'4 d'4 | % 9
  ees'4 ees'4 ees'4 ees'4 | % 10
  ees'2 c'4 c'4 | % 11
  a4 a4 a2 | % 12
  d'4 d'4 d'4 d'4 | % 13
  d'4 d'4 d'4 d'4 | % 14
  c'4 c'4 a4 a4 | % 15
  bes1 | % 16
  \break
  \key g \minor \mark \default bes'4\p^\markup { \italic "dolce" } bes'4 bes'2 | % 17
  g'4 g'4 g'4 g'4 | % 18
  g'2 g'2 | % 19
  fis'4 fis'4 fis'2 | % 20
  bes'4\< bes'4 bes'2 | % 21
  bes'2 bes'2 | % 22
  g'4 g'4 g'2 | % 23
  f'1\! | % 24
  \break
  \key bes \major \mark \default d'4\f d'4 d'4 d'4 | % 25
  ees'4 ees'4 ees'4 ees'4 | % 26
  ees'2 c'4 c'4 | % 27
  a4 a4 a2 | % 28
  bes2 bes4 bes4 | % 29
  bes2 bes2 | % 30
  c'4^\markup { \italic "rit." } c'4 c'4 c'4 | % 31
  d'1\mf | % 32
 \bar "|." }
\new Staff \with { instrumentName = "A. Sx. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default bes'4\mp bes'4 bes'2 | % 1
  g'4 g'4 g'2 | % 2
  g'2 f'2 | % 3
  f'4 f'4 f'2 | % 4
  f'4 f'4 f'2 | % 5
  g'4 g'4 g'2 | % 6
  g'4 g'4 a'4 a'4 | % 7
  bes'1 | % 8
  \break
  \mark \default bes'4\mf bes'4 bes'4 bes'4 | % 9
  g'4 g'4 g'4 g'4 | % 10
  g'2 f'4 f'4 | % 11
  f'4 f'4 f'2 | % 12
  f'4 f'4 f'4 f'4 | % 13
  g'4 g'4 g'4 g'4 | % 14
  g'4 g'4 f'4 f'4 | % 15
  f'1 | % 16
  \break
  \key g \minor \mark \default d'4\p^\markup { \italic "dolce" } d'4 d'2 | % 17
  ees'4 ees'4 ees'4 ees'4 | % 18
  c'2 c'2 | % 19
  d'4 d'4 d'2 | % 20
  d'4\< d'4 d'2 | % 21
  d'2 d'2 | % 22
  c'4 c'4 c'2 | % 23
  c'1\! | % 24
  \break
  \key bes \major \mark \default bes'4\f bes'4 bes'4 bes'4 | % 25
  g'4 g'4 g'4 g'4 | % 26
  g'2 f'4 f'4 | % 27
  f'4 f'4 f'2 | % 28
  f'2 f'4 f'4 | % 29
  g'2 g'2 | % 30
  g'4^\markup { \italic "rit." } g'4 a'4 a'4 | % 31
  bes'1\mf | % 32
 \bar "|." }
\new Staff \with { instrumentName = "T. Sx." } { \clef "treble_8" \time 4/4 \key bes \major \mark \default bes4\mp bes4 bes2 | % 1
  g4 g4 g2 | % 2
  g2 f2 | % 3
  f4 f4 f2 | % 4
  f4 f4 f2 | % 5
  g4 g4 g2 | % 6
  g4 g4 a4 a4 | % 7
  bes1 | % 8
  \break
  \mark \default bes4\mf bes4 bes4 bes4 | % 9
  g4 g4 g4 g4 | % 10
  g2 f4 f4 | % 11
  f4 f4 f2 | % 12
  f4 f4 f4 f4 | % 13
  g4 g4 g4 g4 | % 14
  g4 g4 f4 f4 | % 15
  f1 | % 16
  \break
  \key g \minor \mark \default bes4\p^\markup { \italic "dolce" } bes4 bes2 | % 17
  g4 g4 g4 g4 | % 18
  g2 g2 | % 19
  fis4 fis4 fis2 | % 20
  bes4\< bes4 bes2 | % 21
  bes2 bes2 | % 22
  g4 g4 g2 | % 23
  f1\! | % 24
  \break
  \key bes \major \mark \default bes4\f bes4 bes4 bes4 | % 25
  g4 g4 g4 g4 | % 26
  g2 f4 f4 | % 27
  f4 f4 f2 | % 28
  f2 f4 f4 | % 29
  g2 g2 | % 30
  g4^\markup { \italic "rit." } g4 a4 a4 | % 31
  bes1\mf | % 32
 \bar "|." }
\new Staff \with { instrumentName = "B. Sx." } { \clef "bass" \time 4/4 \key bes \major \mark \default bes,4\mp bes,4 bes,2 | % 1
  ees,4 ees,4 ees,2 | % 2
  ees,2 f,2 | % 3
  f,4 f,4 f,2 | % 4
  bes,4 bes,4 bes,2 | % 5
  g,4 g,4 g,2 | % 6
  ees,4 ees,4 f,4 f,4 | % 7
  bes,1 | % 8
  \break
  \mark \default bes,4\mf bes,4 bes,4 bes,4 | % 9
  ees,4 ees,4 ees,4 ees,4 | % 10
  ees,2 f,4 f,4 | % 11
  f,4 f,4 f,2 | % 12
  bes,4 bes,4 bes,4 bes,4 | % 13
  g,4 g,4 g,4 g,4 | % 14
  ees,4 ees,4 f,4 f,4 | % 15
  bes,1 | % 16
  \break
  \key g \minor \mark \default g,4\p^\markup { \italic "dolce" } g,4 g,2 | % 17
  ees,4 ees,4 ees,4 ees,4 | % 18
  ees,2 ees,2 | % 19
  d,4 d,4 d,2 | % 20
  g,4\< g,4 g,2 | % 21
  bes,2 bes,2 | % 22
  ees,4 ees,4 ees,2 | % 23
  f,1\! | % 24
  \break
  \key bes \major \mark \default bes,4\f bes,4 bes,4 bes,4 | % 25
  ees,4 ees,4 ees,4 ees,4 | % 26
  ees,2 f,4 f,4 | % 27
  f,4 f,4 f,2 | % 28
  bes,2 bes,4 bes,4 | % 29
  ees,2 ees,2 | % 30
  ees,4^\markup { \italic "rit." } ees,4 f,4 f,4 | % 31
  bes,1\mf | % 32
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
  \mark \default f'4\mf f'4 bes'4 d''4 | % 9
  g'4 g'4 bes'4 ees''4 | % 10
  c''2 a'4 c''4 | % 11
  c''4 bes'4 a'2 | % 12
  f'4 f'4 bes'4 d''4 | % 13
  bes'4 bes'4 d''4 ees''4 | % 14
  ees''4 d''4 c''4 a'4 | % 15
  d''1 | % 16
  \break
  \key g \minor \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \key bes \major \mark \default f'4\f f'4 bes'4 d''4 | % 25
  g'4 g'4 bes'4 ees''4 | % 26
  c''2 a'4 c''4 | % 27
  c''4 bes'4 a'2 | % 28
  d''2 bes'4 d''4 | % 29
  ees''2 bes'2 | % 30
  ees''4^\markup { \italic "rit." } d''4 c''4 a'4 | % 31
  bes'1\mf | % 32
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
  \mark \default d''4\mf d''4 d''4 d''4 | % 9
  ees''4 ees''4 ees''4 ees''4 | % 10
  ees''2 c''4 c''4 | % 11
  a'4 a'4 a'2 | % 12
  d''4 d''4 d''4 d''4 | % 13
  d''4 d''4 d''4 d''4 | % 14
  c''4 c''4 a'4 a'4 | % 15
  bes'1 | % 16
  \break
  \key g \minor \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \key bes \major \mark \default d''4\f d''4 d''4 d''4 | % 25
  ees''4 ees''4 ees''4 ees''4 | % 26
  ees''2 c''4 c''4 | % 27
  a'4 a'4 a'2 | % 28
  bes'2 bes'4 bes'4 | % 29
  bes'2 bes'2 | % 30
  c''4^\markup { \italic "rit." } c''4 c''4 c''4 | % 31
  d''1\mf | % 32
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
  \mark \default bes'4\mf bes'4 bes'4 bes'4 | % 9
  g'4 g'4 g'4 g'4 | % 10
  g'2 f'4 f'4 | % 11
  f'4 f'4 f'2 | % 12
  f'4 f'4 f'4 f'4 | % 13
  g'4 g'4 g'4 g'4 | % 14
  g'4 g'4 f'4 f'4 | % 15
  f'1 | % 16
  \break
  \key g \minor \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \key bes \major \mark \default bes'4\f bes'4 bes'4 bes'4 | % 25
  g'4 g'4 g'4 g'4 | % 26
  g'2 f'4 f'4 | % 27
  f'4 f'4 f'2 | % 28
  f'2 f'4 f'4 | % 29
  g'2 g'2 | % 30
  g'4^\markup { \italic "rit." } g'4 a'4 a'4 | % 31
  bes'1\mf | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Hn. 1" } { \clef "treble" \time 4/4 \key bes \major \mark \default d'4\mp d'4 d'2 | % 1
  ees'4 ees'4 ees'2 | % 2
  ees'2 c'2 | % 3
  a4 a4 a2 | % 4
  d'4 d'4 d'2 | % 5
  d'4 d'4 d'2 | % 6
  c'4 c'4 c'4 c'4 | % 7
  d'1 | % 8
  \break
  \mark \default d'4\mf d'4 d'4 d'4 | % 9
  ees'4 ees'4 ees'4 ees'4 | % 10
  ees'2 c'4 c'4 | % 11
  a4 a4 a2 | % 12
  d'4 d'4 d'4 d'4 | % 13
  d'4 d'4 d'4 d'4 | % 14
  c'4 c'4 a4 a4 | % 15
  bes1 | % 16
  \break
  \key g \minor \mark \default bes4\p^\markup { \italic "dolce" } bes4 bes2 | % 17
  g4 g4 g4 g4 | % 18
  g2 g2 | % 19
  fis4 fis4 fis2 | % 20
  bes4\< bes4 bes2 | % 21
  bes2 bes2 | % 22
  g4 g4 g2 | % 23
  f1\! | % 24
  \break
  \key bes \major \mark \default d'4\f d'4 d'4 d'4 | % 25
  ees'4 ees'4 ees'4 ees'4 | % 26
  ees'2 c'4 c'4 | % 27
  a4 a4 a2 | % 28
  bes2 bes4 bes4 | % 29
  bes2 bes2 | % 30
  c'4^\markup { \italic "rit." } c'4 c'4 c'4 | % 31
  d'1\mf | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Hn. 2" } { \clef "treble" \time 4/4 \key bes \major \mark \default bes4\mp bes4 bes2 | % 1
  g4 g4 g2 | % 2
  g2 f2 | % 3
  f4 f4 f2 | % 4
  f4 f4 f2 | % 5
  g4 g4 g2 | % 6
  g4 g4 a4 a4 | % 7
  bes1 | % 8
  \break
  \mark \default bes4\mf bes4 bes4 bes4 | % 9
  g4 g4 g4 g4 | % 10
  g2 f4 f4 | % 11
  f4 f4 f2 | % 12
  f4 f4 f4 f4 | % 13
  g4 g4 g4 g4 | % 14
  g4 g4 f4 f4 | % 15
  f1 | % 16
  \break
  \key g \minor \mark \default d'4\p^\markup { \italic "dolce" } d'4 d'2 | % 17
  ees'4 ees'4 ees'4 ees'4 | % 18
  c'2 c'2 | % 19
  d'4 d'4 d'2 | % 20
  d'4\< d'4 d'2 | % 21
  d'2 d'2 | % 22
  c'4 c'4 c'2 | % 23
  c'1\! | % 24
  \break
  \key bes \major \mark \default bes4\f bes4 bes4 bes4 | % 25
  g4 g4 g4 g4 | % 26
  g2 f4 f4 | % 27
  f4 f4 f2 | % 28
  f2 f4 f4 | % 29
  g2 g2 | % 30
  g4^\markup { \italic "rit." } g4 a4 a4 | % 31
  bes1\mf | % 32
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
  \mark \default d4\mf d4 d4 d4 | % 9
  ees4 ees4 ees4 ees4 | % 10
  ees2 c4 c4 | % 11
  a,4 a,4 a,2 | % 12
  d4 d4 d4 d4 | % 13
  d4 d4 d4 d4 | % 14
  c4 c4 a,4 a,4 | % 15
  bes,1 | % 16
  \break
  \key g \minor \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \key bes \major \mark \default d4\f d4 d4 d4 | % 25
  ees4 ees4 ees4 ees4 | % 26
  ees2 c4 c4 | % 27
  a,4 a,4 a,2 | % 28
  bes,2 bes,4 bes,4 | % 29
  bes,2 bes,2 | % 30
  c4^\markup { \italic "rit." } c4 c4 c4 | % 31
  d1\mf | % 32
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
  \mark \default bes4\mf bes4 bes4 bes4 | % 9
  g4 g4 g4 g4 | % 10
  g2 f4 f4 | % 11
  f4 f4 f2 | % 12
  f4 f4 f4 f4 | % 13
  g4 g4 g4 g4 | % 14
  g4 g4 f4 f4 | % 15
  f1 | % 16
  \break
  \key g \minor \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \key bes \major \mark \default bes4\f bes4 bes4 bes4 | % 25
  g4 g4 g4 g4 | % 26
  g2 f4 f4 | % 27
  f4 f4 f2 | % 28
  f2 f4 f4 | % 29
  g2 g2 | % 30
  g4^\markup { \italic "rit." } g4 a4 a4 | % 31
  bes1\mf | % 32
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
  \mark \default bes4\mf bes4 bes4 bes4 | % 9
  ees4 ees4 ees4 ees4 | % 10
  ees2 f4 f4 | % 11
  f4 f4 f2 | % 12
  bes4 bes4 bes4 bes4 | % 13
  g4 g4 g4 g4 | % 14
  ees4 ees4 f4 f4 | % 15
  bes1 | % 16
  \break
  \key g \minor \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \key bes \major \mark \default bes4\f bes4 bes4 bes4 | % 25
  ees4 ees4 ees4 ees4 | % 26
  ees2 f4 f4 | % 27
  f4 f4 f2 | % 28
  bes2 bes4 bes4 | % 29
  ees2 ees2 | % 30
  ees4^\markup { \italic "rit." } ees4 f4 f4 | % 31
  bes1\mf | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Euph." } { \clef "bass" \time 4/4 \key bes \major \mark \default bes4\mp bes4 bes2 | % 1
  g4 g4 g2 | % 2
  g2 f2 | % 3
  f4 f4 f2 | % 4
  f4 f4 f2 | % 5
  g4 g4 g2 | % 6
  g4 g4 a4 a4 | % 7
  bes1 | % 8
  \break
  \mark \default bes4\mf bes4 bes4 bes4 | % 9
  g4 g4 g4 g4 | % 10
  g2 f4 f4 | % 11
  f4 f4 f2 | % 12
  f4 f4 f4 f4 | % 13
  g4 g4 g4 g4 | % 14
  g4 g4 f4 f4 | % 15
  f1 | % 16
  \break
  \key g \minor \mark \default bes4\p^\markup { \italic "dolce" } bes4 bes2 | % 17
  g4 g4 g4 g4 | % 18
  g2 g2 | % 19
  fis4 fis4 fis2 | % 20
  bes4\< bes4 bes2 | % 21
  bes2 bes2 | % 22
  g4 g4 g2 | % 23
  f1\! | % 24
  \break
  \key bes \major \mark \default bes4\f bes4 bes4 bes4 | % 25
  g4 g4 g4 g4 | % 26
  g2 f4 f4 | % 27
  f4 f4 f2 | % 28
  f2 f4 f4 | % 29
  g2 g2 | % 30
  g4^\markup { \italic "rit." } g4 a4 a4 | % 31
  bes1\mf | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Euph. TC" } { \clef "bass" \time 4/4 \key bes \major \mark \default bes4\mp bes4 bes2 | % 1
  g4 g4 g2 | % 2
  g2 f2 | % 3
  f4 f4 f2 | % 4
  f4 f4 f2 | % 5
  g4 g4 g2 | % 6
  g4 g4 a4 a4 | % 7
  bes1 | % 8
  \break
  \mark \default bes4\mf bes4 bes4 bes4 | % 9
  g4 g4 g4 g4 | % 10
  g2 f4 f4 | % 11
  f4 f4 f2 | % 12
  f4 f4 f4 f4 | % 13
  g4 g4 g4 g4 | % 14
  g4 g4 f4 f4 | % 15
  f1 | % 16
  \break
  \key g \minor \mark \default bes4\p^\markup { \italic "dolce" } bes4 bes2 | % 17
  g4 g4 g4 g4 | % 18
  g2 g2 | % 19
  fis4 fis4 fis2 | % 20
  bes4\< bes4 bes2 | % 21
  bes2 bes2 | % 22
  g4 g4 g2 | % 23
  f1\! | % 24
  \break
  \key bes \major \mark \default bes4\f bes4 bes4 bes4 | % 25
  g4 g4 g4 g4 | % 26
  g2 f4 f4 | % 27
  f4 f4 f2 | % 28
  f2 f4 f4 | % 29
  g2 g2 | % 30
  g4^\markup { \italic "rit." } g4 a4 a4 | % 31
  bes1\mf | % 32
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
  \mark \default bes,4\mf bes,4 bes,4 bes,4 | % 9
  ees,4 ees,4 ees,4 ees,4 | % 10
  ees,2 f,4 f,4 | % 11
  f,4 f,4 f,2 | % 12
  bes,4 bes,4 bes,4 bes,4 | % 13
  g,4 g,4 g,4 g,4 | % 14
  ees,4 ees,4 f,4 f,4 | % 15
  bes,1 | % 16
  \break
  \key g \minor \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \key bes \major \mark \default bes,4\f bes,4 bes,4 bes,4 | % 25
  ees,4 ees,4 ees,4 ees,4 | % 26
  ees,2 f,4 f,4 | % 27
  f,4 f,4 f,2 | % 28
  bes,2 bes,4 bes,4 | % 29
  ees,2 ees,2 | % 30
  ees,4^\markup { \italic "rit." } ees,4 f,4 f,4 | % 31
  bes,1\mf | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bass" } { \clef "bass" \time 4/4 \key bes \major \mark \default bes,4\mp bes,4 bes,2 | % 1
  ees,4 ees,4 ees,2 | % 2
  ees,2 f,2 | % 3
  f,4 f,4 f,2 | % 4
  bes,4 bes,4 bes,2 | % 5
  g,4 g,4 g,2 | % 6
  ees,4 ees,4 f,4 f,4 | % 7
  bes,1 | % 8
  \break
  \mark \default bes,4\mf bes,4 bes,4 bes,4 | % 9
  ees,4 ees,4 ees,4 ees,4 | % 10
  ees,2 f,4 f,4 | % 11
  f,4 f,4 f,2 | % 12
  bes,4 bes,4 bes,4 bes,4 | % 13
  g,4 g,4 g,4 g,4 | % 14
  ees,4 ees,4 f,4 f,4 | % 15
  bes,1 | % 16
  \break
  \key g \minor \mark \default g,4\p^\markup { \italic "dolce" } g,4 g,2 | % 17
  ees,4 ees,4 ees,4 ees,4 | % 18
  ees,2 ees,2 | % 19
  d,4 d,4 d,2 | % 20
  g,4\< g,4 g,2 | % 21
  bes,2 bes,2 | % 22
  ees,4 ees,4 ees,2 | % 23
  f,1\! | % 24
  \break
  \key bes \major \mark \default bes,4\f bes,4 bes,4 bes,4 | % 25
  ees,4 ees,4 ees,4 ees,4 | % 26
  ees,2 f,4 f,4 | % 27
  f,4 f,4 f,2 | % 28
  bes,2 bes,4 bes,4 | % 29
  ees,2 ees,2 | % 30
  ees,4^\markup { \italic "rit." } ees,4 f,4 f,4 | % 31
  bes,1\mf | % 32
 \bar "|." } >>
\new StaffGroup << \new Staff \with { instrumentName = "Timp." } { \clef "bass" \time 4/4 \mark \default bes,1--\mp | % 1
  R1*4/4 | % 2
  bes,2-- r2 | % 3
  R1*4/4 | % 4
  bes,1-- | % 5
  R1*4/4 | % 6
  bes,2-- r2 | % 7
  bes,1-- | % 8
  \break
  \mark \default bes,1--\mf | % 9
  R1*4/4 | % 10
  bes,2-- r2 | % 11
  R1*4/4 | % 12
  bes,1-- | % 13
  R1*4/4 | % 14
  bes,2-- r2 | % 15
  bes,1-- | % 16
  \break
  \mark \default g,1--\p^\markup { \italic "dolce" } | % 17
  R1*4/4 | % 18
  g,1-- | % 19
  R1*4/4 | % 20
  g,1--\< | % 21
  R1*4/4 | % 22
  g,1-- | % 23
  g,1--\! | % 24
  \break
  \mark \default bes,1--\f | % 25
  R1*4/4 | % 26
  bes,2-- r2 | % 27
  R1*4/4 | % 28
  bes,1-- | % 29
  R1*4/4 | % 30
  bes,2--^\markup { \italic "rit." } r2 | % 31
  bes,1--\mf | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Mal." } { \clef "treble" \time 4/4 \key bes \major \mark \default bes'4--\mp r4 f''4-- r4 | % 1
  g'4-- r4 g''4-- r4 | % 2
  g''4-- r4 a''4-- r4 | % 3
  a'4-- r4 a''4-- r4 | % 4
  bes'4-- r4 f''4-- r4 | % 5
  g'4-- r4 g''4-- r4 | % 6
  g''4-- r4 a''4-- r4 | % 7
  d''4-- r4 bes'4-- r4 | % 8
  \break
  \mark \default bes'4--\mf r4 f''4-- r4 | % 9
  g'4-- r4 g''4-- r4 | % 10
  g''4-- r4 a''4-- r4 | % 11
  a'4-- r4 a''4-- r4 | % 12
  bes'4-- r4 f''4-- r4 | % 13
  g'4-- r4 g''4-- r4 | % 14
  g''4-- r4 a''4-- r4 | % 15
  d''4-- r4 bes'4-- r4 | % 16
  \break
  \key g \minor \mark \default g''4--\p^\markup { \italic "dolce" } r4 d''4-- r4 | % 17
  g'4-- r4 g''4-- r4 | % 18
  g''4-- r4 ees''4-- r4 | % 19
  a'4-- r4 a''4-- r4 | % 20
  g''4--\< r4 d''4-- r4 | % 21
  d''4-- r4 bes'4-- r4 | % 22
  g''4-- r4 ees''4-- r4 | % 23
  a'4--\! r4 a''4-- r4 | % 24
  \break
  \key bes \major \mark \default bes'4--\f r4 f''4-- r4 | % 25
  g'4-- r4 g''4-- r4 | % 26
  g''4-- r4 a''4-- r4 | % 27
  a'4-- r4 a''4-- r4 | % 28
  bes'4-- r4 f''4-- r4 | % 29
  g'4-- r4 g''4-- r4 | % 30
  g''4--^\markup { \italic "rit." } r4 a''4-- r4 | % 31
  d''4--\mf r4 bes'4-- r4 | % 32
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
  \mark \default r4 sn4\mf r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4 r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8 sn8 sn8 sn8-> | % 16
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
  \mark \default r4 sn4\f r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4 r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  sn1:32\mf | % 32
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
  \mark \default bd2\mf bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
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
  \mark \default cymc2->\f r2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2^\markup { \italic "rit." } bd4 bd4 | % 31
  cymc2->\mf r2 | % 32
 \bar "|." } >> >> } }

\bookpart { \header { title = "No. 100"  footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \header { piece = "No. 100" opus = "Lock your eighth notes to the rhythm section and keep the anticipations (the 'and' of 2 and 4) light and short. The last section turns to major, so let it shine." } << \new StaffGroup << \new Staff \with { instrumentName = "Fl. 1" } { \clef "treble" \time 4/4 \key d \minor \tempo "Latin groove" 4 = 112 \mark \default d''4.\mf^\markup { \italic "light and bouncy" } f''8 a''4 f''4 | % 1
  a''4. bes''8 a''4 f''4 | % 2
  g''4. bes''8 d'''4 bes''4 | % 3
  a''4. cis'''8 a''2 | % 4
  d''4. f''8 a''4 d'''4 | % 5
  bes''4. a''8 f''4 d''4 | % 6
  g''4. e''8 g''4 a''4 | % 7
  a''2 cis'''4 a''4 | % 8
  \break
  \key f \major \mark \default a'4.\mp^\markup { \italic "sing" } c''8 a'4 f'4 | % 9
  bes'4. d''8 bes'4 g'4 | % 10
  c''4. e''8 c''4 g'4 | % 11
  f'2 a'2 | % 12
  d''4.\< c''8 a'4 f'4 | % 13
  bes'4. a'8 g'4 bes'4 | % 14
  c''4. e''8 g''4 c''4 | % 15
  f''2\! c''4 a'4 | % 16
  \break
  \key d \minor \mark \default r8 a''8-.\f r8 a''8-. r8 a''8-. r8 a''8-. | % 17
  r8 a''8-. r8 a''8-. r4 a''4-. | % 18
  r8 bes''8-. r8 bes''8-. r8 bes''8-. r8 bes''8-. | % 19
  r8 cis'''8-. r8 cis'''8-. r4 cis'''4-. | % 20
  r8 d'''8-. r8 d'''8-. r8 d'''8-. r8 d'''8-. | % 21
  r8 d'''8-. r8 d'''8-. r4 d'''4-. | % 22
  r8 bes''8-. r8 bes''8-. r8 bes''8-. r8 bes''8-. | % 23
  r8 cis'''8-. r8 cis'''8-. r4 cis'''4-. | % 24
  \break
  \key d \major \mark \default d'4.^\markup { \italic "brighter" } fis'8 a'4 d''4 | % 25
  b'4. a'8 fis'4 d'4 | % 26
  g'4. b'8 d''4 g'4 | % 27
  a'4. cis''8 a'2 | % 28
  d'4. fis'8 a'4 d''4 | % 29
  e''4. d''8 b'4 g'4 | % 30
  a'4. cis''8 a'4 e'4 | % 31
  d''1\ff | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Fl. 2" } { \clef "treble" \time 4/4 \key d \minor \mark \default r8 a'8-.\mf^\markup { \italic "light and bouncy" } r8 a'8-. r8 a'8-. r8 a'8-. | % 1
  r8 a'8-. r8 a'8-. r4 a'4-. | % 2
  r8 bes'8-. r8 bes'8-. r8 bes'8-. r8 bes'8-. | % 3
  r8 cis''8-. r8 cis''8-. r4 cis''4-. | % 4
  r8 d''8-. r8 d''8-. r8 d''8-. r8 d''8-. | % 5
  r8 d''8-. r8 d''8-. r4 d''4-. | % 6
  r8 bes'8-. r8 bes'8-. r8 bes'8-. r8 bes'8-. | % 7
  r8 cis''8-. r8 cis''8-. r4 cis''4-. | % 8
  \break
  \key f \major \mark \default r8 c''8-.\mp^\markup { \italic "sing" } r8 c''8-. r8 c''8-. r8 c''8-. | % 9
  r8 bes'8-. r8 bes'8-. r4 bes'4-. | % 10
  r8 bes'8-. r8 bes'8-. r8 bes'8-. r8 bes'8-. | % 11
  r8 a'8-. r8 a'8-. r4 a'4-. | % 12
  r8 a'8-.\< r8 a'8-. r8 a'8-. r8 a'8-. | % 13
  r8 bes'8-. r8 bes'8-. r4 bes'4-. | % 14
  r8 bes'8-. r8 bes'8-. r8 bes'8-. r8 bes'8-. | % 15
  r8 a'8-.\! r8 a'8-. r4 a'4-. | % 16
  \break
  \key d \minor \mark \default d'4.\f f'8 a'4 f'4 | % 17
  a'4. bes'8 a'4 f'4 | % 18
  g'4. bes'8 d''4 bes'4 | % 19
  a'4. cis''8 a'2 | % 20
  d'4. f'8 a'4 d''4 | % 21
  bes'4. a'8 f'4 d'4 | % 22
  g'4. e'8 g'4 a'4 | % 23
  a'2 cis''4 a'4 | % 24
  \break
  \key d \major \mark \default r8 d''8-.^\markup { \italic "brighter" } r8 d''8-. r8 d''8-. r8 d''8-. | % 25
  r8 d''8-. r8 d''8-. r4 d''4-. | % 26
  r8 b'8-. r8 b'8-. r8 b'8-. r8 b'8-. | % 27
  r8 cis''8-. r8 cis''8-. r4 cis''4-. | % 28
  r8 d''8-. r8 d''8-. r8 d''8-. r8 d''8-. | % 29
  r8 b'8-. r8 b'8-. r4 b'4-. | % 30
  r8 cis''8-. r8 cis''8-. r8 cis''8-. r8 cis''8-. | % 31
  r8 d''8-.\ff r8 d''8-. r4 d''4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Ob. 1" } { \clef "treble" \time 4/4 \key d \minor \mark \default d'4.\mf^\markup { \italic "light and bouncy" } f'8 a'4 f'4 | % 1
  a'4. bes'8 a'4 f'4 | % 2
  g'4. bes'8 d''4 bes'4 | % 3
  a'4. cis''8 a'2 | % 4
  d'4. f'8 a'4 d''4 | % 5
  bes'4. a'8 f'4 d'4 | % 6
  g'4. e'8 g'4 a'4 | % 7
  a'2 cis''4 a'4 | % 8
  \break
  \key f \major \mark \default a'4.\mp^\markup { \italic "sing" } c''8 a'4 f'4 | % 9
  bes'4. d''8 bes'4 g'4 | % 10
  c''4. e''8 c''4 g'4 | % 11
  f'2 a'2 | % 12
  d''4.\< c''8 a'4 f'4 | % 13
  bes'4. a'8 g'4 bes'4 | % 14
  c''4. e''8 g''4 c''4 | % 15
  f''2\! c''4 a'4 | % 16
  \break
  \key d \minor \mark \default r8 a'8-.\f r8 a'8-. r8 a'8-. r8 a'8-. | % 17
  r8 a'8-. r8 a'8-. r4 a'4-. | % 18
  r8 bes'8-. r8 bes'8-. r8 bes'8-. r8 bes'8-. | % 19
  r8 cis''8-. r8 cis''8-. r4 cis''4-. | % 20
  r8 d''8-. r8 d''8-. r8 d''8-. r8 d''8-. | % 21
  r8 d''8-. r8 d''8-. r4 d''4-. | % 22
  r8 bes'8-. r8 bes'8-. r8 bes'8-. r8 bes'8-. | % 23
  r8 cis''8-. r8 cis''8-. r4 cis''4-. | % 24
  \break
  \key d \major \mark \default d'4.^\markup { \italic "brighter" } fis'8 a'4 d''4 | % 25
  b'4. a'8 fis'4 d'4 | % 26
  g'4. b'8 d''4 g'4 | % 27
  a'4. cis''8 a'2 | % 28
  d'4. fis'8 a'4 d''4 | % 29
  e''4. d''8 b'4 g'4 | % 30
  a'4. cis''8 a'4 e'4 | % 31
  d''1\ff | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Ob. 2" } { \clef "treble" \time 4/4 \key d \minor \mark \default r8 a'8-.\mf^\markup { \italic "light and bouncy" } r8 a'8-. r8 a'8-. r8 a'8-. | % 1
  r8 a'8-. r8 a'8-. r4 a'4-. | % 2
  r8 bes'8-. r8 bes'8-. r8 bes'8-. r8 bes'8-. | % 3
  r8 cis''8-. r8 cis''8-. r4 cis''4-. | % 4
  r8 d''8-. r8 d''8-. r8 d''8-. r8 d''8-. | % 5
  r8 d''8-. r8 d''8-. r4 d''4-. | % 6
  r8 bes'8-. r8 bes'8-. r8 bes'8-. r8 bes'8-. | % 7
  r8 cis''8-. r8 cis''8-. r4 cis''4-. | % 8
  \break
  \key f \major \mark \default r8 c''8-.\mp^\markup { \italic "sing" } r8 c''8-. r8 c''8-. r8 c''8-. | % 9
  r8 bes'8-. r8 bes'8-. r4 bes'4-. | % 10
  r8 bes'8-. r8 bes'8-. r8 bes'8-. r8 bes'8-. | % 11
  r8 a'8-. r8 a'8-. r4 a'4-. | % 12
  r8 a'8-.\< r8 a'8-. r8 a'8-. r8 a'8-. | % 13
  r8 bes'8-. r8 bes'8-. r4 bes'4-. | % 14
  r8 bes'8-. r8 bes'8-. r8 bes'8-. r8 bes'8-. | % 15
  r8 a'8-.\! r8 a'8-. r4 a'4-. | % 16
  \break
  \key d \minor \mark \default d'4.\f f'8 a'4 f'4 | % 17
  a'4. bes'8 a'4 f'4 | % 18
  g'4. bes'8 d''4 bes'4 | % 19
  a'4. cis''8 a'2 | % 20
  d'4. f'8 a'4 d''4 | % 21
  bes'4. a'8 f'4 d'4 | % 22
  g'4. e'8 g'4 a'4 | % 23
  a'2 cis''4 a'4 | % 24
  \break
  \key d \major \mark \default r8 d'8-.^\markup { \italic "brighter" } r8 d'8-. r8 d'8-. r8 d'8-. | % 25
  r8 d'8-. r8 d'8-. r4 d'4-. | % 26
  r8 b8-. r8 b8-. r8 b8-. r8 b8-. | % 27
  r8 cis'8-. r8 cis'8-. r4 cis'4-. | % 28
  r8 d'8-. r8 d'8-. r8 d'8-. r8 d'8-. | % 29
  r8 b8-. r8 b8-. r4 b4-. | % 30
  r8 cis'8-. r8 cis'8-. r8 cis'8-. r8 cis'8-. | % 31
  r8 d'8-.\ff r8 d'8-. r4 d'4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bsn. 1" } { \clef "bass" \time 4/4 \key d \minor \mark \default r8 f8-.\mf^\markup { \italic "light and bouncy" } r8 f8-. r8 f8-. r8 f8-. | % 1
  r8 f8-. r8 f8-. r4 f4-. | % 2
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 3
  r8 g8-. r8 g8-. r4 g4-. | % 4
  r8 f8-. r8 f8-. r8 f8-. r8 f8-. | % 5
  r8 f8-. r8 f8-. r4 f4-. | % 6
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 7
  r8 g8-. r8 g8-. r4 g4-. | % 8
  \break
  \key f \major \mark \default r8 c8-.\mp^\markup { \italic "sing" } r8 c8-. r8 c8-. r8 c8-. | % 9
  r8 d8-. r8 d8-. r4 d4-. | % 10
  r8 e8-. r8 e8-. r8 e8-. r8 e8-. | % 11
  r8 f8-. r8 f8-. r4 f4-. | % 12
  r8 f8-.\< r8 f8-. r8 f8-. r8 f8-. | % 13
  r8 g8-. r8 g8-. r4 g4-. | % 14
  r8 e8-. r8 e8-. r8 e8-. r8 e8-. | % 15
  r8 f8-.\! r8 f8-. r4 f4-. | % 16
  \break
  \key d \minor \mark \default r8 f8-.\f r8 f8-. r8 f8-. r8 f8-. | % 17
  r8 f8-. r8 f8-. r4 f4-. | % 18
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 19
  r8 g8-. r8 g8-. r4 g4-. | % 20
  r8 f8-. r8 f8-. r8 f8-. r8 f8-. | % 21
  r8 f8-. r8 f8-. r4 f4-. | % 22
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 23
  r8 g8-. r8 g8-. r4 g4-. | % 24
  \break
  \key d \major \mark \default r8 fis8-.^\markup { \italic "brighter" } r8 fis8-. r8 fis8-. r8 fis8-. | % 25
  r8 fis8-. r8 fis8-. r4 fis4-. | % 26
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 27
  r8 g8-. r8 g8-. r4 g4-. | % 28
  r8 fis8-. r8 fis8-. r8 fis8-. r8 fis8-. | % 29
  r8 g8-. r8 g8-. r4 g4-. | % 30
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 31
  r8 fis8-.\ff r8 fis8-. r4 fis4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bsn. 2" } { \clef "bass" \time 4/4 \key d \minor \mark \default d,4.--\mf^\markup { \italic "light and bouncy" } a,8-. d,4.-- e,8-. | % 1
  d,4.-- a,8-. d,4-- e,4-- | % 2
  g,4.-- d,8-. g,4.-- a,8-. | % 3
  a,4.-- e,8-. a,4-- bes,4-- | % 4
  d,4.-- a,8-. d,4.-- e,8-. | % 5
  bes,4.-- f,8-. bes,4-- c4-- | % 6
  g,4.-- d,8-. g,4.-- a,8-. | % 7
  a,4.-- e,8-. a,4-- bes,4-- | % 8
  \break
  \key f \major \mark \default f,4.--\mp^\markup { \italic "sing" } c,8-. f,4.-- g,8-. | % 9
  bes,4.-- f,8-. bes,4-- c4-- | % 10
  c,4.-- g,8-. c,4.-- d,8-. | % 11
  f,4.-- c,8-. f,4-- g,4-- | % 12
  d,4.--\< a,8-. d,4.-- e,8-. | % 13
  g,4.-- d,8-. g,4-- a,4-- | % 14
  c4.-- g,8-. c4.-- c8-. | % 15
  f,4.--\! c,8-. f,4-- g,4-- | % 16
  \break
  \key d \minor \mark \default d,4.--\f a,8-. d,4.-- e,8-. | % 17
  d,4.-- a,8-. d,4-- e,4-- | % 18
  g,4.-- d,8-. g,4.-- a,8-. | % 19
  a,4.-- e,8-. a,4-- bes,4-- | % 20
  d,4.-- a,8-. d,4.-- e,8-. | % 21
  bes,4.-- f,8-. bes,4-- c4-- | % 22
  g,4.-- d,8-. g,4.-- a,8-. | % 23
  a,4.-- e,8-. a,4-- bes,4-- | % 24
  \break
  \key d \major \mark \default d,4.--^\markup { \italic "brighter" } a,8-. d,4.-- e,8-. | % 25
  b,4.-- fis,8-. b,4-- cis4-- | % 26
  g,4.-- d,8-. g,4.-- a,8-. | % 27
  a,4.-- e,8-. a,4-- b,4-- | % 28
  d,4.-- a,8-. d,4.-- e,8-. | % 29
  e,4.-- b,8-. e,4-- fis,4-- | % 30
  a,4.-- e,8-. a,4.-- b,8-. | % 31
  d,4.--\ff a,8-. d,4-- e,4-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 1" } { \clef "treble" \time 4/4 \key d \minor \mark \default d'4.\mf^\markup { \italic "light and bouncy" } f'8 a'4 f'4 | % 1
  a'4. bes'8 a'4 f'4 | % 2
  g'4. bes'8 d''4 bes'4 | % 3
  a'4. cis''8 a'2 | % 4
  d'4. f'8 a'4 d''4 | % 5
  bes'4. a'8 f'4 d'4 | % 6
  g'4. e'8 g'4 a'4 | % 7
  a'2 cis''4 a'4 | % 8
  \break
  \key f \major \mark \default a'4.\mp^\markup { \italic "sing" } c''8 a'4 f'4 | % 9
  bes'4. d''8 bes'4 g'4 | % 10
  c''4. e''8 c''4 g'4 | % 11
  f'2 a'2 | % 12
  d''4.\< c''8 a'4 f'4 | % 13
  bes'4. a'8 g'4 bes'4 | % 14
  c''4. e''8 g''4 c''4 | % 15
  f''2\! c''4 a'4 | % 16
  \break
  \key d \minor \mark \default r8 a'8-.\f r8 a'8-. r8 a'8-. r8 a'8-. | % 17
  r8 a'8-. r8 a'8-. r4 a'4-. | % 18
  r8 bes'8-. r8 bes'8-. r8 bes'8-. r8 bes'8-. | % 19
  r8 cis''8-. r8 cis''8-. r4 cis''4-. | % 20
  r8 d''8-. r8 d''8-. r8 d''8-. r8 d''8-. | % 21
  r8 d''8-. r8 d''8-. r4 d''4-. | % 22
  r8 bes'8-. r8 bes'8-. r8 bes'8-. r8 bes'8-. | % 23
  r8 cis''8-. r8 cis''8-. r4 cis''4-. | % 24
  \break
  \key d \major \mark \default d'4.^\markup { \italic "brighter" } fis'8 a'4 d''4 | % 25
  b'4. a'8 fis'4 d'4 | % 26
  g'4. b'8 d''4 g'4 | % 27
  a'4. cis''8 a'2 | % 28
  d'4. fis'8 a'4 d''4 | % 29
  e''4. d''8 b'4 g'4 | % 30
  a'4. cis''8 a'4 e'4 | % 31
  d''1\ff | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 2" } { \clef "treble" \time 4/4 \key d \minor \mark \default r8 a'8-.\mf^\markup { \italic "light and bouncy" } r8 a'8-. r8 a'8-. r8 a'8-. | % 1
  r8 a'8-. r8 a'8-. r4 a'4-. | % 2
  r8 bes'8-. r8 bes'8-. r8 bes'8-. r8 bes'8-. | % 3
  r8 cis''8-. r8 cis''8-. r4 cis''4-. | % 4
  r8 d''8-. r8 d''8-. r8 d''8-. r8 d''8-. | % 5
  r8 d''8-. r8 d''8-. r4 d''4-. | % 6
  r8 bes'8-. r8 bes'8-. r8 bes'8-. r8 bes'8-. | % 7
  r8 cis''8-. r8 cis''8-. r4 cis''4-. | % 8
  \break
  \key f \major \mark \default r8 c''8-.\mp^\markup { \italic "sing" } r8 c''8-. r8 c''8-. r8 c''8-. | % 9
  r8 bes'8-. r8 bes'8-. r4 bes'4-. | % 10
  r8 bes'8-. r8 bes'8-. r8 bes'8-. r8 bes'8-. | % 11
  r8 a'8-. r8 a'8-. r4 a'4-. | % 12
  r8 a'8-.\< r8 a'8-. r8 a'8-. r8 a'8-. | % 13
  r8 bes'8-. r8 bes'8-. r4 bes'4-. | % 14
  r8 bes'8-. r8 bes'8-. r8 bes'8-. r8 bes'8-. | % 15
  r8 a'8-.\! r8 a'8-. r4 a'4-. | % 16
  \break
  \key d \minor \mark \default r8 f'8-.\f r8 f'8-. r8 f'8-. r8 f'8-. | % 17
  r8 f'8-. r8 f'8-. r4 f'4-. | % 18
  r8 g'8-. r8 g'8-. r8 g'8-. r8 g'8-. | % 19
  r8 g'8-. r8 g'8-. r4 g'4-. | % 20
  r8 f'8-. r8 f'8-. r8 f'8-. r8 f'8-. | % 21
  r8 f'8-. r8 f'8-. r4 f'4-. | % 22
  r8 g'8-. r8 g'8-. r8 g'8-. r8 g'8-. | % 23
  r8 g'8-. r8 g'8-. r4 g'4-. | % 24
  \break
  \key d \major \mark \default r8 d''8-.^\markup { \italic "brighter" } r8 d''8-. r8 d''8-. r8 d''8-. | % 25
  r8 d''8-. r8 d''8-. r4 d''4-. | % 26
  r8 b'8-. r8 b'8-. r8 b'8-. r8 b'8-. | % 27
  r8 cis''8-. r8 cis''8-. r4 cis''4-. | % 28
  r8 d''8-. r8 d''8-. r8 d''8-. r8 d''8-. | % 29
  r8 b'8-. r8 b'8-. r4 b'4-. | % 30
  r8 cis''8-. r8 cis''8-. r8 cis''8-. r8 cis''8-. | % 31
  r8 d''8-.\ff r8 d''8-. r4 d''4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 3" } { \clef "treble" \time 4/4 \key d \minor \mark \default r8 f8-.\mf^\markup { \italic "light and bouncy" } r8 f8-. r8 f8-. r8 f8-. | % 1
  r8 f8-. r8 f8-. r4 f4-. | % 2
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 3
  r8 g8-. r8 g8-. r4 g4-. | % 4
  r8 f8-. r8 f8-. r8 f8-. r8 f8-. | % 5
  r8 f8-. r8 f8-. r4 f4-. | % 6
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 7
  r8 g8-. r8 g8-. r4 g4-. | % 8
  \break
  \key f \major \mark \default r8 c'8-.\mp^\markup { \italic "sing" } r8 c'8-. r8 c'8-. r8 c'8-. | % 9
  r8 d'8-. r8 d'8-. r4 d'4-. | % 10
  r8 e'8-. r8 e'8-. r8 e'8-. r8 e'8-. | % 11
  r8 f'8-. r8 f'8-. r4 f'4-. | % 12
  r8 f'8-.\< r8 f'8-. r8 f'8-. r8 f'8-. | % 13
  r8 g'8-. r8 g'8-. r4 g'4-. | % 14
  r8 e'8-. r8 e'8-. r8 e'8-. r8 e'8-. | % 15
  r8 f'8-.\! r8 f'8-. r4 f'4-. | % 16
  \break
  \key d \minor \mark \default d4.\f f8 a4 f4 | % 17
  a4. bes8 a4 f4 | % 18
  g4. bes8 d'4 bes4 | % 19
  a4. cis'8 a2 | % 20
  d4. f8 a4 d'4 | % 21
  bes4. a8 f4 d4 | % 22
  g4. e8 g4 a4 | % 23
  a2 cis'4 a4 | % 24
  \break
  \key d \major \mark \default r8 fis8-.^\markup { \italic "brighter" } r8 fis8-. r8 fis8-. r8 fis8-. | % 25
  r8 fis8-. r8 fis8-. r4 fis4-. | % 26
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 27
  r8 g8-. r8 g8-. r4 g4-. | % 28
  r8 fis8-. r8 fis8-. r8 fis8-. r8 fis8-. | % 29
  r8 g8-. r8 g8-. r4 g4-. | % 30
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 31
  r8 fis8-.\ff r8 fis8-. r4 fis4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "B. Cl." } { \clef "bass" \time 4/4 \key d \minor \mark \default r8 f8-.\mf^\markup { \italic "light and bouncy" } r8 f8-. r8 f8-. r8 f8-. | % 1
  r8 f8-. r8 f8-. r4 f4-. | % 2
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 3
  r8 g8-. r8 g8-. r4 g4-. | % 4
  r8 f8-. r8 f8-. r8 f8-. r8 f8-. | % 5
  r8 f8-. r8 f8-. r4 f4-. | % 6
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 7
  r8 g8-. r8 g8-. r4 g4-. | % 8
  \break
  \key f \major \mark \default r8 c8-.\mp^\markup { \italic "sing" } r8 c8-. r8 c8-. r8 c8-. | % 9
  r8 d8-. r8 d8-. r4 d4-. | % 10
  r8 e8-. r8 e8-. r8 e8-. r8 e8-. | % 11
  r8 f8-. r8 f8-. r4 f4-. | % 12
  r8 f8-.\< r8 f8-. r8 f8-. r8 f8-. | % 13
  r8 g8-. r8 g8-. r4 g4-. | % 14
  r8 e8-. r8 e8-. r8 e8-. r8 e8-. | % 15
  r8 f8-.\! r8 f8-. r4 f4-. | % 16
  \break
  \key d \minor \mark \default r8 f8-.\f r8 f8-. r8 f8-. r8 f8-. | % 17
  r8 f8-. r8 f8-. r4 f4-. | % 18
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 19
  r8 g8-. r8 g8-. r4 g4-. | % 20
  r8 f8-. r8 f8-. r8 f8-. r8 f8-. | % 21
  r8 f8-. r8 f8-. r4 f4-. | % 22
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 23
  r8 g8-. r8 g8-. r4 g4-. | % 24
  \break
  \key d \major \mark \default r8 fis8-.^\markup { \italic "brighter" } r8 fis8-. r8 fis8-. r8 fis8-. | % 25
  r8 fis8-. r8 fis8-. r4 fis4-. | % 26
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 27
  r8 g8-. r8 g8-. r4 g4-. | % 28
  r8 fis8-. r8 fis8-. r8 fis8-. r8 fis8-. | % 29
  r8 g8-. r8 g8-. r4 g4-. | % 30
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 31
  r8 fis8-.\ff r8 fis8-. r4 fis4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "A. Sx. 1" } { \clef "treble" \time 4/4 \key d \minor \mark \default r8 a'8-.\mf^\markup { \italic "light and bouncy" } r8 a'8-. r8 a'8-. r8 a'8-. | % 1
  r8 a'8-. r8 a'8-. r4 a'4-. | % 2
  r8 bes'8-. r8 bes'8-. r8 bes'8-. r8 bes'8-. | % 3
  r8 cis''8-. r8 cis''8-. r4 cis''4-. | % 4
  r8 d''8-. r8 d''8-. r8 d''8-. r8 d''8-. | % 5
  r8 d''8-. r8 d''8-. r4 d''4-. | % 6
  r8 bes'8-. r8 bes'8-. r8 bes'8-. r8 bes'8-. | % 7
  r8 cis''8-. r8 cis''8-. r4 cis''4-. | % 8
  \break
  \key f \major \mark \default r8 c''8-.\mp^\markup { \italic "sing" } r8 c''8-. r8 c''8-. r8 c''8-. | % 9
  r8 bes'8-. r8 bes'8-. r4 bes'4-. | % 10
  r8 bes'8-. r8 bes'8-. r8 bes'8-. r8 bes'8-. | % 11
  r8 a'8-. r8 a'8-. r4 a'4-. | % 12
  r8 a'8-.\< r8 a'8-. r8 a'8-. r8 a'8-. | % 13
  r8 bes'8-. r8 bes'8-. r4 bes'4-. | % 14
  r8 bes'8-. r8 bes'8-. r8 bes'8-. r8 bes'8-. | % 15
  r8 a'8-.\! r8 a'8-. r4 a'4-. | % 16
  \break
  \key d \minor \mark \default r8 f'8-.\f r8 f'8-. r8 f'8-. r8 f'8-. | % 17
  r8 f'8-. r8 f'8-. r4 f'4-. | % 18
  r8 g'8-. r8 g'8-. r8 g'8-. r8 g'8-. | % 19
  r8 g'8-. r8 g'8-. r4 g'4-. | % 20
  r8 f'8-. r8 f'8-. r8 f'8-. r8 f'8-. | % 21
  r8 f'8-. r8 f'8-. r4 f'4-. | % 22
  r8 g'8-. r8 g'8-. r8 g'8-. r8 g'8-. | % 23
  r8 g'8-. r8 g'8-. r4 g'4-. | % 24
  \break
  \key d \major \mark \default r8 d''8-.^\markup { \italic "brighter" } r8 d''8-. r8 d''8-. r8 d''8-. | % 25
  r8 d''8-. r8 d''8-. r4 d''4-. | % 26
  r8 b'8-. r8 b'8-. r8 b'8-. r8 b'8-. | % 27
  r8 cis''8-. r8 cis''8-. r4 cis''4-. | % 28
  r8 d''8-. r8 d''8-. r8 d''8-. r8 d''8-. | % 29
  r8 b'8-. r8 b'8-. r4 b'4-. | % 30
  r8 cis''8-. r8 cis''8-. r8 cis''8-. r8 cis''8-. | % 31
  r8 d''8-.\ff r8 d''8-. r4 d''4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "A. Sx. 2" } { \clef "treble" \time 4/4 \key d \minor \mark \default r8 f'8-.\mf^\markup { \italic "light and bouncy" } r8 f'8-. r8 f'8-. r8 f'8-. | % 1
  r8 f'8-. r8 f'8-. r4 f'4-. | % 2
  r8 g'8-. r8 g'8-. r8 g'8-. r8 g'8-. | % 3
  r8 g'8-. r8 g'8-. r4 g'4-. | % 4
  r8 f'8-. r8 f'8-. r8 f'8-. r8 f'8-. | % 5
  r8 f'8-. r8 f'8-. r4 f'4-. | % 6
  r8 g'8-. r8 g'8-. r8 g'8-. r8 g'8-. | % 7
  r8 g'8-. r8 g'8-. r4 g'4-. | % 8
  \break
  \key f \major \mark \default r8 c'8-.\mp^\markup { \italic "sing" } r8 c'8-. r8 c'8-. r8 c'8-. | % 9
  r8 d'8-. r8 d'8-. r4 d'4-. | % 10
  r8 e'8-. r8 e'8-. r8 e'8-. r8 e'8-. | % 11
  r8 f'8-. r8 f'8-. r4 f'4-. | % 12
  r8 f'8-.\< r8 f'8-. r8 f'8-. r8 f'8-. | % 13
  r8 g'8-. r8 g'8-. r4 g'4-. | % 14
  r8 e'8-. r8 e'8-. r8 e'8-. r8 e'8-. | % 15
  r8 f'8-.\! r8 f'8-. r4 f'4-. | % 16
  \break
  \key d \minor \mark \default r8 a8-.\f r8 a8-. r8 a8-. r8 a8-. | % 17
  r8 a8-. r8 a8-. r4 a4-. | % 18
  r8 bes8-. r8 bes8-. r8 bes8-. r8 bes8-. | % 19
  r8 cis'8-. r8 cis'8-. r4 cis'4-. | % 20
  r8 d'8-. r8 d'8-. r8 d'8-. r8 d'8-. | % 21
  r8 d'8-. r8 d'8-. r4 d'4-. | % 22
  r8 bes8-. r8 bes8-. r8 bes8-. r8 bes8-. | % 23
  r8 cis'8-. r8 cis'8-. r4 cis'4-. | % 24
  \break
  \key d \major \mark \default r8 fis'8-.^\markup { \italic "brighter" } r8 fis'8-. r8 fis'8-. r8 fis'8-. | % 25
  r8 fis'8-. r8 fis'8-. r4 fis'4-. | % 26
  r8 g'8-. r8 g'8-. r8 g'8-. r8 g'8-. | % 27
  r8 g'8-. r8 g'8-. r4 g'4-. | % 28
  r8 fis'8-. r8 fis'8-. r8 fis'8-. r8 fis'8-. | % 29
  r8 g'8-. r8 g'8-. r4 g'4-. | % 30
  r8 g'8-. r8 g'8-. r8 g'8-. r8 g'8-. | % 31
  r8 fis'8-.\ff r8 fis'8-. r4 fis'4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "T. Sx." } { \clef "treble_8" \time 4/4 \key d \minor \mark \default r8 f8-.\mf^\markup { \italic "light and bouncy" } r8 f8-. r8 f8-. r8 f8-. | % 1
  r8 f8-. r8 f8-. r4 f4-. | % 2
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 3
  r8 g8-. r8 g8-. r4 g4-. | % 4
  r8 f8-. r8 f8-. r8 f8-. r8 f8-. | % 5
  r8 f8-. r8 f8-. r4 f4-. | % 6
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 7
  r8 g8-. r8 g8-. r4 g4-. | % 8
  \break
  \key f \major \mark \default r8 c'8-.\mp^\markup { \italic "sing" } r8 c'8-. r8 c'8-. r8 c'8-. | % 9
  r8 d'8-. r8 d'8-. r4 d'4-. | % 10
  r8 e'8-. r8 e'8-. r8 e'8-. r8 e'8-. | % 11
  r8 f'8-. r8 f'8-. r4 f'4-. | % 12
  r8 f'8-.\< r8 f'8-. r8 f'8-. r8 f'8-. | % 13
  r8 g'8-. r8 g'8-. r4 g'4-. | % 14
  r8 e'8-. r8 e'8-. r8 e'8-. r8 e'8-. | % 15
  r8 f'8-.\! r8 f'8-. r4 f'4-. | % 16
  \break
  \key d \minor \mark \default r8 f8-.\f r8 f8-. r8 f8-. r8 f8-. | % 17
  r8 f8-. r8 f8-. r4 f4-. | % 18
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 19
  r8 g8-. r8 g8-. r4 g4-. | % 20
  r8 f8-. r8 f8-. r8 f8-. r8 f8-. | % 21
  r8 f8-. r8 f8-. r4 f4-. | % 22
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 23
  r8 g8-. r8 g8-. r4 g4-. | % 24
  \break
  \key d \major \mark \default r8 fis8-.^\markup { \italic "brighter" } r8 fis8-. r8 fis8-. r8 fis8-. | % 25
  r8 fis8-. r8 fis8-. r4 fis4-. | % 26
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 27
  r8 g8-. r8 g8-. r4 g4-. | % 28
  r8 fis8-. r8 fis8-. r8 fis8-. r8 fis8-. | % 29
  r8 g8-. r8 g8-. r4 g4-. | % 30
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 31
  r8 fis8-.\ff r8 fis8-. r4 fis4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "B. Sx." } { \clef "bass" \time 4/4 \key d \minor \mark \default d,4.--\mf^\markup { \italic "light and bouncy" } a,8-. d,4.-- e,8-. | % 1
  d,4.-- a,8-. d,4-- e,4-- | % 2
  g,4.-- d,8-. g,4.-- a,8-. | % 3
  a,4.-- e,8-. a,4-- bes,4-- | % 4
  d,4.-- a,8-. d,4.-- e,8-. | % 5
  bes,4.-- f,8-. bes,4-- c4-- | % 6
  g,4.-- d,8-. g,4.-- a,8-. | % 7
  a,4.-- e,8-. a,4-- bes,4-- | % 8
  \break
  \key f \major \mark \default f4.--\mp^\markup { \italic "sing" } c8-. f4.-- g8-. | % 9
  bes4.-- f8-. bes4-- c'4-- | % 10
  c4.-- g8-. c4.-- d8-. | % 11
  f4.-- c8-. f4-- g4-- | % 12
  d4.--\< a8-. d4.-- e8-. | % 13
  g4.-- d8-. g4-- a4-- | % 14
  c'4.-- g8-. c'4.-- c'8-. | % 15
  f4.--\! c8-. f4-- g4-- | % 16
  \break
  \key d \minor \mark \default d,4.--\f a,8-. d,4.-- e,8-. | % 17
  d,4.-- a,8-. d,4-- e,4-- | % 18
  g,4.-- d,8-. g,4.-- a,8-. | % 19
  a,4.-- e,8-. a,4-- bes,4-- | % 20
  d,4.-- a,8-. d,4.-- e,8-. | % 21
  bes,4.-- f,8-. bes,4-- c4-- | % 22
  g,4.-- d,8-. g,4.-- a,8-. | % 23
  a,4.-- e,8-. a,4-- bes,4-- | % 24
  \break
  \key d \major \mark \default d,4.--^\markup { \italic "brighter" } a,8-. d,4.-- e,8-. | % 25
  b,4.-- fis,8-. b,4-- cis4-- | % 26
  g,4.-- d,8-. g,4.-- a,8-. | % 27
  a,4.-- e,8-. a,4-- b,4-- | % 28
  d,4.-- a,8-. d,4.-- e,8-. | % 29
  e,4.-- b,8-. e,4-- fis,4-- | % 30
  a,4.-- e,8-. a,4.-- b,8-. | % 31
  d,4.--\ff a,8-. d,4-- e,4-- | % 32
 \bar "|." } >>
\new StaffGroup << \new Staff \with { instrumentName = "Tpt. 1" } { \clef "treble" \time 4/4 \key d \minor \mark \default d'4.\mf^\markup { \italic "light and bouncy" } f'8 a'4 f'4 | % 1
  a'4. bes'8 a'4 f'4 | % 2
  g'4. bes'8 d''4 bes'4 | % 3
  a'4. cis''8 a'2 | % 4
  d'4. f'8 a'4 d''4 | % 5
  bes'4. a'8 f'4 d'4 | % 6
  g'4. e'8 g'4 a'4 | % 7
  a'2 cis''4 a'4 | % 8
  \break
  \key f \major \mark \default R1*4/4 | % 9
  R1*4/4 | % 10
  R1*4/4 | % 11
  R1*4/4 | % 12
  R1*4/4 | % 13
  R1*4/4 | % 14
  R1*4/4 | % 15
  R1*4/4 | % 16
  \break
  \key d \minor \mark \default r8 a'8-.\f r8 a'8-. r8 a'8-. r8 a'8-. | % 17
  r8 a'8-. r8 a'8-. r4 a'4-. | % 18
  r8 bes'8-. r8 bes'8-. r8 bes'8-. r8 bes'8-. | % 19
  r8 cis''8-. r8 cis''8-. r4 cis''4-. | % 20
  r8 d''8-. r8 d''8-. r8 d''8-. r8 d''8-. | % 21
  r8 d''8-. r8 d''8-. r4 d''4-. | % 22
  r8 bes'8-. r8 bes'8-. r8 bes'8-. r8 bes'8-. | % 23
  r8 cis''8-. r8 cis''8-. r4 cis''4-. | % 24
  \break
  \key d \major \mark \default d'4.^\markup { \italic "brighter" } fis'8 a'4 d''4 | % 25
  b'4. a'8 fis'4 d'4 | % 26
  g'4. b'8 d''4 g'4 | % 27
  a'4. cis''8 a'2 | % 28
  d'4. fis'8 a'4 d''4 | % 29
  e''4. d''8 b'4 g'4 | % 30
  a'4. cis''8 a'4 e'4 | % 31
  d''1\ff | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tpt. 2" } { \clef "treble" \time 4/4 \key d \minor \mark \default r8 a'8-.\mf^\markup { \italic "light and bouncy" } r8 a'8-. r8 a'8-. r8 a'8-. | % 1
  r8 a'8-. r8 a'8-. r4 a'4-. | % 2
  r8 bes'8-. r8 bes'8-. r8 bes'8-. r8 bes'8-. | % 3
  r8 cis''8-. r8 cis''8-. r4 cis''4-. | % 4
  r8 d''8-. r8 d''8-. r8 d''8-. r8 d''8-. | % 5
  r8 d''8-. r8 d''8-. r4 d''4-. | % 6
  r8 bes'8-. r8 bes'8-. r8 bes'8-. r8 bes'8-. | % 7
  r8 cis''8-. r8 cis''8-. r4 cis''4-. | % 8
  \break
  \key f \major \mark \default R1*4/4 | % 9
  R1*4/4 | % 10
  R1*4/4 | % 11
  R1*4/4 | % 12
  R1*4/4 | % 13
  R1*4/4 | % 14
  R1*4/4 | % 15
  R1*4/4 | % 16
  \break
  \key d \minor \mark \default r8 f'8-.\f r8 f'8-. r8 f'8-. r8 f'8-. | % 17
  r8 f'8-. r8 f'8-. r4 f'4-. | % 18
  r8 g'8-. r8 g'8-. r8 g'8-. r8 g'8-. | % 19
  r8 g'8-. r8 g'8-. r4 g'4-. | % 20
  r8 f'8-. r8 f'8-. r8 f'8-. r8 f'8-. | % 21
  r8 f'8-. r8 f'8-. r4 f'4-. | % 22
  r8 g'8-. r8 g'8-. r8 g'8-. r8 g'8-. | % 23
  r8 g'8-. r8 g'8-. r4 g'4-. | % 24
  \break
  \key d \major \mark \default r8 d''8-.^\markup { \italic "brighter" } r8 d''8-. r8 d''8-. r8 d''8-. | % 25
  r8 d''8-. r8 d''8-. r4 d''4-. | % 26
  r8 b'8-. r8 b'8-. r8 b'8-. r8 b'8-. | % 27
  r8 cis''8-. r8 cis''8-. r4 cis''4-. | % 28
  r8 d''8-. r8 d''8-. r8 d''8-. r8 d''8-. | % 29
  r8 b'8-. r8 b'8-. r4 b'4-. | % 30
  r8 cis''8-. r8 cis''8-. r8 cis''8-. r8 cis''8-. | % 31
  r8 d''8-.\ff r8 d''8-. r4 d''4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tpt. 3" } { \clef "treble" \time 4/4 \key d \minor \mark \default r8 f'8-.\mf^\markup { \italic "light and bouncy" } r8 f'8-. r8 f'8-. r8 f'8-. | % 1
  r8 f'8-. r8 f'8-. r4 f'4-. | % 2
  r8 g'8-. r8 g'8-. r8 g'8-. r8 g'8-. | % 3
  r8 g'8-. r8 g'8-. r4 g'4-. | % 4
  r8 f'8-. r8 f'8-. r8 f'8-. r8 f'8-. | % 5
  r8 f'8-. r8 f'8-. r4 f'4-. | % 6
  r8 g'8-. r8 g'8-. r8 g'8-. r8 g'8-. | % 7
  r8 g'8-. r8 g'8-. r4 g'4-. | % 8
  \break
  \key f \major \mark \default R1*4/4 | % 9
  R1*4/4 | % 10
  R1*4/4 | % 11
  R1*4/4 | % 12
  R1*4/4 | % 13
  R1*4/4 | % 14
  R1*4/4 | % 15
  R1*4/4 | % 16
  \break
  \key d \minor \mark \default d'4.\f f'8 a'4 f'4 | % 17
  a'4. bes'8 a'4 f'4 | % 18
  g'4. bes'8 d''4 bes'4 | % 19
  a'4. cis''8 a'2 | % 20
  d'4. f'8 a'4 d''4 | % 21
  bes'4. a'8 f'4 d'4 | % 22
  g'4. e'8 g'4 a'4 | % 23
  a'2 cis''4 a'4 | % 24
  \break
  \key d \major \mark \default r8 fis'8-.^\markup { \italic "brighter" } r8 fis'8-. r8 fis'8-. r8 fis'8-. | % 25
  r8 fis'8-. r8 fis'8-. r4 fis'4-. | % 26
  r8 g'8-. r8 g'8-. r8 g'8-. r8 g'8-. | % 27
  r8 g'8-. r8 g'8-. r4 g'4-. | % 28
  r8 fis'8-. r8 fis'8-. r8 fis'8-. r8 fis'8-. | % 29
  r8 g'8-. r8 g'8-. r4 g'4-. | % 30
  r8 g'8-. r8 g'8-. r8 g'8-. r8 g'8-. | % 31
  r8 fis'8-.\ff r8 fis'8-. r4 fis'4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Hn. 1" } { \clef "treble" \time 4/4 \key d \minor \mark \default r8 a8-.\mf^\markup { \italic "light and bouncy" } r8 a8-. r8 a8-. r8 a8-. | % 1
  r8 a8-. r8 a8-. r4 a4-. | % 2
  r8 bes8-. r8 bes8-. r8 bes8-. r8 bes8-. | % 3
  r8 cis'8-. r8 cis'8-. r4 cis'4-. | % 4
  r8 d'8-. r8 d'8-. r8 d'8-. r8 d'8-. | % 5
  r8 d'8-. r8 d'8-. r4 d'4-. | % 6
  r8 bes8-. r8 bes8-. r8 bes8-. r8 bes8-. | % 7
  r8 cis'8-. r8 cis'8-. r4 cis'4-. | % 8
  \break
  \key f \major \mark \default r8 c'8-.\mp^\markup { \italic "sing" } r8 c'8-. r8 c'8-. r8 c'8-. | % 9
  r8 bes8-. r8 bes8-. r4 bes4-. | % 10
  r8 bes8-. r8 bes8-. r8 bes8-. r8 bes8-. | % 11
  r8 a8-. r8 a8-. r4 a4-. | % 12
  r8 a8-.\< r8 a8-. r8 a8-. r8 a8-. | % 13
  r8 bes8-. r8 bes8-. r4 bes4-. | % 14
  r8 bes8-. r8 bes8-. r8 bes8-. r8 bes8-. | % 15
  r8 a8-.\! r8 a8-. r4 a4-. | % 16
  \break
  \key d \minor \mark \default r8 f'8-.\f r8 f'8-. r8 f'8-. r8 f'8-. | % 17
  r8 f'8-. r8 f'8-. r4 f'4-. | % 18
  r8 g'8-. r8 g'8-. r8 g'8-. r8 g'8-. | % 19
  r8 g'8-. r8 g'8-. r4 g'4-. | % 20
  r8 f'8-. r8 f'8-. r8 f'8-. r8 f'8-. | % 21
  r8 f'8-. r8 f'8-. r4 f'4-. | % 22
  r8 g'8-. r8 g'8-. r8 g'8-. r8 g'8-. | % 23
  r8 g'8-. r8 g'8-. r4 g'4-. | % 24
  \break
  \key d \major \mark \default r8 d'8-.^\markup { \italic "brighter" } r8 d'8-. r8 d'8-. r8 d'8-. | % 25
  r8 d'8-. r8 d'8-. r4 d'4-. | % 26
  r8 b8-. r8 b8-. r8 b8-. r8 b8-. | % 27
  r8 cis'8-. r8 cis'8-. r4 cis'4-. | % 28
  r8 d'8-. r8 d'8-. r8 d'8-. r8 d'8-. | % 29
  r8 b8-. r8 b8-. r4 b4-. | % 30
  r8 cis'8-. r8 cis'8-. r8 cis'8-. r8 cis'8-. | % 31
  r8 d'8-.\ff r8 d'8-. r4 d'4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Hn. 2" } { \clef "treble" \time 4/4 \key d \minor \mark \default r8 f8-.\mf^\markup { \italic "light and bouncy" } r8 f8-. r8 f8-. r8 f8-. | % 1
  r8 f8-. r8 f8-. r4 f4-. | % 2
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 3
  r8 g8-. r8 g8-. r4 g4-. | % 4
  r8 f8-. r8 f8-. r8 f8-. r8 f8-. | % 5
  r8 f8-. r8 f8-. r4 f4-. | % 6
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 7
  r8 g8-. r8 g8-. r4 g4-. | % 8
  \break
  \key f \major \mark \default r8 c'8-.\mp^\markup { \italic "sing" } r8 c'8-. r8 c'8-. r8 c'8-. | % 9
  r8 d'8-. r8 d'8-. r4 d'4-. | % 10
  r8 e'8-. r8 e'8-. r8 e'8-. r8 e'8-. | % 11
  r8 f'8-. r8 f'8-. r4 f'4-. | % 12
  r8 f'8-.\< r8 f'8-. r8 f'8-. r8 f'8-. | % 13
  r8 g'8-. r8 g'8-. r4 g'4-. | % 14
  r8 e'8-. r8 e'8-. r8 e'8-. r8 e'8-. | % 15
  r8 f'8-.\! r8 f'8-. r4 f'4-. | % 16
  \break
  \key d \minor \mark \default r8 a8-.\f r8 a8-. r8 a8-. r8 a8-. | % 17
  r8 a8-. r8 a8-. r4 a4-. | % 18
  r8 bes8-. r8 bes8-. r8 bes8-. r8 bes8-. | % 19
  r8 cis'8-. r8 cis'8-. r4 cis'4-. | % 20
  r8 d'8-. r8 d'8-. r8 d'8-. r8 d'8-. | % 21
  r8 d'8-. r8 d'8-. r4 d'4-. | % 22
  r8 bes8-. r8 bes8-. r8 bes8-. r8 bes8-. | % 23
  r8 cis'8-. r8 cis'8-. r4 cis'4-. | % 24
  \break
  \key d \major \mark \default r8 fis8-.^\markup { \italic "brighter" } r8 fis8-. r8 fis8-. r8 fis8-. | % 25
  r8 fis8-. r8 fis8-. r4 fis4-. | % 26
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 27
  r8 g8-. r8 g8-. r4 g4-. | % 28
  r8 fis8-. r8 fis8-. r8 fis8-. r8 fis8-. | % 29
  r8 g8-. r8 g8-. r4 g4-. | % 30
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 31
  r8 fis8-.\ff r8 fis8-. r4 fis4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 1" } { \clef "bass" \time 4/4 \key d \minor \mark \default r8 a8-.\mf^\markup { \italic "light and bouncy" } r8 a8-. r8 a8-. r8 a8-. | % 1
  r8 a8-. r8 a8-. r4 a4-. | % 2
  r8 bes8-. r8 bes8-. r8 bes8-. r8 bes8-. | % 3
  r8 cis'8-. r8 cis'8-. r4 cis'4-. | % 4
  r8 d'8-. r8 d'8-. r8 d'8-. r8 d'8-. | % 5
  r8 d'8-. r8 d'8-. r4 d'4-. | % 6
  r8 bes8-. r8 bes8-. r8 bes8-. r8 bes8-. | % 7
  r8 cis'8-. r8 cis'8-. r4 cis'4-. | % 8
  \break
  \key f \major \mark \default R1*4/4 | % 9
  R1*4/4 | % 10
  R1*4/4 | % 11
  R1*4/4 | % 12
  R1*4/4 | % 13
  R1*4/4 | % 14
  R1*4/4 | % 15
  R1*4/4 | % 16
  \break
  \key d \minor \mark \default r8 a8-.\f r8 a8-. r8 a8-. r8 a8-. | % 17
  r8 a8-. r8 a8-. r4 a4-. | % 18
  r8 bes8-. r8 bes8-. r8 bes8-. r8 bes8-. | % 19
  r8 cis'8-. r8 cis'8-. r4 cis'4-. | % 20
  r8 d'8-. r8 d'8-. r8 d'8-. r8 d'8-. | % 21
  r8 d'8-. r8 d'8-. r4 d'4-. | % 22
  r8 bes8-. r8 bes8-. r8 bes8-. r8 bes8-. | % 23
  r8 cis'8-. r8 cis'8-. r4 cis'4-. | % 24
  \break
  \key d \major \mark \default r8 d'8-.^\markup { \italic "brighter" } r8 d'8-. r8 d'8-. r8 d'8-. | % 25
  r8 d'8-. r8 d'8-. r4 d'4-. | % 26
  r8 b8-. r8 b8-. r8 b8-. r8 b8-. | % 27
  r8 cis'8-. r8 cis'8-. r4 cis'4-. | % 28
  r8 d'8-. r8 d'8-. r8 d'8-. r8 d'8-. | % 29
  r8 b8-. r8 b8-. r4 b4-. | % 30
  r8 cis'8-. r8 cis'8-. r8 cis'8-. r8 cis'8-. | % 31
  r8 d'8-.\ff r8 d'8-. r4 d'4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 2" } { \clef "bass" \time 4/4 \key d \minor \mark \default r8 f8-.\mf^\markup { \italic "light and bouncy" } r8 f8-. r8 f8-. r8 f8-. | % 1
  r8 f8-. r8 f8-. r4 f4-. | % 2
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 3
  r8 g8-. r8 g8-. r4 g4-. | % 4
  r8 f8-. r8 f8-. r8 f8-. r8 f8-. | % 5
  r8 f8-. r8 f8-. r4 f4-. | % 6
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 7
  r8 g8-. r8 g8-. r4 g4-. | % 8
  \break
  \key f \major \mark \default R1*4/4 | % 9
  R1*4/4 | % 10
  R1*4/4 | % 11
  R1*4/4 | % 12
  R1*4/4 | % 13
  R1*4/4 | % 14
  R1*4/4 | % 15
  R1*4/4 | % 16
  \break
  \key d \minor \mark \default r8 f8-.\f r8 f8-. r8 f8-. r8 f8-. | % 17
  r8 f8-. r8 f8-. r4 f4-. | % 18
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 19
  r8 g8-. r8 g8-. r4 g4-. | % 20
  r8 f8-. r8 f8-. r8 f8-. r8 f8-. | % 21
  r8 f8-. r8 f8-. r4 f4-. | % 22
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 23
  r8 g8-. r8 g8-. r4 g4-. | % 24
  \break
  \key d \major \mark \default r8 fis8-.^\markup { \italic "brighter" } r8 fis8-. r8 fis8-. r8 fis8-. | % 25
  r8 fis8-. r8 fis8-. r4 fis4-. | % 26
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 27
  r8 g8-. r8 g8-. r4 g4-. | % 28
  r8 fis8-. r8 fis8-. r8 fis8-. r8 fis8-. | % 29
  r8 g8-. r8 g8-. r4 g4-. | % 30
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 31
  r8 fis8-.\ff r8 fis8-. r4 fis4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 3" } { \clef "bass" \time 4/4 \key d \minor \mark \default d4.--\mf^\markup { \italic "light and bouncy" } a8-. d4.-- e8-. | % 1
  d4.-- a8-. d4-- e4-- | % 2
  g4.-- d8-. g4.-- a8-. | % 3
  a4.-- e8-. a4-- bes4-- | % 4
  d4.-- a8-. d4.-- e8-. | % 5
  bes4.-- f8-. bes4-- c'4-- | % 6
  g4.-- d8-. g4.-- a8-. | % 7
  a4.-- e8-. a4-- bes4-- | % 8
  \break
  \key f \major \mark \default R1*4/4 | % 9
  R1*4/4 | % 10
  R1*4/4 | % 11
  R1*4/4 | % 12
  R1*4/4 | % 13
  R1*4/4 | % 14
  R1*4/4 | % 15
  R1*4/4 | % 16
  \break
  \key d \minor \mark \default d4.--\f a8-. d4.-- e8-. | % 17
  d4.-- a8-. d4-- e4-- | % 18
  g4.-- d8-. g4.-- a8-. | % 19
  a4.-- e8-. a4-- bes4-- | % 20
  d4.-- a8-. d4.-- e8-. | % 21
  bes4.-- f8-. bes4-- c'4-- | % 22
  g4.-- d8-. g4.-- a8-. | % 23
  a4.-- e8-. a4-- bes4-- | % 24
  \break
  \key d \major \mark \default d4.--^\markup { \italic "brighter" } a8-. d4.-- e8-. | % 25
  b4.-- fis8-. b4-- cis'4-- | % 26
  g4.-- d8-. g4.-- a8-. | % 27
  a4.-- e8-. a4-- b4-- | % 28
  d4.-- a8-. d4.-- e8-. | % 29
  e4.-- b8-. e4-- fis4-- | % 30
  a4.-- e8-. a4.-- b8-. | % 31
  d4.--\ff a8-. d4-- e4-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Euph." } { \clef "bass" \time 4/4 \key d \minor \mark \default r8 f8-.\mf^\markup { \italic "light and bouncy" } r8 f8-. r8 f8-. r8 f8-. | % 1
  r8 f8-. r8 f8-. r4 f4-. | % 2
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 3
  r8 g8-. r8 g8-. r4 g4-. | % 4
  r8 f8-. r8 f8-. r8 f8-. r8 f8-. | % 5
  r8 f8-. r8 f8-. r4 f4-. | % 6
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 7
  r8 g8-. r8 g8-. r4 g4-. | % 8
  \break
  \key f \major \mark \default r8 c8-.\mp^\markup { \italic "sing" } r8 c8-. r8 c8-. r8 c8-. | % 9
  r8 d8-. r8 d8-. r4 d4-. | % 10
  r8 e8-. r8 e8-. r8 e8-. r8 e8-. | % 11
  r8 f8-. r8 f8-. r4 f4-. | % 12
  r8 f8-.\< r8 f8-. r8 f8-. r8 f8-. | % 13
  r8 g8-. r8 g8-. r4 g4-. | % 14
  r8 e8-. r8 e8-. r8 e8-. r8 e8-. | % 15
  r8 f8-.\! r8 f8-. r4 f4-. | % 16
  \break
  \key d \minor \mark \default r8 f8-.\f r8 f8-. r8 f8-. r8 f8-. | % 17
  r8 f8-. r8 f8-. r4 f4-. | % 18
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 19
  r8 g8-. r8 g8-. r4 g4-. | % 20
  r8 f8-. r8 f8-. r8 f8-. r8 f8-. | % 21
  r8 f8-. r8 f8-. r4 f4-. | % 22
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 23
  r8 g8-. r8 g8-. r4 g4-. | % 24
  \break
  \key d \major \mark \default r8 fis8-.^\markup { \italic "brighter" } r8 fis8-. r8 fis8-. r8 fis8-. | % 25
  r8 fis8-. r8 fis8-. r4 fis4-. | % 26
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 27
  r8 g8-. r8 g8-. r4 g4-. | % 28
  r8 fis8-. r8 fis8-. r8 fis8-. r8 fis8-. | % 29
  r8 g8-. r8 g8-. r4 g4-. | % 30
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 31
  r8 fis8-.\ff r8 fis8-. r4 fis4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Euph. TC" } { \clef "bass" \time 4/4 \key d \minor \mark \default r8 f8-.\mf^\markup { \italic "light and bouncy" } r8 f8-. r8 f8-. r8 f8-. | % 1
  r8 f8-. r8 f8-. r4 f4-. | % 2
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 3
  r8 g8-. r8 g8-. r4 g4-. | % 4
  r8 f8-. r8 f8-. r8 f8-. r8 f8-. | % 5
  r8 f8-. r8 f8-. r4 f4-. | % 6
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 7
  r8 g8-. r8 g8-. r4 g4-. | % 8
  \break
  \key f \major \mark \default r8 c8-.\mp^\markup { \italic "sing" } r8 c8-. r8 c8-. r8 c8-. | % 9
  r8 d8-. r8 d8-. r4 d4-. | % 10
  r8 e8-. r8 e8-. r8 e8-. r8 e8-. | % 11
  r8 f8-. r8 f8-. r4 f4-. | % 12
  r8 f8-.\< r8 f8-. r8 f8-. r8 f8-. | % 13
  r8 g8-. r8 g8-. r4 g4-. | % 14
  r8 e8-. r8 e8-. r8 e8-. r8 e8-. | % 15
  r8 f8-.\! r8 f8-. r4 f4-. | % 16
  \break
  \key d \minor \mark \default r8 f8-.\f r8 f8-. r8 f8-. r8 f8-. | % 17
  r8 f8-. r8 f8-. r4 f4-. | % 18
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 19
  r8 g8-. r8 g8-. r4 g4-. | % 20
  r8 f8-. r8 f8-. r8 f8-. r8 f8-. | % 21
  r8 f8-. r8 f8-. r4 f4-. | % 22
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 23
  r8 g8-. r8 g8-. r4 g4-. | % 24
  \break
  \key d \major \mark \default r8 fis8-.^\markup { \italic "brighter" } r8 fis8-. r8 fis8-. r8 fis8-. | % 25
  r8 fis8-. r8 fis8-. r4 fis4-. | % 26
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 27
  r8 g8-. r8 g8-. r4 g4-. | % 28
  r8 fis8-. r8 fis8-. r8 fis8-. r8 fis8-. | % 29
  r8 g8-. r8 g8-. r4 g4-. | % 30
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 31
  r8 fis8-.\ff r8 fis8-. r4 fis4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tuba" } { \clef "bass" \time 4/4 \key d \minor \mark \default d,4.--\mf^\markup { \italic "light and bouncy" } a,8-. d,4.-- e,8-. | % 1
  d,4.-- a,8-. d,4-- e,4-- | % 2
  g,4.-- d,8-. g,4.-- a,8-. | % 3
  a,4.-- e,8-. a,4-- bes,4-- | % 4
  d,4.-- a,8-. d,4.-- e,8-. | % 5
  bes,4.-- f,8-. bes,4-- c4-- | % 6
  g,4.-- d,8-. g,4.-- a,8-. | % 7
  a,4.-- e,8-. a,4-- bes,4-- | % 8
  \break
  \key f \major \mark \default R1*4/4 | % 9
  R1*4/4 | % 10
  R1*4/4 | % 11
  R1*4/4 | % 12
  R1*4/4 | % 13
  R1*4/4 | % 14
  R1*4/4 | % 15
  R1*4/4 | % 16
  \break
  \key d \minor \mark \default d,4.--\f a,8-. d,4.-- e,8-. | % 17
  d,4.-- a,8-. d,4-- e,4-- | % 18
  g,4.-- d,8-. g,4.-- a,8-. | % 19
  a,4.-- e,8-. a,4-- bes,4-- | % 20
  d,4.-- a,8-. d,4.-- e,8-. | % 21
  bes,4.-- f,8-. bes,4-- c4-- | % 22
  g,4.-- d,8-. g,4.-- a,8-. | % 23
  a,4.-- e,8-. a,4-- bes,4-- | % 24
  \break
  \key d \major \mark \default d,4.--^\markup { \italic "brighter" } a,8-. d,4.-- e,8-. | % 25
  b,4.-- fis,8-. b,4-- cis4-- | % 26
  g,4.-- d,8-. g,4.-- a,8-. | % 27
  a,4.-- e,8-. a,4-- b,4-- | % 28
  d,4.-- a,8-. d,4.-- e,8-. | % 29
  e,4.-- b,8-. e,4-- fis,4-- | % 30
  a,4.-- e,8-. a,4.-- b,8-. | % 31
  d,4.--\ff a,8-. d,4-- e,4-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bass" } { \clef "bass" \time 4/4 \key d \minor \mark \default d,4.--\mf^\markup { \italic "light and bouncy" } a,8-. d,4.-- e,8-. | % 1
  d,4.-- a,8-. d,4-- e,4-- | % 2
  g,4.-- d,8-. g,4.-- a,8-. | % 3
  a,4.-- e,8-. a,4-- bes,4-- | % 4
  d,4.-- a,8-. d,4.-- e,8-. | % 5
  bes,4.-- f,8-. bes,4-- c4-- | % 6
  g,4.-- d,8-. g,4.-- a,8-. | % 7
  a,4.-- e,8-. a,4-- bes,4-- | % 8
  \break
  \key f \major \mark \default f,4.--\mp^\markup { \italic "sing" } c,8-. f,4.-- g,8-. | % 9
  bes,4.-- f,8-. bes,4-- c4-- | % 10
  c,4.-- g,8-. c,4.-- d,8-. | % 11
  f,4.-- c,8-. f,4-- g,4-- | % 12
  d,4.--\< a,8-. d,4.-- e,8-. | % 13
  g,4.-- d,8-. g,4-- a,4-- | % 14
  c4.-- g,8-. c4.-- c8-. | % 15
  f,4.--\! c,8-. f,4-- g,4-- | % 16
  \break
  \key d \minor \mark \default d,4.--\f a,8-. d,4.-- e,8-. | % 17
  d,4.-- a,8-. d,4-- e,4-- | % 18
  g,4.-- d,8-. g,4.-- a,8-. | % 19
  a,4.-- e,8-. a,4-- bes,4-- | % 20
  d,4.-- a,8-. d,4.-- e,8-. | % 21
  bes,4.-- f,8-. bes,4-- c4-- | % 22
  g,4.-- d,8-. g,4.-- a,8-. | % 23
  a,4.-- e,8-. a,4-- bes,4-- | % 24
  \break
  \key d \major \mark \default d,4.--^\markup { \italic "brighter" } a,8-. d,4.-- e,8-. | % 25
  b,4.-- fis,8-. b,4-- cis4-- | % 26
  g,4.-- d,8-. g,4.-- a,8-. | % 27
  a,4.-- e,8-. a,4-- b,4-- | % 28
  d,4.-- a,8-. d,4.-- e,8-. | % 29
  e,4.-- b,8-. e,4-- fis,4-- | % 30
  a,4.-- e,8-. a,4.-- b,8-. | % 31
  d,4.--\ff a,8-. d,4-- e,4-- | % 32
 \bar "|." } >>
\new StaffGroup << \new Staff \with { instrumentName = "Timp." } { \clef "bass" \time 4/4 \mark \default d,4.--\mf^\markup { \italic "light and bouncy" } d,8-. r2 | % 1
  d,4.-- d,8-. d,4.-- r8 | % 2
  d,4.-- d,8-. r2 | % 3
  a,4.-- a,8-. a,4.-- r8 | % 4
  d,4.-- d,8-. r2 | % 5
  d,4.-- d,8-. d,4.-- r8 | % 6
  d,4.-- d,8-. r2 | % 7
  a,4.-- a,8-. a,4.-- r8 | % 8
  \break
  \mark \default f,4.--\mp^\markup { \italic "sing" } f,8-. r2 | % 9
  f,4.-- f,8-. f,4.-- r8 | % 10
  c4.-- c8-. r2 | % 11
  f,4.-- f,8-. f,4.-- r8 | % 12
  f,4.--\< f,8-. r2 | % 13
  f,4.-- f,8-. f,4.-- r8 | % 14
  c4.-- c8-. r2 | % 15
  f,4.--\! f,8-. f,4.-- r8 | % 16
  \break
  \mark \default d,4.--\f d,8-. r2 | % 17
  d,4.-- d,8-. d,4.-- r8 | % 18
  d,4.-- d,8-. r2 | % 19
  a,4.-- a,8-. a,4.-- r8 | % 20
  d,4.-- d,8-. r2 | % 21
  d,4.-- d,8-. d,4.-- r8 | % 22
  d,4.-- d,8-. r2 | % 23
  a,4.-- a,8-. a,4.-- r8 | % 24
  \break
  \mark \default d,4.--^\markup { \italic "brighter" } d,8-. r2 | % 25
  d,4.-- d,8-. d,4.-- r8 | % 26
  d,4.-- d,8-. r2 | % 27
  a,4.-- a,8-. a,4.-- r8 | % 28
  d,4.-- d,8-. r2 | % 29
  d,4.-- d,8-. d,4.-- r8 | % 30
  a,4.-- a,8-. r2 | % 31
  d,4.--\ff d,8-. d,4.-- r8 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Mal." } { \clef "treble" \time 4/4 \key d \minor \mark \default r8 d''8-.\mf^\markup { \italic "light and bouncy" } r8 f''8-. r8 d''8-. r8 a''8-. | % 1
  r8 f''8-. r8 d''8-. r4 a''8-. f''8-. | % 2
  r8 bes'8-. r8 d''8-. r8 bes'8-. r8 g''8-. | % 3
  r8 cis''8-. r8 a'8-. r4 e''8-. cis''8-. | % 4
  r8 d''8-. r8 f''8-. r8 d''8-. r8 a''8-. | % 5
  r8 f''8-. r8 d''8-. r4 bes''8-. f''8-. | % 6
  r8 bes'8-. r8 d''8-. r8 bes'8-. r8 g''8-. | % 7
  r8 cis''8-. r8 a'8-. r4 e''8-. cis''8-. | % 8
  \break
  \key f \major \mark \default r8 c''8-.\mp^\markup { \italic "sing" } r8 f''8-. r8 c''8-. r8 a''8-. | % 9
  r8 f''8-. r8 d''8-. r4 bes''8-. f''8-. | % 10
  r8 bes'8-. r8 c''8-. r8 bes'8-. r8 e''8-. | % 11
  r8 f''8-. r8 c''8-. r4 a''8-. f''8-. | % 12
  r8 d''8-.\< r8 f''8-. r8 d''8-. r8 a''8-. | % 13
  r8 d''8-. r8 bes'8-. r4 g''8-. d''8-. | % 14
  r8 bes'8-. r8 c''8-. r8 bes'8-. r8 e''8-. | % 15
  r8 f''8-.\! r8 c''8-. r4 a''8-. f''8-. | % 16
  \break
  \key d \minor \mark \default r8 d''8-.\f r8 f''8-. r8 d''8-. r8 a''8-. | % 17
  r8 f''8-. r8 d''8-. r4 a''8-. f''8-. | % 18
  r8 bes'8-. r8 d''8-. r8 bes'8-. r8 g''8-. | % 19
  r8 cis''8-. r8 a'8-. r4 e''8-. cis''8-. | % 20
  r8 d''8-. r8 f''8-. r8 d''8-. r8 a''8-. | % 21
  r8 f''8-. r8 d''8-. r4 bes''8-. f''8-. | % 22
  r8 bes'8-. r8 d''8-. r8 bes'8-. r8 g''8-. | % 23
  r8 cis''8-. r8 a'8-. r4 e''8-. cis''8-. | % 24
  \break
  \key d \major \mark \default r8 a'8-.^\markup { \italic "brighter" } r8 d''8-. r8 a'8-. r8 fis''8-. | % 25
  r8 d''8-. r8 b'8-. r4 fis''8-. d''8-. | % 26
  r8 b'8-. r8 d''8-. r8 b'8-. r8 g''8-. | % 27
  r8 cis''8-. r8 a'8-. r4 e''8-. cis''8-. | % 28
  r8 a'8-. r8 d''8-. r8 a'8-. r8 fis''8-. | % 29
  r8 e''8-. r8 b'8-. r4 g''8-. e''8-. | % 30
  r8 a'8-. r8 cis''8-. r8 a'8-. r8 e''8-. | % 31
  r8 d''8-.\ff r8 a'8-. r4 fis''8-. d''8-. | % 32
 \bar "|." }
\new DrumStaff \with { instrumentName = "S.D." \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table #'((snare default #f 0) (sidestick cross #f 0))) \override Clef.stencil = ##f } \drummode { \time 4/4 \mark \default ss8\mf^\markup { \italic "light and bouncy" } r4 ss8 r4 ss8 r8 | % 1
  r4 ss8 r8 ss8 r4. | % 2
  ss8 r4 ss8 r4 ss8 r8 | % 3
  r4 ss8 r8 ss8 r4 sn16 sn16-> | % 4
  ss8 r4 ss8 r4 ss8 r8 | % 5
  r4 ss8 r8 ss8 r4. | % 6
  ss8 r4 ss8 r4 ss8 r8 | % 7
  r4 ss8 r8 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 8
  \break
  \mark \default ss8\mp^\markup { \italic "sing" } r4 ss8 r4 ss8 r8 | % 9
  r4 ss8 r8 ss8 r4. | % 10
  ss8 r4 ss8 r4 ss8 r8 | % 11
  r4 ss8 r8 ss8 r4 sn16 sn16-> | % 12
  ss8\< r4 ss8 r4 ss8 r8 | % 13
  r4 ss8 r8 ss8 r4. | % 14
  ss8 r4 ss8 r4 ss8 r8 | % 15
  r4 ss8\! r8 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 16
  \break
  \mark \default ss8\f r4 ss8 r4 ss8 r8 | % 17
  r4 ss8 r8 ss8 r4. | % 18
  ss8 r4 ss8 r4 ss8 r8 | % 19
  r4 ss8 r8 ss8 r4 sn16 sn16-> | % 20
  ss8 r4 ss8 r4 ss8 r8 | % 21
  r4 ss8 r8 ss8 r4. | % 22
  ss8 r4 ss8 r4 ss8 r8 | % 23
  r4 ss8 r8 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 24
  \break
  \mark \default ss8^\markup { \italic "brighter" } r4 ss8 r4 ss8 r8 | % 25
  r4 ss8 r8 ss8 r4. | % 26
  ss8 r4 ss8 r4 ss8 r8 | % 27
  r4 ss8 r8 ss8 r4 sn16 sn16-> | % 28
  ss8 r4 ss8 r4 ss8 r8 | % 29
  r4 ss8 r8 ss8 r4. | % 30
  ss8 r4 ss8 r4 ss8 r8 | % 31
  r4 ss8\ff r8 ss8 r4 sn16 sn16-> | % 32
 \bar "|." }
\new DrumStaff \with { instrumentName = "B.D./Aux" \override StaffSymbol.line-positions = #'(-1 1) drumStyleTable = #(alist->hash-table #'((bassdrum default #f -1) (crashcymbal cross #f 1) (ridecymbal cross #f 1))) \override Clef.stencil = ##f } \drummode { \time 4/4 \mark \default bd4\mf^\markup { \italic "light and bouncy" } r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 1
  bd4 r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 2
  bd4 r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 3
  bd4 r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 4
  bd4 r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 5
  bd4 r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 6
  bd4 r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 7
  bd4 r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 8
  \break
  \mark \default <bd cymc>4->\mp^\markup { \italic "sing" } r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 9
  bd4 r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 10
  bd4 r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 11
  bd4 r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 12
  bd4\< r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 13
  bd4 r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 14
  bd4 r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 15
  bd4\! r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 16
  \break
  \mark \default <bd cymc>4->\f r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 17
  bd4 r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 18
  bd4 r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 19
  bd4 r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 20
  bd4 r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 21
  bd4 r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 22
  bd4 r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 23
  bd4 r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 24
  \break
  \mark \default <bd cymc>4->^\markup { \italic "brighter" } r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 25
  bd4 r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 26
  bd4 r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 27
  bd4 r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 28
  bd4 r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 29
  bd4 r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 30
  bd4 r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 31
  <bd cymc>4->\ff r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 32
 \bar "|." } >> >> } }

\bookpart { \header { title = "No. 1"  footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \header { piece = "No. 1" opus = "Swing the eighth notes, long then short, over a relaxed, steady quarter-note pulse. Phrase the bridge softly and build into the last section." } << \new StaffGroup << \new Staff \with { instrumentName = "Fl. 1" } { \clef "treble" \time 4/4 \key c \minor \tempo "Medium swing" 4 = 108 \mark \default c'4\mf^\markup { \italic "swing eighths" } ees'8 f'8 g'2 | % 1
  g'4 aes'8 g'8 ees'2 | % 2
  f'4 aes'8 c''8 aes'4 f'4 | % 3
  ees'2 g'4 r4 | % 4
  aes'4 c''8 ees''8 c''2 | % 5
  d''4 c''8 b'8 g'2 | % 6
  ees'4 g'4 c''2 | % 7
  b'4 g'4 d'2 | % 8
  \break
  \mark \default c'4 ees'8 f'8 g'2 | % 9
  g'4 aes'8 g'8 ees'2 | % 10
  f'4 aes'8 c''8 aes'4 f'4 | % 11
  ees'2 g'4 r4 | % 12
  aes'4 c''8 ees''8 c''2 | % 13
  d''4 c''8 b'8 g'2 | % 14
  ees'4 g'4 c''2 | % 15
  b'4 g'4 d'2 | % 16
  \break
  \key ees \major \mark \default r4 bes''4-.\mp^\markup { \italic "bridge" } r4 bes''4-. | % 17
  r4 c'''4-. r4 c'''4-. | % 18
  r4 g''4-. r4 g''4-. | % 19
  r4 aes''4-. r4 aes''4-. | % 20
  r4 aes''4-.\< r4 aes''4-. | % 21
  r4 aes''4-. r4 aes''4-. | % 22
  r4 bes''4-. r4 bes''4-. | % 23
  r4 b''4-.\! r4 b''4-. | % 24
  \break
  \key c \minor \mark \default c'4\f ees'8 f'8 g'2 | % 25
  g'4 aes'8 g'8 ees'2 | % 26
  f'4 aes'8 c''8 aes'4 f'4 | % 27
  ees'2 g'4 r4 | % 28
  aes'4 c''8 ees''8 c''2 | % 29
  d''4 c''8 b'8 g'2 | % 30
  b'4^\markup { \italic "rit." } g'4 f'4 d'4 | % 31
  c'2\mf r2 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Fl. 2" } { \clef "treble" \time 4/4 \key c \minor \mark \default r4 ees''4-.\mf^\markup { \italic "swing eighths" } r4 ees''4-. | % 1
  ees''4.-- ees''8-. r2 | % 2
  r4 c''4-. r4 c''4-. | % 3
  c''4.-- c''8-. r2 | % 4
  r4 c''4-. r4 c''4-. | % 5
  b'4.-- b'8-. r2 | % 6
  r4 c''4-. r4 c''4-. | % 7
  d''4.-- d''8-. r2 | % 8
  \break
  \mark \default r4 ees''4-. r4 ees''4-. | % 9
  ees''4.-- ees''8-. r2 | % 10
  r4 c''4-. r4 c''4-. | % 11
  c''4.-- c''8-. r2 | % 12
  r4 c''4-. r4 c''4-. | % 13
  b'4.-- b'8-. r2 | % 14
  r4 c''4-. r4 c''4-. | % 15
  d''4.-- d''8-. r2 | % 16
  \break
  \key ees \major \mark \default g'4\mp^\markup { \italic "bridge" } bes'4 ees''2 | % 17
  aes'4 c''4 ees''2 | % 18
  bes'4 g'4 ees'2 | % 19
  f'4 aes'4 bes'2 | % 20
  f'4\< aes'4 c''2 | % 21
  bes'4 aes'4 f'2 | % 22
  g'4 bes'4 ees''4 bes'4 | % 23
  g'4\! b'4 d''2 | % 24
  \break
  \key c \minor \mark \default r4 ees''4-.\f r4 ees''4-. | % 25
  ees''4.-- ees''8-. r2 | % 26
  r4 c''4-. r4 c''4-. | % 27
  c''4.-- c''8-. r2 | % 28
  r4 c''4-. r4 c''4-. | % 29
  b'4.-- b'8-. r2 | % 30
  r4 d''4-.^\markup { \italic "rit." } r4 d''4-. | % 31
  ees''4.--\mf ees''8-. r2 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Ob. 1" } { \clef "treble" \time 4/4 \key c \minor \mark \default c'4\mf^\markup { \italic "swing eighths" } ees'8 f'8 g'2 | % 1
  g'4 aes'8 g'8 ees'2 | % 2
  f'4 aes'8 c''8 aes'4 f'4 | % 3
  ees'2 g'4 r4 | % 4
  aes'4 c''8 ees''8 c''2 | % 5
  d''4 c''8 b'8 g'2 | % 6
  ees'4 g'4 c''2 | % 7
  b'4 g'4 d'2 | % 8
  \break
  \mark \default c'4 ees'8 f'8 g'2 | % 9
  g'4 aes'8 g'8 ees'2 | % 10
  f'4 aes'8 c''8 aes'4 f'4 | % 11
  ees'2 g'4 r4 | % 12
  aes'4 c''8 ees''8 c''2 | % 13
  d''4 c''8 b'8 g'2 | % 14
  ees'4 g'4 c''2 | % 15
  b'4 g'4 d'2 | % 16
  \break
  \key ees \major \mark \default r4 bes'4-.\mp^\markup { \italic "bridge" } r4 bes'4-. | % 17
  r4 c''4-. r4 c''4-. | % 18
  r4 g'4-. r4 g'4-. | % 19
  r4 aes'4-. r4 aes'4-. | % 20
  r4 aes'4-.\< r4 aes'4-. | % 21
  r4 aes'4-. r4 aes'4-. | % 22
  r4 bes'4-. r4 bes'4-. | % 23
  r4 b'4-.\! r4 b'4-. | % 24
  \break
  \key c \minor \mark \default c'4\f ees'8 f'8 g'2 | % 25
  g'4 aes'8 g'8 ees'2 | % 26
  f'4 aes'8 c''8 aes'4 f'4 | % 27
  ees'2 g'4 r4 | % 28
  aes'4 c''8 ees''8 c''2 | % 29
  d''4 c''8 b'8 g'2 | % 30
  b'4^\markup { \italic "rit." } g'4 f'4 d'4 | % 31
  c'2\mf r2 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Ob. 2" } { \clef "treble" \time 4/4 \key c \minor \mark \default r4 ees''4-.\mf^\markup { \italic "swing eighths" } r4 ees''4-. | % 1
  ees''4.-- ees''8-. r2 | % 2
  r4 c''4-. r4 c''4-. | % 3
  c''4.-- c''8-. r2 | % 4
  r4 c''4-. r4 c''4-. | % 5
  b'4.-- b'8-. r2 | % 6
  r4 c''4-. r4 c''4-. | % 7
  d''4.-- d''8-. r2 | % 8
  \break
  \mark \default r4 ees''4-. r4 ees''4-. | % 9
  ees''4.-- ees''8-. r2 | % 10
  r4 c''4-. r4 c''4-. | % 11
  c''4.-- c''8-. r2 | % 12
  r4 c''4-. r4 c''4-. | % 13
  b'4.-- b'8-. r2 | % 14
  r4 c''4-. r4 c''4-. | % 15
  d''4.-- d''8-. r2 | % 16
  \break
  \key ees \major \mark \default g'4\mp^\markup { \italic "bridge" } bes'4 ees''2 | % 17
  aes'4 c''4 ees''2 | % 18
  bes'4 g'4 ees'2 | % 19
  f'4 aes'4 bes'2 | % 20
  f'4\< aes'4 c''2 | % 21
  bes'4 aes'4 f'2 | % 22
  g'4 bes'4 ees''4 bes'4 | % 23
  g'4\! b'4 d''2 | % 24
  \break
  \key c \minor \mark \default r4 ees'4-.\f r4 ees'4-. | % 25
  ees'4.-- ees'8-. r2 | % 26
  r4 c'4-. r4 c'4-. | % 27
  c'4.-- c'8-. r2 | % 28
  r4 c'4-. r4 c'4-. | % 29
  b4.-- b8-. r2 | % 30
  r4 d'4-.^\markup { \italic "rit." } r4 d'4-. | % 31
  ees'4.--\mf ees'8-. r2 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bsn. 1" } { \clef "bass" \time 4/4 \key c \minor \mark \default r4 g4-.\mf^\markup { \italic "swing eighths" } r4 g4-. | % 1
  g4.-- g8-. r2 | % 2
  r4 aes4-. r4 aes4-. | % 3
  g4.-- g8-. r2 | % 4
  r4 aes4-. r4 aes4-. | % 5
  f4.-- f8-. r2 | % 6
  r4 ees4-. r4 ees4-. | % 7
  f4.-- f8-. r2 | % 8
  \break
  \mark \default r4 g4-. r4 g4-. | % 9
  g4.-- g8-. r2 | % 10
  r4 aes4-. r4 aes4-. | % 11
  g4.-- g8-. r2 | % 12
  r4 aes4-. r4 aes4-. | % 13
  f4.-- f8-. r2 | % 14
  r4 ees4-. r4 ees4-. | % 15
  f4.-- f8-. r2 | % 16
  \break
  \key ees \major \mark \default r4 ees4-.\mp^\markup { \italic "bridge" } r4 ees4-. | % 17
  r4 ees4-. r4 ees4-. | % 18
  r4 ees4-. r4 ees4-. | % 19
  r4 d4-. r4 d4-. | % 20
  r4 c4-.\< r4 c4-. | % 21
  r4 d4-. r4 d4-. | % 22
  r4 ees4-. r4 ees4-. | % 23
  r4 f4-.\! r4 f4-. | % 24
  \break
  \key c \minor \mark \default r4 g4-.\f r4 g4-. | % 25
  g4.-- g8-. r2 | % 26
  r4 aes4-. r4 aes4-. | % 27
  g4.-- g8-. r2 | % 28
  r4 aes4-. r4 aes4-. | % 29
  f4.-- f8-. r2 | % 30
  r4 f4-.^\markup { \italic "rit." } r4 f4-. | % 31
  ees4.--\mf ees8-. r2 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bsn. 2" } { \clef "bass" \time 4/4 \key c \minor \mark \default c,4--\mf^\markup { \italic "swing eighths" } ees,4-- g,4-- d,4-- | % 1
  c,4-- g,4-- c4-- d,4-- | % 2
  f,4-- aes,4-- c,4-- g,4-- | % 3
  c4-- g,4-- c4-- c4-- | % 4
  aes,4-- c4-- ees,4-- bes,4-- | % 5
  g,4-- d,4-- g,4-- aes,4-- | % 6
  c4-- ees,4-- g,4-- c4-- | % 7
  g,4-- d,4-- g,4-- d,4-- | % 8
  \break
  \mark \default c,4-- ees,4-- g,4-- d,4-- | % 9
  c,4-- g,4-- c4-- d,4-- | % 10
  f,4-- aes,4-- c,4-- g,4-- | % 11
  c4-- g,4-- c4-- c4-- | % 12
  aes,4-- c4-- ees,4-- bes,4-- | % 13
  g,4-- d,4-- g,4-- aes,4-- | % 14
  c4-- ees,4-- g,4-- c4-- | % 15
  g,4-- d,4-- g,4-- d,4-- | % 16
  \break
  \key ees \major \mark \default ees,4--\mp^\markup { \italic "bridge" } g,4-- bes,4-- f,4-- | % 17
  aes,4-- ees,4-- aes,4-- bes,4-- | % 18
  ees,4-- g,4-- bes,4-- f,4-- | % 19
  bes,4-- f,4-- bes,4-- c4-- | % 20
  f,4--\< aes,4-- c,4-- g,4-- | % 21
  bes,4-- f,4-- bes,4-- c4-- | % 22
  ees,4-- g,4-- bes,4-- f,4-- | % 23
  g,4--\! d,4-- g,4-- d,4-- | % 24
  \break
  \key c \minor \mark \default c,4--\f ees,4-- g,4-- d,4-- | % 25
  c,4-- g,4-- c4-- d,4-- | % 26
  f,4-- aes,4-- c,4-- g,4-- | % 27
  c4-- g,4-- c4-- c4-- | % 28
  aes,4-- c4-- ees,4-- bes,4-- | % 29
  g,4-- d,4-- g,4-- aes,4-- | % 30
  g,4--^\markup { \italic "rit." } b,4-- d,4-- aes,4-- | % 31
  c4--\mf g,4-- c4-- g,4-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 1" } { \clef "treble" \time 4/4 \key c \minor \mark \default c'4\mf^\markup { \italic "swing eighths" } ees'8 f'8 g'2 | % 1
  g'4 aes'8 g'8 ees'2 | % 2
  f'4 aes'8 c''8 aes'4 f'4 | % 3
  ees'2 g'4 r4 | % 4
  aes'4 c''8 ees''8 c''2 | % 5
  d''4 c''8 b'8 g'2 | % 6
  ees'4 g'4 c''2 | % 7
  b'4 g'4 d'2 | % 8
  \break
  \mark \default c'4 ees'8 f'8 g'2 | % 9
  g'4 aes'8 g'8 ees'2 | % 10
  f'4 aes'8 c''8 aes'4 f'4 | % 11
  ees'2 g'4 r4 | % 12
  aes'4 c''8 ees''8 c''2 | % 13
  d''4 c''8 b'8 g'2 | % 14
  ees'4 g'4 c''2 | % 15
  b'4 g'4 d'2 | % 16
  \break
  \key ees \major \mark \default r4 bes'4-.\mp^\markup { \italic "bridge" } r4 bes'4-. | % 17
  r4 c''4-. r4 c''4-. | % 18
  r4 g'4-. r4 g'4-. | % 19
  r4 aes'4-. r4 aes'4-. | % 20
  r4 aes'4-.\< r4 aes'4-. | % 21
  r4 aes'4-. r4 aes'4-. | % 22
  r4 bes'4-. r4 bes'4-. | % 23
  r4 b'4-.\! r4 b'4-. | % 24
  \break
  \key c \minor \mark \default c'4\f ees'8 f'8 g'2 | % 25
  g'4 aes'8 g'8 ees'2 | % 26
  f'4 aes'8 c''8 aes'4 f'4 | % 27
  ees'2 g'4 r4 | % 28
  aes'4 c''8 ees''8 c''2 | % 29
  d''4 c''8 b'8 g'2 | % 30
  b'4^\markup { \italic "rit." } g'4 f'4 d'4 | % 31
  c'2\mf r2 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 2" } { \clef "treble" \time 4/4 \key c \minor \mark \default r4 ees''4-.\mf^\markup { \italic "swing eighths" } r4 ees''4-. | % 1
  ees''4.-- ees''8-. r2 | % 2
  r4 c''4-. r4 c''4-. | % 3
  c''4.-- c''8-. r2 | % 4
  r4 c''4-. r4 c''4-. | % 5
  b'4.-- b'8-. r2 | % 6
  r4 c''4-. r4 c''4-. | % 7
  d''4.-- d''8-. r2 | % 8
  \break
  \mark \default r4 ees''4-. r4 ees''4-. | % 9
  ees''4.-- ees''8-. r2 | % 10
  r4 c''4-. r4 c''4-. | % 11
  c''4.-- c''8-. r2 | % 12
  r4 c''4-. r4 c''4-. | % 13
  b'4.-- b'8-. r2 | % 14
  r4 c''4-. r4 c''4-. | % 15
  d''4.-- d''8-. r2 | % 16
  \break
  \key ees \major \mark \default r4 ees'4-.\mp^\markup { \italic "bridge" } r4 ees'4-. | % 17
  r4 ees'4-. r4 ees'4-. | % 18
  r4 ees'4-. r4 ees'4-. | % 19
  r4 d'4-. r4 d'4-. | % 20
  r4 c'4-.\< r4 c'4-. | % 21
  r4 d'4-. r4 d'4-. | % 22
  r4 ees'4-. r4 ees'4-. | % 23
  r4 f'4-.\! r4 f'4-. | % 24
  \break
  \key c \minor \mark \default r4 ees''4-.\f r4 ees''4-. | % 25
  ees''4.-- ees''8-. r2 | % 26
  r4 c''4-. r4 c''4-. | % 27
  c''4.-- c''8-. r2 | % 28
  r4 c''4-. r4 c''4-. | % 29
  b'4.-- b'8-. r2 | % 30
  r4 d''4-.^\markup { \italic "rit." } r4 d''4-. | % 31
  ees''4.--\mf ees''8-. r2 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 3" } { \clef "treble" \time 4/4 \key c \minor \mark \default r4 g4-.\mf^\markup { \italic "swing eighths" } r4 g4-. | % 1
  g4.-- g8-. r2 | % 2
  r4 aes4-. r4 aes4-. | % 3
  g4.-- g8-. r2 | % 4
  r4 aes4-. r4 aes4-. | % 5
  f4.-- f8-. r2 | % 6
  r4 ees4-. r4 ees4-. | % 7
  f4.-- f8-. r2 | % 8
  \break
  \mark \default r4 g4-. r4 g4-. | % 9
  g4.-- g8-. r2 | % 10
  r4 aes4-. r4 aes4-. | % 11
  g4.-- g8-. r2 | % 12
  r4 aes4-. r4 aes4-. | % 13
  f4.-- f8-. r2 | % 14
  r4 ees4-. r4 ees4-. | % 15
  f4.-- f8-. r2 | % 16
  \break
  \key ees \major \mark \default g4\mp^\markup { \italic "bridge" } bes4 ees'2 | % 17
  aes4 c'4 ees'2 | % 18
  bes4 g4 ees2 | % 19
  f4 aes4 bes2 | % 20
  f4\< aes4 c'2 | % 21
  bes4 aes4 f2 | % 22
  g4 bes4 ees'4 bes4 | % 23
  g4\! b4 d'2 | % 24
  \break
  \key c \minor \mark \default r4 g4-.\f r4 g4-. | % 25
  g4.-- g8-. r2 | % 26
  r4 aes4-. r4 aes4-. | % 27
  g4.-- g8-. r2 | % 28
  r4 aes4-. r4 aes4-. | % 29
  f4.-- f8-. r2 | % 30
  r4 f4-.^\markup { \italic "rit." } r4 f4-. | % 31
  ees4.--\mf ees8-. r2 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "B. Cl." } { \clef "bass" \time 4/4 \key c \minor \mark \default r4 g4-.\mf^\markup { \italic "swing eighths" } r4 g4-. | % 1
  g4.-- g8-. r2 | % 2
  r4 aes4-. r4 aes4-. | % 3
  g4.-- g8-. r2 | % 4
  r4 aes4-. r4 aes4-. | % 5
  f4.-- f8-. r2 | % 6
  r4 ees4-. r4 ees4-. | % 7
  f4.-- f8-. r2 | % 8
  \break
  \mark \default r4 g4-. r4 g4-. | % 9
  g4.-- g8-. r2 | % 10
  r4 aes4-. r4 aes4-. | % 11
  g4.-- g8-. r2 | % 12
  r4 aes4-. r4 aes4-. | % 13
  f4.-- f8-. r2 | % 14
  r4 ees4-. r4 ees4-. | % 15
  f4.-- f8-. r2 | % 16
  \break
  \key ees \major \mark \default r4 ees4-.\mp^\markup { \italic "bridge" } r4 ees4-. | % 17
  r4 ees4-. r4 ees4-. | % 18
  r4 ees4-. r4 ees4-. | % 19
  r4 d4-. r4 d4-. | % 20
  r4 c4-.\< r4 c4-. | % 21
  r4 d4-. r4 d4-. | % 22
  r4 ees4-. r4 ees4-. | % 23
  r4 f4-.\! r4 f4-. | % 24
  \break
  \key c \minor \mark \default r4 g4-.\f r4 g4-. | % 25
  g4.-- g8-. r2 | % 26
  r4 aes4-. r4 aes4-. | % 27
  g4.-- g8-. r2 | % 28
  r4 aes4-. r4 aes4-. | % 29
  f4.-- f8-. r2 | % 30
  r4 f4-.^\markup { \italic "rit." } r4 f4-. | % 31
  ees4.--\mf ees8-. r2 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "A. Sx. 1" } { \clef "treble" \time 4/4 \key c \minor \mark \default r4 ees''4-.\mf^\markup { \italic "swing eighths" } r4 ees''4-. | % 1
  ees''4.-- ees''8-. r2 | % 2
  r4 c''4-. r4 c''4-. | % 3
  c''4.-- c''8-. r2 | % 4
  r4 c''4-. r4 c''4-. | % 5
  b'4.-- b'8-. r2 | % 6
  r4 c''4-. r4 c''4-. | % 7
  d''4.-- d''8-. r2 | % 8
  \break
  \mark \default r4 ees''4-. r4 ees''4-. | % 9
  ees''4.-- ees''8-. r2 | % 10
  r4 c''4-. r4 c''4-. | % 11
  c''4.-- c''8-. r2 | % 12
  r4 c''4-. r4 c''4-. | % 13
  b'4.-- b'8-. r2 | % 14
  r4 c''4-. r4 c''4-. | % 15
  d''4.-- d''8-. r2 | % 16
  \break
  \key ees \major \mark \default r4 ees'4-.\mp^\markup { \italic "bridge" } r4 ees'4-. | % 17
  r4 ees'4-. r4 ees'4-. | % 18
  r4 ees'4-. r4 ees'4-. | % 19
  r4 d'4-. r4 d'4-. | % 20
  r4 c'4-.\< r4 c'4-. | % 21
  r4 d'4-. r4 d'4-. | % 22
  r4 ees'4-. r4 ees'4-. | % 23
  r4 f'4-.\! r4 f'4-. | % 24
  \break
  \key c \minor \mark \default r4 ees''4-.\f r4 ees''4-. | % 25
  ees''4.-- ees''8-. r2 | % 26
  r4 c''4-. r4 c''4-. | % 27
  c''4.-- c''8-. r2 | % 28
  r4 c''4-. r4 c''4-. | % 29
  b'4.-- b'8-. r2 | % 30
  r4 d''4-.^\markup { \italic "rit." } r4 d''4-. | % 31
  ees''4.--\mf ees''8-. r2 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "A. Sx. 2" } { \clef "treble" \time 4/4 \key c \minor \mark \default r4 g'4-.\mf^\markup { \italic "swing eighths" } r4 g'4-. | % 1
  g'4.-- g'8-. r2 | % 2
  r4 aes'4-. r4 aes'4-. | % 3
  g'4.-- g'8-. r2 | % 4
  r4 aes'4-. r4 aes'4-. | % 5
  f'4.-- f'8-. r2 | % 6
  r4 ees'4-. r4 ees'4-. | % 7
  f'4.-- f'8-. r2 | % 8
  \break
  \mark \default r4 g'4-. r4 g'4-. | % 9
  g'4.-- g'8-. r2 | % 10
  r4 aes'4-. r4 aes'4-. | % 11
  g'4.-- g'8-. r2 | % 12
  r4 aes'4-. r4 aes'4-. | % 13
  f'4.-- f'8-. r2 | % 14
  r4 ees'4-. r4 ees'4-. | % 15
  f'4.-- f'8-. r2 | % 16
  \break
  \key ees \major \mark \default r4 bes4-.\mp^\markup { \italic "bridge" } r4 bes4-. | % 17
  r4 c'4-. r4 c'4-. | % 18
  r4 g4-. r4 g4-. | % 19
  r4 aes4-. r4 aes4-. | % 20
  r4 aes4-.\< r4 aes4-. | % 21
  r4 aes4-. r4 aes4-. | % 22
  r4 bes4-. r4 bes4-. | % 23
  r4 b4-.\! r4 b4-. | % 24
  \break
  \key c \minor \mark \default r4 g'4-.\f r4 g'4-. | % 25
  g'4.-- g'8-. r2 | % 26
  r4 aes'4-. r4 aes'4-. | % 27
  g'4.-- g'8-. r2 | % 28
  r4 aes'4-. r4 aes'4-. | % 29
  f'4.-- f'8-. r2 | % 30
  r4 f'4-.^\markup { \italic "rit." } r4 f'4-. | % 31
  ees'4.--\mf ees'8-. r2 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "T. Sx." } { \clef "treble_8" \time 4/4 \key c \minor \mark \default r4 g4-.\mf^\markup { \italic "swing eighths" } r4 g4-. | % 1
  g4.-- g8-. r2 | % 2
  r4 aes4-. r4 aes4-. | % 3
  g4.-- g8-. r2 | % 4
  r4 aes4-. r4 aes4-. | % 5
  f4.-- f8-. r2 | % 6
  r4 ees4-. r4 ees4-. | % 7
  f4.-- f8-. r2 | % 8
  \break
  \mark \default r4 g4-. r4 g4-. | % 9
  g4.-- g8-. r2 | % 10
  r4 aes4-. r4 aes4-. | % 11
  g4.-- g8-. r2 | % 12
  r4 aes4-. r4 aes4-. | % 13
  f4.-- f8-. r2 | % 14
  r4 ees4-. r4 ees4-. | % 15
  f4.-- f8-. r2 | % 16
  \break
  \key ees \major \mark \default r4 ees'4-.\mp^\markup { \italic "bridge" } r4 ees'4-. | % 17
  r4 ees'4-. r4 ees'4-. | % 18
  r4 ees'4-. r4 ees'4-. | % 19
  r4 d'4-. r4 d'4-. | % 20
  r4 c'4-.\< r4 c'4-. | % 21
  r4 d'4-. r4 d'4-. | % 22
  r4 ees'4-. r4 ees'4-. | % 23
  r4 f'4-.\! r4 f'4-. | % 24
  \break
  \key c \minor \mark \default r4 g4-.\f r4 g4-. | % 25
  g4.-- g8-. r2 | % 26
  r4 aes4-. r4 aes4-. | % 27
  g4.-- g8-. r2 | % 28
  r4 aes4-. r4 aes4-. | % 29
  f4.-- f8-. r2 | % 30
  r4 f4-.^\markup { \italic "rit." } r4 f4-. | % 31
  ees4.--\mf ees8-. r2 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "B. Sx." } { \clef "bass" \time 4/4 \key c \minor \mark \default c4--\mf^\markup { \italic "swing eighths" } ees4-- g4-- d4-- | % 1
  c4-- g4-- c'4-- d4-- | % 2
  f4-- aes4-- c4-- g4-- | % 3
  c'4-- g4-- c'4-- c'4-- | % 4
  aes4-- c'4-- ees4-- bes4-- | % 5
  g4-- d4-- g4-- aes4-- | % 6
  c'4-- ees4-- g4-- c'4-- | % 7
  g4-- d4-- g4-- d4-- | % 8
  \break
  \mark \default c4-- ees4-- g4-- d4-- | % 9
  c4-- g4-- c'4-- d4-- | % 10
  f4-- aes4-- c4-- g4-- | % 11
  c'4-- g4-- c'4-- c'4-- | % 12
  aes4-- c'4-- ees4-- bes4-- | % 13
  g4-- d4-- g4-- aes4-- | % 14
  c'4-- ees4-- g4-- c'4-- | % 15
  g4-- d4-- g4-- d4-- | % 16
  \break
  \key ees \major \mark \default ees4--\mp^\markup { \italic "bridge" } g4-- bes4-- f4-- | % 17
  aes4-- ees4-- aes4-- bes4-- | % 18
  ees4-- g4-- bes4-- f4-- | % 19
  bes4-- f4-- bes4-- c'4-- | % 20
  f4--\< aes4-- c4-- g4-- | % 21
  bes4-- f4-- bes4-- c'4-- | % 22
  ees4-- g4-- bes4-- f4-- | % 23
  g4--\! d4-- g4-- d4-- | % 24
  \break
  \key c \minor \mark \default c4--\f ees4-- g4-- d4-- | % 25
  c4-- g4-- c'4-- d4-- | % 26
  f4-- aes4-- c4-- g4-- | % 27
  c'4-- g4-- c'4-- c'4-- | % 28
  aes4-- c'4-- ees4-- bes4-- | % 29
  g4-- d4-- g4-- aes4-- | % 30
  g4--^\markup { \italic "rit." } b4-- d4-- aes4-- | % 31
  c'4--\mf g4-- c'4-- g4-- | % 32
 \bar "|." } >>
\new StaffGroup << \new Staff \with { instrumentName = "Tpt. 1" } { \clef "treble" \time 4/4 \key c \minor \mark \default c'4\mf^\markup { \italic "swing eighths" } ees'8 f'8 g'2 | % 1
  g'4 aes'8 g'8 ees'2 | % 2
  f'4 aes'8 c''8 aes'4 f'4 | % 3
  ees'2 g'4 r4 | % 4
  aes'4 c''8 ees''8 c''2 | % 5
  d''4 c''8 b'8 g'2 | % 6
  ees'4 g'4 c''2 | % 7
  b'4 g'4 d'2 | % 8
  \break
  \mark \default c'4 ees'8 f'8 g'2 | % 9
  g'4 aes'8 g'8 ees'2 | % 10
  f'4 aes'8 c''8 aes'4 f'4 | % 11
  ees'2 g'4 r4 | % 12
  aes'4 c''8 ees''8 c''2 | % 13
  d''4 c''8 b'8 g'2 | % 14
  ees'4 g'4 c''2 | % 15
  b'4 g'4 d'2 | % 16
  \break
  \key ees \major \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \key c \minor \mark \default c'4\f ees'8 f'8 g'2 | % 25
  g'4 aes'8 g'8 ees'2 | % 26
  f'4 aes'8 c''8 aes'4 f'4 | % 27
  ees'2 g'4 r4 | % 28
  aes'4 c''8 ees''8 c''2 | % 29
  d''4 c''8 b'8 g'2 | % 30
  b'4^\markup { \italic "rit." } g'4 f'4 d'4 | % 31
  c'2\mf r2 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tpt. 2" } { \clef "treble" \time 4/4 \key c \minor \mark \default r4 ees''4-.\mf^\markup { \italic "swing eighths" } r4 ees''4-. | % 1
  ees''4.-- ees''8-. r2 | % 2
  r4 c''4-. r4 c''4-. | % 3
  c''4.-- c''8-. r2 | % 4
  r4 c''4-. r4 c''4-. | % 5
  b'4.-- b'8-. r2 | % 6
  r4 c''4-. r4 c''4-. | % 7
  d''4.-- d''8-. r2 | % 8
  \break
  \mark \default r4 ees''4-. r4 ees''4-. | % 9
  ees''4.-- ees''8-. r2 | % 10
  r4 c''4-. r4 c''4-. | % 11
  c''4.-- c''8-. r2 | % 12
  r4 c''4-. r4 c''4-. | % 13
  b'4.-- b'8-. r2 | % 14
  r4 c''4-. r4 c''4-. | % 15
  d''4.-- d''8-. r2 | % 16
  \break
  \key ees \major \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \key c \minor \mark \default r4 ees''4-.\f r4 ees''4-. | % 25
  ees''4.-- ees''8-. r2 | % 26
  r4 c''4-. r4 c''4-. | % 27
  c''4.-- c''8-. r2 | % 28
  r4 c''4-. r4 c''4-. | % 29
  b'4.-- b'8-. r2 | % 30
  r4 d''4-.^\markup { \italic "rit." } r4 d''4-. | % 31
  ees''4.--\mf ees''8-. r2 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tpt. 3" } { \clef "treble" \time 4/4 \key c \minor \mark \default r4 g'4-.\mf^\markup { \italic "swing eighths" } r4 g'4-. | % 1
  g'4.-- g'8-. r2 | % 2
  r4 aes'4-. r4 aes'4-. | % 3
  g'4.-- g'8-. r2 | % 4
  r4 aes'4-. r4 aes'4-. | % 5
  f'4.-- f'8-. r2 | % 6
  r4 ees'4-. r4 ees'4-. | % 7
  f'4.-- f'8-. r2 | % 8
  \break
  \mark \default r4 g'4-. r4 g'4-. | % 9
  g'4.-- g'8-. r2 | % 10
  r4 aes'4-. r4 aes'4-. | % 11
  g'4.-- g'8-. r2 | % 12
  r4 aes'4-. r4 aes'4-. | % 13
  f'4.-- f'8-. r2 | % 14
  r4 ees'4-. r4 ees'4-. | % 15
  f'4.-- f'8-. r2 | % 16
  \break
  \key ees \major \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \key c \minor \mark \default r4 g'4-.\f r4 g'4-. | % 25
  g'4.-- g'8-. r2 | % 26
  r4 aes'4-. r4 aes'4-. | % 27
  g'4.-- g'8-. r2 | % 28
  r4 aes'4-. r4 aes'4-. | % 29
  f'4.-- f'8-. r2 | % 30
  r4 f'4-.^\markup { \italic "rit." } r4 f'4-. | % 31
  ees'4.--\mf ees'8-. r2 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Hn. 1" } { \clef "treble" \time 4/4 \key c \minor \mark \default r4 ees'4-.\mf^\markup { \italic "swing eighths" } r4 ees'4-. | % 1
  ees'4.-- ees'8-. r2 | % 2
  r4 c'4-. r4 c'4-. | % 3
  c'4.-- c'8-. r2 | % 4
  r4 c'4-. r4 c'4-. | % 5
  b4.-- b8-. r2 | % 6
  r4 c'4-. r4 c'4-. | % 7
  d'4.-- d'8-. r2 | % 8
  \break
  \mark \default r4 ees'4-. r4 ees'4-. | % 9
  ees'4.-- ees'8-. r2 | % 10
  r4 c'4-. r4 c'4-. | % 11
  c'4.-- c'8-. r2 | % 12
  r4 c'4-. r4 c'4-. | % 13
  b4.-- b8-. r2 | % 14
  r4 c'4-. r4 c'4-. | % 15
  d'4.-- d'8-. r2 | % 16
  \break
  \key ees \major \mark \default r4 ees'4-.\mp^\markup { \italic "bridge" } r4 ees'4-. | % 17
  r4 ees'4-. r4 ees'4-. | % 18
  r4 ees'4-. r4 ees'4-. | % 19
  r4 d'4-. r4 d'4-. | % 20
  r4 c'4-.\< r4 c'4-. | % 21
  r4 d'4-. r4 d'4-. | % 22
  r4 ees'4-. r4 ees'4-. | % 23
  r4 f'4-.\! r4 f'4-. | % 24
  \break
  \key c \minor \mark \default r4 ees'4-.\f r4 ees'4-. | % 25
  ees'4.-- ees'8-. r2 | % 26
  r4 c'4-. r4 c'4-. | % 27
  c'4.-- c'8-. r2 | % 28
  r4 c'4-. r4 c'4-. | % 29
  b4.-- b8-. r2 | % 30
  r4 d'4-.^\markup { \italic "rit." } r4 d'4-. | % 31
  ees'4.--\mf ees'8-. r2 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Hn. 2" } { \clef "treble" \time 4/4 \key c \minor \mark \default r4 g4-.\mf^\markup { \italic "swing eighths" } r4 g4-. | % 1
  g4.-- g8-. r2 | % 2
  r4 aes4-. r4 aes4-. | % 3
  g4.-- g8-. r2 | % 4
  r4 aes4-. r4 aes4-. | % 5
  f4.-- f8-. r2 | % 6
  r4 ees4-. r4 ees4-. | % 7
  f4.-- f8-. r2 | % 8
  \break
  \mark \default r4 g4-. r4 g4-. | % 9
  g4.-- g8-. r2 | % 10
  r4 aes4-. r4 aes4-. | % 11
  g4.-- g8-. r2 | % 12
  r4 aes4-. r4 aes4-. | % 13
  f4.-- f8-. r2 | % 14
  r4 ees4-. r4 ees4-. | % 15
  f4.-- f8-. r2 | % 16
  \break
  \key ees \major \mark \default r4 bes4-.\mp^\markup { \italic "bridge" } r4 bes4-. | % 17
  r4 c'4-. r4 c'4-. | % 18
  r4 g4-. r4 g4-. | % 19
  r4 aes4-. r4 aes4-. | % 20
  r4 aes4-.\< r4 aes4-. | % 21
  r4 aes4-. r4 aes4-. | % 22
  r4 bes4-. r4 bes4-. | % 23
  r4 b4-.\! r4 b4-. | % 24
  \break
  \key c \minor \mark \default r4 g4-.\f r4 g4-. | % 25
  g4.-- g8-. r2 | % 26
  r4 aes4-. r4 aes4-. | % 27
  g4.-- g8-. r2 | % 28
  r4 aes4-. r4 aes4-. | % 29
  f4.-- f8-. r2 | % 30
  r4 f4-.^\markup { \italic "rit." } r4 f4-. | % 31
  ees4.--\mf ees8-. r2 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 1" } { \clef "bass" \time 4/4 \key c \minor \mark \default r4 ees'4-.\mf^\markup { \italic "swing eighths" } r4 ees'4-. | % 1
  ees'4.-- ees'8-. r2 | % 2
  r4 c'4-. r4 c'4-. | % 3
  c'4.-- c'8-. r2 | % 4
  r4 c'4-. r4 c'4-. | % 5
  b4.-- b8-. r2 | % 6
  r4 c'4-. r4 c'4-. | % 7
  d'4.-- d'8-. r2 | % 8
  \break
  \mark \default r4 ees'4-. r4 ees'4-. | % 9
  ees'4.-- ees'8-. r2 | % 10
  r4 c'4-. r4 c'4-. | % 11
  c'4.-- c'8-. r2 | % 12
  r4 c'4-. r4 c'4-. | % 13
  b4.-- b8-. r2 | % 14
  r4 c'4-. r4 c'4-. | % 15
  d'4.-- d'8-. r2 | % 16
  \break
  \key ees \major \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \key c \minor \mark \default r4 ees'4-.\f r4 ees'4-. | % 25
  ees'4.-- ees'8-. r2 | % 26
  r4 c'4-. r4 c'4-. | % 27
  c'4.-- c'8-. r2 | % 28
  r4 c'4-. r4 c'4-. | % 29
  b4.-- b8-. r2 | % 30
  r4 d'4-.^\markup { \italic "rit." } r4 d'4-. | % 31
  ees'4.--\mf ees'8-. r2 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 2" } { \clef "bass" \time 4/4 \key c \minor \mark \default r4 g4-.\mf^\markup { \italic "swing eighths" } r4 g4-. | % 1
  g4.-- g8-. r2 | % 2
  r4 aes4-. r4 aes4-. | % 3
  g4.-- g8-. r2 | % 4
  r4 aes4-. r4 aes4-. | % 5
  f4.-- f8-. r2 | % 6
  r4 ees4-. r4 ees4-. | % 7
  f4.-- f8-. r2 | % 8
  \break
  \mark \default r4 g4-. r4 g4-. | % 9
  g4.-- g8-. r2 | % 10
  r4 aes4-. r4 aes4-. | % 11
  g4.-- g8-. r2 | % 12
  r4 aes4-. r4 aes4-. | % 13
  f4.-- f8-. r2 | % 14
  r4 ees4-. r4 ees4-. | % 15
  f4.-- f8-. r2 | % 16
  \break
  \key ees \major \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \key c \minor \mark \default r4 g4-.\f r4 g4-. | % 25
  g4.-- g8-. r2 | % 26
  r4 aes4-. r4 aes4-. | % 27
  g4.-- g8-. r2 | % 28
  r4 aes4-. r4 aes4-. | % 29
  f4.-- f8-. r2 | % 30
  r4 f4-.^\markup { \italic "rit." } r4 f4-. | % 31
  ees4.--\mf ees8-. r2 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 3" } { \clef "bass" \time 4/4 \key c \minor \mark \default c4--\mf^\markup { \italic "swing eighths" } ees4-- g4-- d4-- | % 1
  c4-- g4-- c'4-- d4-- | % 2
  f4-- aes4-- c4-- g4-- | % 3
  c'4-- g4-- c'4-- c'4-- | % 4
  aes4-- c'4-- ees4-- bes4-- | % 5
  g4-- d4-- g4-- aes4-- | % 6
  c'4-- ees4-- g4-- c'4-- | % 7
  g4-- d4-- g4-- d4-- | % 8
  \break
  \mark \default c4-- ees4-- g4-- d4-- | % 9
  c4-- g4-- c'4-- d4-- | % 10
  f4-- aes4-- c4-- g4-- | % 11
  c'4-- g4-- c'4-- c'4-- | % 12
  aes4-- c'4-- ees4-- bes4-- | % 13
  g4-- d4-- g4-- aes4-- | % 14
  c'4-- ees4-- g4-- c'4-- | % 15
  g4-- d4-- g4-- d4-- | % 16
  \break
  \key ees \major \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \key c \minor \mark \default c4--\f ees4-- g4-- d4-- | % 25
  c4-- g4-- c'4-- d4-- | % 26
  f4-- aes4-- c4-- g4-- | % 27
  c'4-- g4-- c'4-- c'4-- | % 28
  aes4-- c'4-- ees4-- bes4-- | % 29
  g4-- d4-- g4-- aes4-- | % 30
  g4--^\markup { \italic "rit." } b4-- d4-- aes4-- | % 31
  c'4--\mf g4-- c'4-- g4-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Euph." } { \clef "bass" \time 4/4 \key c \minor \mark \default r4 g4-.\mf^\markup { \italic "swing eighths" } r4 g4-. | % 1
  g4.-- g8-. r2 | % 2
  r4 aes4-. r4 aes4-. | % 3
  g4.-- g8-. r2 | % 4
  r4 aes4-. r4 aes4-. | % 5
  f4.-- f8-. r2 | % 6
  r4 ees4-. r4 ees4-. | % 7
  f4.-- f8-. r2 | % 8
  \break
  \mark \default r4 g4-. r4 g4-. | % 9
  g4.-- g8-. r2 | % 10
  r4 aes4-. r4 aes4-. | % 11
  g4.-- g8-. r2 | % 12
  r4 aes4-. r4 aes4-. | % 13
  f4.-- f8-. r2 | % 14
  r4 ees4-. r4 ees4-. | % 15
  f4.-- f8-. r2 | % 16
  \break
  \key ees \major \mark \default r4 ees4-.\mp^\markup { \italic "bridge" } r4 ees4-. | % 17
  r4 ees4-. r4 ees4-. | % 18
  r4 ees4-. r4 ees4-. | % 19
  r4 d4-. r4 d4-. | % 20
  r4 c4-.\< r4 c4-. | % 21
  r4 d4-. r4 d4-. | % 22
  r4 ees4-. r4 ees4-. | % 23
  r4 f4-.\! r4 f4-. | % 24
  \break
  \key c \minor \mark \default r4 g4-.\f r4 g4-. | % 25
  g4.-- g8-. r2 | % 26
  r4 aes4-. r4 aes4-. | % 27
  g4.-- g8-. r2 | % 28
  r4 aes4-. r4 aes4-. | % 29
  f4.-- f8-. r2 | % 30
  r4 f4-.^\markup { \italic "rit." } r4 f4-. | % 31
  ees4.--\mf ees8-. r2 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Euph. TC" } { \clef "bass" \time 4/4 \key c \minor \mark \default r4 g4-.\mf^\markup { \italic "swing eighths" } r4 g4-. | % 1
  g4.-- g8-. r2 | % 2
  r4 aes4-. r4 aes4-. | % 3
  g4.-- g8-. r2 | % 4
  r4 aes4-. r4 aes4-. | % 5
  f4.-- f8-. r2 | % 6
  r4 ees4-. r4 ees4-. | % 7
  f4.-- f8-. r2 | % 8
  \break
  \mark \default r4 g4-. r4 g4-. | % 9
  g4.-- g8-. r2 | % 10
  r4 aes4-. r4 aes4-. | % 11
  g4.-- g8-. r2 | % 12
  r4 aes4-. r4 aes4-. | % 13
  f4.-- f8-. r2 | % 14
  r4 ees4-. r4 ees4-. | % 15
  f4.-- f8-. r2 | % 16
  \break
  \key ees \major \mark \default r4 ees4-.\mp^\markup { \italic "bridge" } r4 ees4-. | % 17
  r4 ees4-. r4 ees4-. | % 18
  r4 ees4-. r4 ees4-. | % 19
  r4 d4-. r4 d4-. | % 20
  r4 c4-.\< r4 c4-. | % 21
  r4 d4-. r4 d4-. | % 22
  r4 ees4-. r4 ees4-. | % 23
  r4 f4-.\! r4 f4-. | % 24
  \break
  \key c \minor \mark \default r4 g4-.\f r4 g4-. | % 25
  g4.-- g8-. r2 | % 26
  r4 aes4-. r4 aes4-. | % 27
  g4.-- g8-. r2 | % 28
  r4 aes4-. r4 aes4-. | % 29
  f4.-- f8-. r2 | % 30
  r4 f4-.^\markup { \italic "rit." } r4 f4-. | % 31
  ees4.--\mf ees8-. r2 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tuba" } { \clef "bass" \time 4/4 \key c \minor \mark \default c,4--\mf^\markup { \italic "swing eighths" } ees,4-- g,4-- d,4-- | % 1
  c,4-- g,4-- c4-- d,4-- | % 2
  f,4-- aes,4-- c,4-- g,4-- | % 3
  c4-- g,4-- c4-- c4-- | % 4
  aes,4-- c4-- ees,4-- bes,4-- | % 5
  g,4-- d,4-- g,4-- aes,4-- | % 6
  c4-- ees,4-- g,4-- c4-- | % 7
  g,4-- d,4-- g,4-- d,4-- | % 8
  \break
  \mark \default c,4-- ees,4-- g,4-- d,4-- | % 9
  c,4-- g,4-- c4-- d,4-- | % 10
  f,4-- aes,4-- c,4-- g,4-- | % 11
  c4-- g,4-- c4-- c4-- | % 12
  aes,4-- c4-- ees,4-- bes,4-- | % 13
  g,4-- d,4-- g,4-- aes,4-- | % 14
  c4-- ees,4-- g,4-- c4-- | % 15
  g,4-- d,4-- g,4-- d,4-- | % 16
  \break
  \key ees \major \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \key c \minor \mark \default c,4--\f ees,4-- g,4-- d,4-- | % 25
  c,4-- g,4-- c4-- d,4-- | % 26
  f,4-- aes,4-- c,4-- g,4-- | % 27
  c4-- g,4-- c4-- c4-- | % 28
  aes,4-- c4-- ees,4-- bes,4-- | % 29
  g,4-- d,4-- g,4-- aes,4-- | % 30
  g,4--^\markup { \italic "rit." } b,4-- d,4-- aes,4-- | % 31
  c4--\mf g,4-- c4-- g,4-- | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bass" } { \clef "bass" \time 4/4 \key c \minor \mark \default c,4--\mf^\markup { \italic "swing eighths" } ees,4-- g,4-- d,4-- | % 1
  c,4-- g,4-- c4-- d,4-- | % 2
  f,4-- aes,4-- c,4-- g,4-- | % 3
  c4-- g,4-- c4-- c4-- | % 4
  aes,4-- c4-- ees,4-- bes,4-- | % 5
  g,4-- d,4-- g,4-- aes,4-- | % 6
  c4-- ees,4-- g,4-- c4-- | % 7
  g,4-- d,4-- g,4-- d,4-- | % 8
  \break
  \mark \default c,4-- ees,4-- g,4-- d,4-- | % 9
  c,4-- g,4-- c4-- d,4-- | % 10
  f,4-- aes,4-- c,4-- g,4-- | % 11
  c4-- g,4-- c4-- c4-- | % 12
  aes,4-- c4-- ees,4-- bes,4-- | % 13
  g,4-- d,4-- g,4-- aes,4-- | % 14
  c4-- ees,4-- g,4-- c4-- | % 15
  g,4-- d,4-- g,4-- d,4-- | % 16
  \break
  \key ees \major \mark \default ees,4--\mp^\markup { \italic "bridge" } g,4-- bes,4-- f,4-- | % 17
  aes,4-- ees,4-- aes,4-- bes,4-- | % 18
  ees,4-- g,4-- bes,4-- f,4-- | % 19
  bes,4-- f,4-- bes,4-- c4-- | % 20
  f,4--\< aes,4-- c,4-- g,4-- | % 21
  bes,4-- f,4-- bes,4-- c4-- | % 22
  ees,4-- g,4-- bes,4-- f,4-- | % 23
  g,4--\! d,4-- g,4-- d,4-- | % 24
  \break
  \key c \minor \mark \default c,4--\f ees,4-- g,4-- d,4-- | % 25
  c,4-- g,4-- c4-- d,4-- | % 26
  f,4-- aes,4-- c,4-- g,4-- | % 27
  c4-- g,4-- c4-- c4-- | % 28
  aes,4-- c4-- ees,4-- bes,4-- | % 29
  g,4-- d,4-- g,4-- aes,4-- | % 30
  g,4--^\markup { \italic "rit." } b,4-- d,4-- aes,4-- | % 31
  c4--\mf g,4-- c4-- g,4-- | % 32
 \bar "|." } >>
\new StaffGroup << \new Staff \with { instrumentName = "Timp." } { \clef "bass" \time 4/4 \mark \default c4-.\mf^\markup { \italic "swing eighths" } r4 c4-. r4 | % 1
  c4-. r8 c4-. r4. | % 2
  c4-. r4 c4-. r4 | % 3
  c4-. r4 c4-. r4 | % 4
  c4-. r4 c4-. r4 | % 5
  g,4-. r8 g,4-. r4. | % 6
  c4-. r4 c4-. r4 | % 7
  g,4-. r4 g,4-. r4 | % 8
  \break
  \mark \default c4-. r4 c4-. r4 | % 9
  c4-. r8 c4-. r4. | % 10
  c4-. r4 c4-. r4 | % 11
  c4-. r4 c4-. r4 | % 12
  c4-. r4 c4-. r4 | % 13
  g,4-. r8 g,4-. r4. | % 14
  c4-. r4 c4-. r4 | % 15
  g,4-. r4 g,4-. r4 | % 16
  \break
  \mark \default ees,4-.\mp^\markup { \italic "bridge" } r4 ees,4-. r4 | % 17
  ees,4-. r8 ees,4-. r4. | % 18
  ees,4-. r4 ees,4-. r4 | % 19
  bes,4-. r4 bes,4-. r4 | % 20
  ees,4-.\< r4 ees,4-. r4 | % 21
  bes,4-. r8 bes,4-. r4. | % 22
  ees,4-. r4 ees,4-. r4 | % 23
  ees,4-.\! r4 ees,4-. r4 | % 24
  \break
  \mark \default c4-.\f r4 c4-. r4 | % 25
  c4-. r8 c4-. r4. | % 26
  c4-. r4 c4-. r4 | % 27
  c4-. r4 c4-. r4 | % 28
  c4-. r4 c4-. r4 | % 29
  g,4-. r8 g,4-. r4. | % 30
  g,4-.^\markup { \italic "rit." } r4 g,4-. r4 | % 31
  c4-.\mf r4 c4-. r4 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Mal." } { \clef "treble" \time 4/4 \key c \minor \mark \default r4. c''8-.\mf^\markup { \italic "swing eighths" } r4. ees''8-. | % 1
  r8 g'8-. r4. c''8-. r8 ees''8-. | % 2
  r4. f''8-. r8 c''8-. r8 aes''8-. | % 3
  r4. c''8-. r8 ees''8-. g''8-. ees''8-. | % 4
  r4. c''8-. r4. ees''8-. | % 5
  r8 g'8-. r4. b'8-. r8 d''8-. | % 6
  r4. ees''8-. r8 c''8-. r8 g''8-. | % 7
  r4. b'8-. r8 d''8-. f''8-. d''8-. | % 8
  \break
  \mark \default r4. c''8-. r4. ees''8-. | % 9
  r8 g'8-. r4. c''8-. r8 ees''8-. | % 10
  r4. f''8-. r8 c''8-. r8 aes''8-. | % 11
  r4. c''8-. r8 ees''8-. g''8-. ees''8-. | % 12
  r4. c''8-. r4. ees''8-. | % 13
  r8 g'8-. r4. b'8-. r8 d''8-. | % 14
  r4. ees''8-. r8 c''8-. r8 g''8-. | % 15
  r4. b'8-. r8 d''8-. f''8-. d''8-. | % 16
  \break
  \key ees \major \mark \default r4. bes'8-.\mp^\markup { \italic "bridge" } r4. ees''8-. | % 17
  r8 aes'8-. r4. c''8-. r8 ees''8-. | % 18
  r4. ees''8-. r8 bes'8-. r8 g''8-. | % 19
  r4. bes'8-. r8 d''8-. f''8-. d''8-. | % 20
  r4. c''8-.\< r4. f''8-. | % 21
  r8 aes'8-. r4. bes'8-. r8 d''8-. | % 22
  r4. ees''8-. r8 bes'8-. r8 g''8-. | % 23
  r4. b'8-.\! r8 d''8-. f''8-. d''8-. | % 24
  \break
  \key c \minor \mark \default r4. c''8-.\f r4. ees''8-. | % 25
  r8 g'8-. r4. c''8-. r8 ees''8-. | % 26
  r4. f''8-. r8 c''8-. r8 aes''8-. | % 27
  r4. c''8-. r8 ees''8-. g''8-. ees''8-. | % 28
  r4. c''8-. r4. ees''8-. | % 29
  r8 g'8-. r4. b'8-. r8 d''8-. | % 30
  r4. d''8-.^\markup { \italic "rit." } r8 b'8-. r8 f''8-. | % 31
  r4. c''8-.\mf r8 ees''8-. g''8-. ees''8-. | % 32
 \bar "|." }
\new DrumStaff \with { instrumentName = "S.D." \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table #'((snare default #f 0) (sidestick cross #f 0))) \override Clef.stencil = ##f } \drummode { \time 4/4 \mark \default r4. sn8-.\mf^\markup { \italic "swing eighths" } r4. sn8-. | % 1
  r4. sn8-. r8 sn8-. r8 sn8-. | % 2
  r8 sn8-. r8 sn8-. r4 sn8-> r8 | % 3
  r2 \tuplet 3/2 { sn4 sn4 sn4-> } | % 4
  r4. sn8-. r4. sn8-. | % 5
  r4. sn8-. r8 sn8-. r8 sn8-. | % 6
  r8 sn8-. r8 sn8-. r4 sn8-> r8 | % 7
  r2 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 8
  \break
  \mark \default r4. sn8-. r4. sn8-. | % 9
  r4. sn8-. r8 sn8-. r8 sn8-. | % 10
  r8 sn8-. r8 sn8-. r4 sn8-> r8 | % 11
  r2 \tuplet 3/2 { sn4 sn4 sn4-> } | % 12
  r4. sn8-. r4. sn8-. | % 13
  r4. sn8-. r8 sn8-. r8 sn8-. | % 14
  r8 sn8-. r8 sn8-. r4 sn8-> r8 | % 15
  r2 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 16
  \break
  \mark \default r4. sn8-.\mp^\markup { \italic "bridge" } r4. sn8-. | % 17
  r4. sn8-. r8 sn8-. r8 sn8-. | % 18
  r8 sn8-. r8 sn8-. r4 sn8-> r8 | % 19
  r2 \tuplet 3/2 { sn4 sn4 sn4-> } | % 20
  r4. sn8-.\< r4. sn8-. | % 21
  r4. sn8-. r8 sn8-. r8 sn8-. | % 22
  r8 sn8-. r8 sn8-. r4 sn8-> r8 | % 23
  r2 sn16\! sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 24
  \break
  \mark \default r4. sn8-.\f r4. sn8-. | % 25
  r4. sn8-. r8 sn8-. r8 sn8-. | % 26
  r8 sn8-. r8 sn8-. r4 sn8-> r8 | % 27
  r2 \tuplet 3/2 { sn4 sn4 sn4-> } | % 28
  r4. sn8-. r4. sn8-. | % 29
  r4. sn8-. r8 sn8-. r8 sn8-. | % 30
  r8 sn8-.^\markup { \italic "rit." } r8 sn8-. r4 sn8-> r8 | % 31
  r2 \tuplet 3/2 { sn4\mf sn4 sn4-> } | % 32
 \bar "|." }
\new DrumStaff \with { instrumentName = "B.D./Aux" \override StaffSymbol.line-positions = #'(-1 1) drumStyleTable = #(alist->hash-table #'((bassdrum default #f -1) (crashcymbal cross #f 1) (ridecymbal cross #f 1))) \override Clef.stencil = ##f } \drummode { \time 4/4 \mark \default <bd cymr>4\mf^\markup { \italic "swing eighths" } <bd cymr>8 cymr8 <bd cymr>4 <bd cymr>8 cymr8 | % 1
  <bd cymr>4 <bd cymr>8 cymr8 <bd cymr>4 <bd cymr>8 cymr8 | % 2
  <bd cymr>4 <bd cymr>8 cymr8 <bd cymr>4 <bd cymr>8 r8 | % 3
  <bd cymr>4 <bd cymr>8 cymr8 <bd cymr>4 bd8-- r8 | % 4
  <bd cymr>4 <bd cymr>8 cymr8 <bd cymr>4 <bd cymr>8 cymr8 | % 5
  <bd cymr>4 <bd cymr>8 cymr8 <bd cymr>4 <bd cymr>8 cymr8 | % 6
  <bd cymr>4 <bd cymr>8 cymr8 <bd cymr>4 <bd cymr>8 r8 | % 7
  <bd cymr>4 <bd cymr>8 cymr8 <bd cymr>4 bd8-- r8 | % 8
  \break
  \mark \default <bd cymc>4-> <bd cymr>8 cymr8 <bd cymr>4 <bd cymr>8 cymr8 | % 9
  <bd cymr>4 <bd cymr>8 cymr8 <bd cymr>4 <bd cymr>8 cymr8 | % 10
  <bd cymr>4 <bd cymr>8 cymr8 <bd cymr>4 <bd cymr>8 r8 | % 11
  <bd cymr>4 <bd cymr>8 cymr8 <bd cymr>4 bd8-- r8 | % 12
  <bd cymr>4 <bd cymr>8 cymr8 <bd cymr>4 <bd cymr>8 cymr8 | % 13
  <bd cymr>4 <bd cymr>8 cymr8 <bd cymr>4 <bd cymr>8 cymr8 | % 14
  <bd cymr>4 <bd cymr>8 cymr8 <bd cymr>4 <bd cymr>8 r8 | % 15
  <bd cymr>4 <bd cymr>8 cymr8 <bd cymr>4 bd8-- r8 | % 16
  \break
  \mark \default <bd cymc>4->\mp^\markup { \italic "bridge" } <bd cymr>8 cymr8 <bd cymr>4 <bd cymr>8 cymr8 | % 17
  <bd cymr>4 <bd cymr>8 cymr8 <bd cymr>4 <bd cymr>8 cymr8 | % 18
  <bd cymr>4 <bd cymr>8 cymr8 <bd cymr>4 <bd cymr>8 r8 | % 19
  <bd cymr>4 <bd cymr>8 cymr8 <bd cymr>4 bd8-- r8 | % 20
  <bd cymr>4\< <bd cymr>8 cymr8 <bd cymr>4 <bd cymr>8 cymr8 | % 21
  <bd cymr>4 <bd cymr>8 cymr8 <bd cymr>4 <bd cymr>8 cymr8 | % 22
  <bd cymr>4 <bd cymr>8 cymr8 <bd cymr>4 <bd cymr>8 r8 | % 23
  <bd cymr>4\! <bd cymr>8 cymr8 <bd cymr>4 bd8-- r8 | % 24
  \break
  \mark \default <bd cymc>4->\f <bd cymr>8 cymr8 <bd cymr>4 <bd cymr>8 cymr8 | % 25
  <bd cymr>4 <bd cymr>8 cymr8 <bd cymr>4 <bd cymr>8 cymr8 | % 26
  <bd cymr>4 <bd cymr>8 cymr8 <bd cymr>4 <bd cymr>8 r8 | % 27
  <bd cymr>4 <bd cymr>8 cymr8 <bd cymr>4 bd8-- r8 | % 28
  <bd cymr>4 <bd cymr>8 cymr8 <bd cymr>4 <bd cymr>8 cymr8 | % 29
  <bd cymr>4 <bd cymr>8 cymr8 <bd cymr>4 <bd cymr>8 cymr8 | % 30
  <bd cymr>4^\markup { \italic "rit." } <bd cymr>8 cymr8 <bd cymr>4 <bd cymr>8 r8 | % 31
  <bd cymc>4->\mf <bd cymr>8 cymr8 <bd cymr>4 bd8-- r8 | % 32
 \bar "|." } >> >> } }

\bookpart { \header { title = "No. 100"  footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \header { piece = "No. 100" opus = "Count 7/8 as 2+2+3 and 5/4 as 3+2, keeping the eighth note constant. Read the new key signature at the finale before you play it." } << \new StaffGroup << \new Staff \with { instrumentName = "Fl. 1" } { \clef "treble" \time 2,2,3 7/8 \key c \minor \tempo "Driving" 4 = 96 \mark \default c''4\mf^\markup { \italic "2 + 2 + 3" } ees''4 g''4. | % 1
  g''4 f''4 ees''4. | % 2
  f''4 aes''4 c'''4. | % 3
  g''4 ees''4 c''4. | % 4
  aes''4 c'''4 ees'''4. | % 5
  d'''4 f'''4 g'''4. | % 6
  b''4 g''4 d'''4. | % 7
  c'''2. r8 | % 8
  \break
  \time 3,2 5/4 \key g \minor \tempo "Lyrical" 4 = 72 \mark \default bes'2\p^\markup { \italic "legato" } bes'4 bes'2 | % 9
  c''2 c''4 c''2 | % 10
  ees''2 ees''4 ees''2 | % 11
  ees''2 ees''4 ees''2 | % 12
  d''2\< d''4 d''2 | % 13
  ees''2 ees''4 ees''2 | % 14
  fis''4 fis''4 fis''4 fis''2 | % 15
  g''1~\! g''4 | % 16
  \break
  \time 2,2,3 7/8 \key c \minor \tempo "Tempo I" 4 = 96 \mark \default c''4\f ees''4 g''4. | % 17
  g''4 f''4 ees''4. | % 18
  f''4 aes''4 c'''4. | % 19
  g''4 ees''4 c''4. | % 20
  aes''4 c'''4 ees'''4. | % 21
  d'''4 f'''4 g'''4. | % 22
  b''4 g''4 d'''4. | % 23
  c'''2. r8 | % 24
  \break
  \time 4/4 \key b \major \tempo "Maestoso" 4 = 76 \mark \default b'4 b'8 cis''8 dis''4 fis''4 | % 25
  gis''4 fis''4 e''2 | % 26
  fis''4 ais''8 fis''8 cis''2 | % 27
  b''1 | % 28
  dis''4\< fis''4 b''4 dis'''4 | % 29
  e'''4 dis'''4 cis'''4 b''4 | % 30
  ais''4 fis''4 e''4 cis''4 | % 31
  b''2\!\ff b'2 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Fl. 2" } { \clef "treble" \time 2,2,3 7/8 \key c \minor \mark \default ees''4->\mf^\markup { \italic "2 + 2 + 3" } ees''4-> ees''4.-> | % 1
  ees''4-> ees''4-> ees''4.-> | % 2
  f''4-> f''4-> f''4.-> | % 3
  ees''4-> ees''4-> ees''4.-> | % 4
  ees''4-> ees''4-> ees''4.-> | % 5
  f''4-> f''4-> f''4.-> | % 6
  f''4-> f''4-> f''4.-> | % 7
  ees''4-> ees''4-> ees''4.-> | % 8
  \break
  \time 3,2 5/4 \key g \minor \mark \default d''2\p^\markup { \italic "legato" } bes'4 g'2 | % 9
  a'2 c''4 d''2 | % 10
  bes'2 g''4 ees''2 | % 11
  c''2 ees''4 c''2 | % 12
  d''2\< bes'4 d''2 | % 13
  g''2 ees''4 c''2 | % 14
  a'4 c''4 fis''4 d''2 | % 15
  g'1\! r4 | % 16
  \break
  \time 2,2,3 7/8 \key c \minor \mark \default ees''4->\f ees''4-> ees''4.-> | % 17
  ees''4-> ees''4-> ees''4.-> | % 18
  f''4-> f''4-> f''4.-> | % 19
  ees''4-> ees''4-> ees''4.-> | % 20
  ees''4-> ees''4-> ees''4.-> | % 21
  f''4-> f''4-> f''4.-> | % 22
  f''4-> f''4-> f''4.-> | % 23
  ees''4-> ees''4-> ees''4.-> | % 24
  \break
  \time 4/4 \key b \major \mark \default r4 dis''4-. r4 dis''4-. | % 25
  r4 e''4-. r4 e''4-. | % 26
  r4 e''4-. r4 e''4-. | % 27
  r4 dis''4-. r4 dis''4-. | % 28
  r4 fis''4-.\< r4 fis''4-. | % 29
  r4 e''4-. r4 e''4-. | % 30
  r4 e''4-. r4 e''4-. | % 31
  r4 dis''4-.\!\ff r4 dis''4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Ob. 1" } { \clef "treble" \time 2,2,3 7/8 \key c \minor \mark \default c'4\mf^\markup { \italic "2 + 2 + 3" } ees'4 g'4. | % 1
  g'4 f'4 ees'4. | % 2
  f'4 aes'4 c''4. | % 3
  g'4 ees'4 c'4. | % 4
  aes'4 c''4 ees''4. | % 5
  d''4 f''4 g''4. | % 6
  b'4 g'4 d''4. | % 7
  c''2. r8 | % 8
  \break
  \time 3,2 5/4 \key g \minor \mark \default bes'2\p^\markup { \italic "legato" } bes'4 bes'2 | % 9
  c''2 c''4 c''2 | % 10
  ees''2 ees''4 ees''2 | % 11
  ees''2 ees''4 ees''2 | % 12
  d''2\< d''4 d''2 | % 13
  ees''2 ees''4 ees''2 | % 14
  fis''4 fis''4 fis''4 fis''2 | % 15
  g''1~\! g''4 | % 16
  \break
  \time 2,2,3 7/8 \key c \minor \mark \default c'4\f ees'4 g'4. | % 17
  g'4 f'4 ees'4. | % 18
  f'4 aes'4 c''4. | % 19
  g'4 ees'4 c'4. | % 20
  aes'4 c''4 ees''4. | % 21
  d''4 f''4 g''4. | % 22
  b'4 g'4 d''4. | % 23
  c''2. r8 | % 24
  \break
  \time 4/4 \key b \major \mark \default b4 b8 cis'8 dis'4 fis'4 | % 25
  gis'4 fis'4 e'2 | % 26
  fis'4 ais'8 fis'8 cis'2 | % 27
  b'1 | % 28
  dis'4\< fis'4 b'4 dis''4 | % 29
  e''4 dis''4 cis''4 b'4 | % 30
  ais'4 fis'4 e'4 cis'4 | % 31
  b'2\!\ff b2 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Ob. 2" } { \clef "treble" \time 2,2,3 7/8 \key c \minor \mark \default ees'4->\mf^\markup { \italic "2 + 2 + 3" } ees'4-> ees'4.-> | % 1
  ees'4-> ees'4-> ees'4.-> | % 2
  f'4-> f'4-> f'4.-> | % 3
  ees'4-> ees'4-> ees'4.-> | % 4
  ees'4-> ees'4-> ees'4.-> | % 5
  f'4-> f'4-> f'4.-> | % 6
  f'4-> f'4-> f'4.-> | % 7
  ees'4-> ees'4-> ees'4.-> | % 8
  \break
  \time 3,2 5/4 \key g \minor \mark \default d''2\p^\markup { \italic "legato" } bes'4 g'2 | % 9
  a'2 c''4 d''2 | % 10
  bes'2 g''4 ees''2 | % 11
  c''2 ees''4 c''2 | % 12
  d''2\< bes'4 d''2 | % 13
  g''2 ees''4 c''2 | % 14
  a'4 c''4 fis''4 d''2 | % 15
  g'1\! r4 | % 16
  \break
  \time 2,2,3 7/8 \key c \minor \mark \default ees'4->\f ees'4-> ees'4.-> | % 17
  ees'4-> ees'4-> ees'4.-> | % 18
  f'4-> f'4-> f'4.-> | % 19
  ees'4-> ees'4-> ees'4.-> | % 20
  ees'4-> ees'4-> ees'4.-> | % 21
  f'4-> f'4-> f'4.-> | % 22
  f'4-> f'4-> f'4.-> | % 23
  ees'4-> ees'4-> ees'4.-> | % 24
  \break
  \time 4/4 \key b \major \mark \default r4 dis'4-. r4 dis'4-. | % 25
  r4 e'4-. r4 e'4-. | % 26
  r4 e'4-. r4 e'4-. | % 27
  r4 dis'4-. r4 dis'4-. | % 28
  r4 fis'4-.\< r4 fis'4-. | % 29
  r4 e'4-. r4 e'4-. | % 30
  r4 e'4-. r4 e'4-. | % 31
  r4 dis'4-.\!\ff r4 dis'4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bsn. 1" } { \clef "bass" \time 2,2,3 7/8 \key c \minor \mark \default g4->\mf^\markup { \italic "2 + 2 + 3" } g4-> g4.-> | % 1
  g4-> g4-> g4.-> | % 2
  aes4-> aes4-> aes4.-> | % 3
  c'4-> c'4-> c'4.-> | % 4
  c'4-> c'4-> c'4.-> | % 5
  b4-> b4-> b4.-> | % 6
  g4-> g4-> g4.-> | % 7
  g4-> g4-> g4.-> | % 8
  \break
  \time 3,2 5/4 \key g \minor \mark \default g2\p^\markup { \italic "legato" } g4 g2 | % 9
  fis2 fis4 fis2 | % 10
  g2 g4 g2 | % 11
  g2 g4 g2 | % 12
  bes2\< bes4 bes2 | % 13
  c'2 c'4 c'2 | % 14
  c'4 c'4 c'4 c'2 | % 15
  bes1~\! bes4 | % 16
  \break
  \time 2,2,3 7/8 \key c \minor \mark \default g4->\f g4-> g4.-> | % 17
  g4-> g4-> g4.-> | % 18
  aes4-> aes4-> aes4.-> | % 19
  c'4-> c'4-> c'4.-> | % 20
  c'4-> c'4-> c'4.-> | % 21
  b4-> b4-> b4.-> | % 22
  g4-> g4-> g4.-> | % 23
  g4-> g4-> g4.-> | % 24
  \break
  \time 4/4 \key b \major \mark \default r4 b4-. r4 b4-. | % 25
  r4 b4-. r4 b4-. | % 26
  r4 ais4-. r4 ais4-. | % 27
  r4 b4-. r4 b4-. | % 28
  r4 b4-.\< r4 b4-. | % 29
  r4 gis4-. r4 gis4-. | % 30
  r4 fis4-. r4 fis4-. | % 31
  r4 fis4-.\!\ff r4 fis4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bsn. 2" } { \clef "bass" \time 2,2,3 7/8 \key c \minor \mark \default c8->\mf^\markup { \italic "2 + 2 + 3" } c8-. c8-> c8-. c8-> c8-. g,8-. | % 1
  c8-> c8-. c8-> c8-. c8-> c8-. g,8-. | % 2
  f8-> f8-. f8-> f8-. f8-> f8-. c8-. | % 3
  c8-> c8-. c8-> c8-. c8-> c8-. g,8-. | % 4
  aes,8-> aes,8-. aes,8-> aes,8-. aes,8-> aes,8-. ees8-. | % 5
  g,8-> g,8-. g,8-> g,8-. g,8-> g,8-. d8-. | % 6
  g,8-> g,8-. g,8-> g,8-. g,8-> g,8-. d8-. | % 7
  c8-> c8-. c8-> c8-. c8-> c8-. g,8-. | % 8
  \break
  \time 3,2 5/4 \key g \minor \mark \default g,2\p^\markup { \italic "legato" } g,4 g,2 | % 9
  d2 d4 d2 | % 10
  ees,2 ees,4 ees,2 | % 11
  c,2 c,4 c,2 | % 12
  g,2\< g,4 g,2 | % 13
  c,2 c,4 c,2 | % 14
  d,4 d,4 d,4 d,2 | % 15
  g,1~\! g,4 | % 16
  \break
  \time 2,2,3 7/8 \key c \minor \mark \default c8->\f c8-. c8-> c8-. c8-> c8-. g,8-. | % 17
  c8-> c8-. c8-> c8-. c8-> c8-. g,8-. | % 18
  f8-> f8-. f8-> f8-. f8-> f8-. c8-. | % 19
  c8-> c8-. c8-> c8-. c8-> c8-. g,8-. | % 20
  aes,8-> aes,8-. aes,8-> aes,8-. aes,8-> aes,8-. ees8-. | % 21
  g,8-> g,8-. g,8-> g,8-. g,8-> g,8-. d8-. | % 22
  g,8-> g,8-. g,8-> g,8-. g,8-> g,8-. d8-. | % 23
  c8-> c8-. c8-> c8-. c8-> c8-. g,8-. | % 24
  \break
  \time 4/4 \key b \major \mark \default b,4-. r4 fis,4-. r4 | % 25
  e4-. r4 b,4-. r4 | % 26
  fis4-. r4 cis4-. r4 | % 27
  b,4-. r4 fis,4-. r4 | % 28
  b,4-.\< r4 fis,4-. r4 | % 29
  e4-. r4 b,4-. r4 | % 30
  fis4-. r4 cis4-. r4 | % 31
  b4-.\!\ff r4 fis4-. r4 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 1" } { \clef "treble" \time 2,2,3 7/8 \key c \minor \mark \default c'4\mf^\markup { \italic "2 + 2 + 3" } ees'4 g'4. | % 1
  g'4 f'4 ees'4. | % 2
  f'4 aes'4 c''4. | % 3
  g'4 ees'4 c'4. | % 4
  aes'4 c''4 ees''4. | % 5
  d''4 f''4 g''4. | % 6
  b'4 g'4 d''4. | % 7
  c''2. r8 | % 8
  \break
  \time 3,2 5/4 \key g \minor \mark \default bes'2\p^\markup { \italic "legato" } bes'4 bes'2 | % 9
  c''2 c''4 c''2 | % 10
  ees''2 ees''4 ees''2 | % 11
  ees''2 ees''4 ees''2 | % 12
  d''2\< d''4 d''2 | % 13
  ees''2 ees''4 ees''2 | % 14
  fis''4 fis''4 fis''4 fis''2 | % 15
  g''1~\! g''4 | % 16
  \break
  \time 2,2,3 7/8 \key c \minor \mark \default c'4\f ees'4 g'4. | % 17
  g'4 f'4 ees'4. | % 18
  f'4 aes'4 c''4. | % 19
  g'4 ees'4 c'4. | % 20
  aes'4 c''4 ees''4. | % 21
  d''4 f''4 g''4. | % 22
  b'4 g'4 d''4. | % 23
  c''2. r8 | % 24
  \break
  \time 4/4 \key b \major \mark \default b'4 b'8 cis''8 dis''4 fis''4 | % 25
  gis''4 fis''4 e''2 | % 26
  fis''4 ais''8 fis''8 cis''2 | % 27
  b''1 | % 28
  dis''4\< fis''4 b''4 dis'''4 | % 29
  e'''4 dis'''4 cis'''4 b''4 | % 30
  ais''4 fis''4 e''4 cis''4 | % 31
  b''2\!\ff b'2 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 2" } { \clef "treble" \time 2,2,3 7/8 \key c \minor \mark \default ees'4->\mf^\markup { \italic "2 + 2 + 3" } ees'4-> ees'4.-> | % 1
  ees'4-> ees'4-> ees'4.-> | % 2
  f'4-> f'4-> f'4.-> | % 3
  ees'4-> ees'4-> ees'4.-> | % 4
  ees'4-> ees'4-> ees'4.-> | % 5
  f'4-> f'4-> f'4.-> | % 6
  f'4-> f'4-> f'4.-> | % 7
  ees'4-> ees'4-> ees'4.-> | % 8
  \break
  \time 3,2 5/4 \key g \minor \mark \default g'2\p^\markup { \italic "legato" } g'4 g'2 | % 9
  fis'2 fis'4 fis'2 | % 10
  g'2 g'4 g'2 | % 11
  g'2 g'4 g'2 | % 12
  bes'2\< bes'4 bes'2 | % 13
  c''2 c''4 c''2 | % 14
  c''4 c''4 c''4 c''2 | % 15
  bes'1~\! bes'4 | % 16
  \break
  \time 2,2,3 7/8 \key c \minor \mark \default ees'4->\f ees'4-> ees'4.-> | % 17
  ees'4-> ees'4-> ees'4.-> | % 18
  f'4-> f'4-> f'4.-> | % 19
  ees'4-> ees'4-> ees'4.-> | % 20
  ees'4-> ees'4-> ees'4.-> | % 21
  f'4-> f'4-> f'4.-> | % 22
  f'4-> f'4-> f'4.-> | % 23
  ees'4-> ees'4-> ees'4.-> | % 24
  \break
  \time 4/4 \key b \major \mark \default r4 dis'4-. r4 dis'4-. | % 25
  r4 e'4-. r4 e'4-. | % 26
  r4 e'4-. r4 e'4-. | % 27
  r4 dis'4-. r4 dis'4-. | % 28
  r4 fis'4-.\< r4 fis'4-. | % 29
  r4 e'4-. r4 e'4-. | % 30
  r4 e'4-. r4 e'4-. | % 31
  r4 dis'4-.\!\ff r4 dis'4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 3" } { \clef "treble" \time 2,2,3 7/8 \key c \minor \mark \default g4->\mf^\markup { \italic "2 + 2 + 3" } g4-> g4.-> | % 1
  g4-> g4-> g4.-> | % 2
  aes4-> aes4-> aes4.-> | % 3
  c'4-> c'4-> c'4.-> | % 4
  c'4-> c'4-> c'4.-> | % 5
  b4-> b4-> b4.-> | % 6
  g4-> g4-> g4.-> | % 7
  g4-> g4-> g4.-> | % 8
  \break
  \time 3,2 5/4 \key g \minor \mark \default d'2\p^\markup { \italic "legato" } bes4 g2 | % 9
  a2 c'4 d'2 | % 10
  bes2 g'4 ees'2 | % 11
  c'2 ees'4 c'2 | % 12
  d'2\< bes4 d'2 | % 13
  g'2 ees'4 c'2 | % 14
  a4 c'4 fis'4 d'2 | % 15
  g1\! r4 | % 16
  \break
  \time 2,2,3 7/8 \key c \minor \mark \default g4->\f g4-> g4.-> | % 17
  g4-> g4-> g4.-> | % 18
  aes4-> aes4-> aes4.-> | % 19
  c'4-> c'4-> c'4.-> | % 20
  c'4-> c'4-> c'4.-> | % 21
  b4-> b4-> b4.-> | % 22
  g4-> g4-> g4.-> | % 23
  g4-> g4-> g4.-> | % 24
  \break
  \time 4/4 \key b \major \mark \default r4 b4-. r4 b4-. | % 25
  r4 b4-. r4 b4-. | % 26
  r4 ais4-. r4 ais4-. | % 27
  r4 b4-. r4 b4-. | % 28
  r4 b4-.\< r4 b4-. | % 29
  r4 gis4-. r4 gis4-. | % 30
  r4 fis4-. r4 fis4-. | % 31
  r4 fis4-.\!\ff r4 fis4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "B. Cl." } { \clef "bass" \time 2,2,3 7/8 \key c \minor \mark \default g4->\mf^\markup { \italic "2 + 2 + 3" } g4-> g4.-> | % 1
  g4-> g4-> g4.-> | % 2
  aes4-> aes4-> aes4.-> | % 3
  c'4-> c'4-> c'4.-> | % 4
  c'4-> c'4-> c'4.-> | % 5
  b4-> b4-> b4.-> | % 6
  g4-> g4-> g4.-> | % 7
  g4-> g4-> g4.-> | % 8
  \break
  \time 3,2 5/4 \key g \minor \mark \default g2\p^\markup { \italic "legato" } g4 g2 | % 9
  fis2 fis4 fis2 | % 10
  g2 g4 g2 | % 11
  g2 g4 g2 | % 12
  bes2\< bes4 bes2 | % 13
  c'2 c'4 c'2 | % 14
  c'4 c'4 c'4 c'2 | % 15
  bes1~\! bes4 | % 16
  \break
  \time 2,2,3 7/8 \key c \minor \mark \default g4->\f g4-> g4.-> | % 17
  g4-> g4-> g4.-> | % 18
  aes4-> aes4-> aes4.-> | % 19
  c'4-> c'4-> c'4.-> | % 20
  c'4-> c'4-> c'4.-> | % 21
  b4-> b4-> b4.-> | % 22
  g4-> g4-> g4.-> | % 23
  g4-> g4-> g4.-> | % 24
  \break
  \time 4/4 \key b \major \mark \default r4 b4-. r4 b4-. | % 25
  r4 b4-. r4 b4-. | % 26
  r4 ais4-. r4 ais4-. | % 27
  r4 b4-. r4 b4-. | % 28
  r4 b4-.\< r4 b4-. | % 29
  r4 gis4-. r4 gis4-. | % 30
  r4 fis4-. r4 fis4-. | % 31
  r4 fis4-.\!\ff r4 fis4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "A. Sx. 1" } { \clef "treble" \time 2,2,3 7/8 \key c \minor \mark \default ees'4->\mf^\markup { \italic "2 + 2 + 3" } ees'4-> ees'4.-> | % 1
  ees'4-> ees'4-> ees'4.-> | % 2
  f'4-> f'4-> f'4.-> | % 3
  ees'4-> ees'4-> ees'4.-> | % 4
  ees'4-> ees'4-> ees'4.-> | % 5
  f'4-> f'4-> f'4.-> | % 6
  f'4-> f'4-> f'4.-> | % 7
  ees'4-> ees'4-> ees'4.-> | % 8
  \break
  \time 3,2 5/4 \key g \minor \mark \default g'2\p^\markup { \italic "legato" } g'4 g'2 | % 9
  fis'2 fis'4 fis'2 | % 10
  g'2 g'4 g'2 | % 11
  g'2 g'4 g'2 | % 12
  bes'2\< bes'4 bes'2 | % 13
  c''2 c''4 c''2 | % 14
  c''4 c''4 c''4 c''2 | % 15
  bes'1~\! bes'4 | % 16
  \break
  \time 2,2,3 7/8 \key c \minor \mark \default ees'4->\f ees'4-> ees'4.-> | % 17
  ees'4-> ees'4-> ees'4.-> | % 18
  f'4-> f'4-> f'4.-> | % 19
  ees'4-> ees'4-> ees'4.-> | % 20
  ees'4-> ees'4-> ees'4.-> | % 21
  f'4-> f'4-> f'4.-> | % 22
  f'4-> f'4-> f'4.-> | % 23
  ees'4-> ees'4-> ees'4.-> | % 24
  \break
  \time 4/4 \key b \major \mark \default r4 dis'4-. r4 dis'4-. | % 25
  r4 e'4-. r4 e'4-. | % 26
  r4 e'4-. r4 e'4-. | % 27
  r4 dis'4-. r4 dis'4-. | % 28
  r4 fis'4-.\< r4 fis'4-. | % 29
  r4 e'4-. r4 e'4-. | % 30
  r4 e'4-. r4 e'4-. | % 31
  r4 dis'4-.\!\ff r4 dis'4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "A. Sx. 2" } { \clef "treble" \time 2,2,3 7/8 \key c \minor \mark \default g4->\mf^\markup { \italic "2 + 2 + 3" } g4-> g4.-> | % 1
  g4-> g4-> g4.-> | % 2
  aes4-> aes4-> aes4.-> | % 3
  c'4-> c'4-> c'4.-> | % 4
  c'4-> c'4-> c'4.-> | % 5
  b4-> b4-> b4.-> | % 6
  g4-> g4-> g4.-> | % 7
  g4-> g4-> g4.-> | % 8
  \break
  \time 3,2 5/4 \key g \minor \mark \default bes2\p^\markup { \italic "legato" } bes4 bes2 | % 9
  c'2 c'4 c'2 | % 10
  ees'2 ees'4 ees'2 | % 11
  ees'2 ees'4 ees'2 | % 12
  d'2\< d'4 d'2 | % 13
  ees'2 ees'4 ees'2 | % 14
  fis'4 fis'4 fis'4 fis'2 | % 15
  g'1~\! g'4 | % 16
  \break
  \time 2,2,3 7/8 \key c \minor \mark \default g4->\f g4-> g4.-> | % 17
  g4-> g4-> g4.-> | % 18
  aes4-> aes4-> aes4.-> | % 19
  c'4-> c'4-> c'4.-> | % 20
  c'4-> c'4-> c'4.-> | % 21
  b4-> b4-> b4.-> | % 22
  g4-> g4-> g4.-> | % 23
  g4-> g4-> g4.-> | % 24
  \break
  \time 4/4 \key b \major \mark \default r4 b4-. r4 b4-. | % 25
  r4 b4-. r4 b4-. | % 26
  r4 ais4-. r4 ais4-. | % 27
  r4 b4-. r4 b4-. | % 28
  r4 b4-.\< r4 b4-. | % 29
  r4 gis4-. r4 gis4-. | % 30
  r4 fis4-. r4 fis4-. | % 31
  r4 fis4-.\!\ff r4 fis4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "T. Sx." } { \clef "treble_8" \time 2,2,3 7/8 \key c \minor \mark \default g4->\mf^\markup { \italic "2 + 2 + 3" } g4-> g4.-> | % 1
  g4-> g4-> g4.-> | % 2
  aes4-> aes4-> aes4.-> | % 3
  c'4-> c'4-> c'4.-> | % 4
  c'4-> c'4-> c'4.-> | % 5
  b4-> b4-> b4.-> | % 6
  g4-> g4-> g4.-> | % 7
  g4-> g4-> g4.-> | % 8
  \break
  \time 3,2 5/4 \key g \minor \mark \default g2\p^\markup { \italic "legato" } g4 g2 | % 9
  fis2 fis4 fis2 | % 10
  g2 g4 g2 | % 11
  g2 g4 g2 | % 12
  bes2\< bes4 bes2 | % 13
  c'2 c'4 c'2 | % 14
  c'4 c'4 c'4 c'2 | % 15
  bes1~\! bes4 | % 16
  \break
  \time 2,2,3 7/8 \key c \minor \mark \default g4->\f g4-> g4.-> | % 17
  g4-> g4-> g4.-> | % 18
  aes4-> aes4-> aes4.-> | % 19
  c'4-> c'4-> c'4.-> | % 20
  c'4-> c'4-> c'4.-> | % 21
  b4-> b4-> b4.-> | % 22
  g4-> g4-> g4.-> | % 23
  g4-> g4-> g4.-> | % 24
  \break
  \time 4/4 \key b \major \mark \default r4 b4-. r4 b4-. | % 25
  r4 b4-. r4 b4-. | % 26
  r4 ais4-. r4 ais4-. | % 27
  r4 b4-. r4 b4-. | % 28
  r4 b4-.\< r4 b4-. | % 29
  r4 gis4-. r4 gis4-. | % 30
  r4 fis4-. r4 fis4-. | % 31
  r4 fis4-.\!\ff r4 fis4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "B. Sx." } { \clef "bass" \time 2,2,3 7/8 \key c \minor \mark \default c8->\mf^\markup { \italic "2 + 2 + 3" } c8-. c8-> c8-. c8-> c8-. g,8-. | % 1
  c8-> c8-. c8-> c8-. c8-> c8-. g,8-. | % 2
  f8-> f8-. f8-> f8-. f8-> f8-. c8-. | % 3
  c8-> c8-. c8-> c8-. c8-> c8-. g,8-. | % 4
  aes,8-> aes,8-. aes,8-> aes,8-. aes,8-> aes,8-. ees8-. | % 5
  g,8-> g,8-. g,8-> g,8-. g,8-> g,8-. d8-. | % 6
  g,8-> g,8-. g,8-> g,8-. g,8-> g,8-. d8-. | % 7
  c8-> c8-. c8-> c8-. c8-> c8-. g,8-. | % 8
  \break
  \time 3,2 5/4 \key g \minor \mark \default g,2\p^\markup { \italic "legato" } g,4 g,2 | % 9
  d2 d4 d2 | % 10
  ees,2 ees,4 ees,2 | % 11
  c,2 c,4 c,2 | % 12
  g,2\< g,4 g,2 | % 13
  c,2 c,4 c,2 | % 14
  d,4 d,4 d,4 d,2 | % 15
  g,1~\! g,4 | % 16
  \break
  \time 2,2,3 7/8 \key c \minor \mark \default c8->\f c8-. c8-> c8-. c8-> c8-. g,8-. | % 17
  c8-> c8-. c8-> c8-. c8-> c8-. g,8-. | % 18
  f8-> f8-. f8-> f8-. f8-> f8-. c8-. | % 19
  c8-> c8-. c8-> c8-. c8-> c8-. g,8-. | % 20
  aes,8-> aes,8-. aes,8-> aes,8-. aes,8-> aes,8-. ees8-. | % 21
  g,8-> g,8-. g,8-> g,8-. g,8-> g,8-. d8-. | % 22
  g,8-> g,8-. g,8-> g,8-. g,8-> g,8-. d8-. | % 23
  c8-> c8-. c8-> c8-. c8-> c8-. g,8-. | % 24
  \break
  \time 4/4 \key b \major \mark \default b,4-. r4 fis,4-. r4 | % 25
  e4-. r4 b,4-. r4 | % 26
  fis4-. r4 cis4-. r4 | % 27
  b,4-. r4 fis,4-. r4 | % 28
  b,4-.\< r4 fis,4-. r4 | % 29
  e4-. r4 b,4-. r4 | % 30
  fis4-. r4 cis4-. r4 | % 31
  b4-.\!\ff r4 fis4-. r4 | % 32
 \bar "|." } >>
\new StaffGroup << \new Staff \with { instrumentName = "Tpt. 1" } { \clef "treble" \time 2,2,3 7/8 \key c \minor \mark \default c'4\mf^\markup { \italic "2 + 2 + 3" } ees'4 g'4. | % 1
  g'4 f'4 ees'4. | % 2
  f'4 aes'4 c''4. | % 3
  g'4 ees'4 c'4. | % 4
  aes'4 c''4 ees''4. | % 5
  d''4 f''4 g''4. | % 6
  b'4 g'4 d''4. | % 7
  c''2. r8 | % 8
  \break
  \time 3,2 5/4 \key g \minor \mark \default R1*5/4 | % 9
  R1*5/4 | % 10
  R1*5/4 | % 11
  R1*5/4 | % 12
  R1*5/4 | % 13
  R1*5/4 | % 14
  R1*5/4 | % 15
  R1*5/4 | % 16
  \break
  \time 2,2,3 7/8 \key c \minor \mark \default c'4\f ees'4 g'4. | % 17
  g'4 f'4 ees'4. | % 18
  f'4 aes'4 c''4. | % 19
  g'4 ees'4 c'4. | % 20
  aes'4 c''4 ees''4. | % 21
  d''4 f''4 g''4. | % 22
  b'4 g'4 d''4. | % 23
  c''2. r8 | % 24
  \break
  \time 4/4 \key b \major \mark \default b4 b8 cis'8 dis'4 fis'4 | % 25
  gis'4 fis'4 e'2 | % 26
  fis'4 ais'8 fis'8 cis'2 | % 27
  b'1 | % 28
  dis'4\< fis'4 b'4 dis''4 | % 29
  e''4 dis''4 cis''4 b'4 | % 30
  ais'4 fis'4 e'4 cis'4 | % 31
  b'2\!\ff b2 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tpt. 2" } { \clef "treble" \time 2,2,3 7/8 \key c \minor \mark \default ees'4->\mf^\markup { \italic "2 + 2 + 3" } ees'4-> ees'4.-> | % 1
  ees'4-> ees'4-> ees'4.-> | % 2
  f'4-> f'4-> f'4.-> | % 3
  ees'4-> ees'4-> ees'4.-> | % 4
  ees'4-> ees'4-> ees'4.-> | % 5
  f'4-> f'4-> f'4.-> | % 6
  f'4-> f'4-> f'4.-> | % 7
  ees'4-> ees'4-> ees'4.-> | % 8
  \break
  \time 3,2 5/4 \key g \minor \mark \default R1*5/4 | % 9
  R1*5/4 | % 10
  R1*5/4 | % 11
  R1*5/4 | % 12
  R1*5/4 | % 13
  R1*5/4 | % 14
  R1*5/4 | % 15
  R1*5/4 | % 16
  \break
  \time 2,2,3 7/8 \key c \minor \mark \default ees'4->\f ees'4-> ees'4.-> | % 17
  ees'4-> ees'4-> ees'4.-> | % 18
  f'4-> f'4-> f'4.-> | % 19
  ees'4-> ees'4-> ees'4.-> | % 20
  ees'4-> ees'4-> ees'4.-> | % 21
  f'4-> f'4-> f'4.-> | % 22
  f'4-> f'4-> f'4.-> | % 23
  ees'4-> ees'4-> ees'4.-> | % 24
  \break
  \time 4/4 \key b \major \mark \default r4 dis'4-. r4 dis'4-. | % 25
  r4 e'4-. r4 e'4-. | % 26
  r4 e'4-. r4 e'4-. | % 27
  r4 dis'4-. r4 dis'4-. | % 28
  r4 fis'4-.\< r4 fis'4-. | % 29
  r4 e'4-. r4 e'4-. | % 30
  r4 e'4-. r4 e'4-. | % 31
  r4 dis'4-.\!\ff r4 dis'4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tpt. 3" } { \clef "treble" \time 2,2,3 7/8 \key c \minor \mark \default g'4->\mf^\markup { \italic "2 + 2 + 3" } g'4-> g'4.-> | % 1
  g'4-> g'4-> g'4.-> | % 2
  aes'4-> aes'4-> aes'4.-> | % 3
  c''4-> c''4-> c''4.-> | % 4
  c''4-> c''4-> c''4.-> | % 5
  b'4-> b'4-> b'4.-> | % 6
  g'4-> g'4-> g'4.-> | % 7
  g'4-> g'4-> g'4.-> | % 8
  \break
  \time 3,2 5/4 \key g \minor \mark \default R1*5/4 | % 9
  R1*5/4 | % 10
  R1*5/4 | % 11
  R1*5/4 | % 12
  R1*5/4 | % 13
  R1*5/4 | % 14
  R1*5/4 | % 15
  R1*5/4 | % 16
  \break
  \time 2,2,3 7/8 \key c \minor \mark \default g'4->\f g'4-> g'4.-> | % 17
  g'4-> g'4-> g'4.-> | % 18
  aes'4-> aes'4-> aes'4.-> | % 19
  c''4-> c''4-> c''4.-> | % 20
  c''4-> c''4-> c''4.-> | % 21
  b'4-> b'4-> b'4.-> | % 22
  g'4-> g'4-> g'4.-> | % 23
  g'4-> g'4-> g'4.-> | % 24
  \break
  \time 4/4 \key b \major \mark \default r4 b'4-. r4 b'4-. | % 25
  r4 b'4-. r4 b'4-. | % 26
  r4 ais'4-. r4 ais'4-. | % 27
  r4 b'4-. r4 b'4-. | % 28
  r4 b'4-.\< r4 b'4-. | % 29
  r4 gis'4-. r4 gis'4-. | % 30
  r4 fis'4-. r4 fis'4-. | % 31
  r4 fis'4-.\!\ff r4 fis'4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Hn. 1" } { \clef "treble" \time 2,2,3 7/8 \key c \minor \mark \default ees'4->\mf^\markup { \italic "2 + 2 + 3" } ees'4-> ees'4.-> | % 1
  ees'4-> ees'4-> ees'4.-> | % 2
  f'4-> f'4-> f'4.-> | % 3
  ees'4-> ees'4-> ees'4.-> | % 4
  ees'4-> ees'4-> ees'4.-> | % 5
  f'4-> f'4-> f'4.-> | % 6
  f'4-> f'4-> f'4.-> | % 7
  ees'4-> ees'4-> ees'4.-> | % 8
  \break
  \time 3,2 5/4 \key g \minor \mark \default g'2\p^\markup { \italic "legato" } g'4 g'2 | % 9
  fis'2 fis'4 fis'2 | % 10
  g'2 g'4 g'2 | % 11
  g'2 g'4 g'2 | % 12
  bes'2\< bes'4 bes'2 | % 13
  c''2 c''4 c''2 | % 14
  c''4 c''4 c''4 c''2 | % 15
  bes'1~\! bes'4 | % 16
  \break
  \time 2,2,3 7/8 \key c \minor \mark \default ees'4->\f ees'4-> ees'4.-> | % 17
  ees'4-> ees'4-> ees'4.-> | % 18
  f'4-> f'4-> f'4.-> | % 19
  ees'4-> ees'4-> ees'4.-> | % 20
  ees'4-> ees'4-> ees'4.-> | % 21
  f'4-> f'4-> f'4.-> | % 22
  f'4-> f'4-> f'4.-> | % 23
  ees'4-> ees'4-> ees'4.-> | % 24
  \break
  \time 4/4 \key b \major \mark \default r4 dis'4-. r4 dis'4-. | % 25
  r4 e'4-. r4 e'4-. | % 26
  r4 e'4-. r4 e'4-. | % 27
  r4 dis'4-. r4 dis'4-. | % 28
  r4 fis'4-.\< r4 fis'4-. | % 29
  r4 e'4-. r4 e'4-. | % 30
  r4 e'4-. r4 e'4-. | % 31
  r4 dis'4-.\!\ff r4 dis'4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Hn. 2" } { \clef "treble" \time 2,2,3 7/8 \key c \minor \mark \default g4->\mf^\markup { \italic "2 + 2 + 3" } g4-> g4.-> | % 1
  g4-> g4-> g4.-> | % 2
  aes4-> aes4-> aes4.-> | % 3
  c'4-> c'4-> c'4.-> | % 4
  c'4-> c'4-> c'4.-> | % 5
  b4-> b4-> b4.-> | % 6
  g4-> g4-> g4.-> | % 7
  g4-> g4-> g4.-> | % 8
  \break
  \time 3,2 5/4 \key g \minor \mark \default bes2\p^\markup { \italic "legato" } bes4 bes2 | % 9
  c'2 c'4 c'2 | % 10
  ees'2 ees'4 ees'2 | % 11
  ees'2 ees'4 ees'2 | % 12
  d'2\< d'4 d'2 | % 13
  ees'2 ees'4 ees'2 | % 14
  fis'4 fis'4 fis'4 fis'2 | % 15
  g'1~\! g'4 | % 16
  \break
  \time 2,2,3 7/8 \key c \minor \mark \default g4->\f g4-> g4.-> | % 17
  g4-> g4-> g4.-> | % 18
  aes4-> aes4-> aes4.-> | % 19
  c'4-> c'4-> c'4.-> | % 20
  c'4-> c'4-> c'4.-> | % 21
  b4-> b4-> b4.-> | % 22
  g4-> g4-> g4.-> | % 23
  g4-> g4-> g4.-> | % 24
  \break
  \time 4/4 \key b \major \mark \default r4 b4-. r4 b4-. | % 25
  r4 b4-. r4 b4-. | % 26
  r4 ais4-. r4 ais4-. | % 27
  r4 b4-. r4 b4-. | % 28
  r4 b4-.\< r4 b4-. | % 29
  r4 gis4-. r4 gis4-. | % 30
  r4 fis4-. r4 fis4-. | % 31
  r4 fis4-.\!\ff r4 fis4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 1" } { \clef "bass" \time 2,2,3 7/8 \key c \minor \mark \default ees4->\mf^\markup { \italic "2 + 2 + 3" } ees4-> ees4.-> | % 1
  ees4-> ees4-> ees4.-> | % 2
  f4-> f4-> f4.-> | % 3
  ees4-> ees4-> ees4.-> | % 4
  ees4-> ees4-> ees4.-> | % 5
  f4-> f4-> f4.-> | % 6
  f4-> f4-> f4.-> | % 7
  ees4-> ees4-> ees4.-> | % 8
  \break
  \time 3,2 5/4 \key g \minor \mark \default R1*5/4 | % 9
  R1*5/4 | % 10
  R1*5/4 | % 11
  R1*5/4 | % 12
  R1*5/4 | % 13
  R1*5/4 | % 14
  R1*5/4 | % 15
  R1*5/4 | % 16
  \break
  \time 2,2,3 7/8 \key c \minor \mark \default ees4->\f ees4-> ees4.-> | % 17
  ees4-> ees4-> ees4.-> | % 18
  f4-> f4-> f4.-> | % 19
  ees4-> ees4-> ees4.-> | % 20
  ees4-> ees4-> ees4.-> | % 21
  f4-> f4-> f4.-> | % 22
  f4-> f4-> f4.-> | % 23
  ees4-> ees4-> ees4.-> | % 24
  \break
  \time 4/4 \key b \major \mark \default r4 dis4-. r4 dis4-. | % 25
  r4 e4-. r4 e4-. | % 26
  r4 e4-. r4 e4-. | % 27
  r4 dis4-. r4 dis4-. | % 28
  r4 fis4-.\< r4 fis4-. | % 29
  r4 e4-. r4 e4-. | % 30
  r4 e4-. r4 e4-. | % 31
  r4 dis4-.\!\ff r4 dis4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 2" } { \clef "bass" \time 2,2,3 7/8 \key c \minor \mark \default g4->\mf^\markup { \italic "2 + 2 + 3" } g4-> g4.-> | % 1
  g4-> g4-> g4.-> | % 2
  aes4-> aes4-> aes4.-> | % 3
  c'4-> c'4-> c'4.-> | % 4
  c'4-> c'4-> c'4.-> | % 5
  b4-> b4-> b4.-> | % 6
  g4-> g4-> g4.-> | % 7
  g4-> g4-> g4.-> | % 8
  \break
  \time 3,2 5/4 \key g \minor \mark \default R1*5/4 | % 9
  R1*5/4 | % 10
  R1*5/4 | % 11
  R1*5/4 | % 12
  R1*5/4 | % 13
  R1*5/4 | % 14
  R1*5/4 | % 15
  R1*5/4 | % 16
  \break
  \time 2,2,3 7/8 \key c \minor \mark \default g4->\f g4-> g4.-> | % 17
  g4-> g4-> g4.-> | % 18
  aes4-> aes4-> aes4.-> | % 19
  c'4-> c'4-> c'4.-> | % 20
  c'4-> c'4-> c'4.-> | % 21
  b4-> b4-> b4.-> | % 22
  g4-> g4-> g4.-> | % 23
  g4-> g4-> g4.-> | % 24
  \break
  \time 4/4 \key b \major \mark \default r4 b4-. r4 b4-. | % 25
  r4 b4-. r4 b4-. | % 26
  r4 ais4-. r4 ais4-. | % 27
  r4 b4-. r4 b4-. | % 28
  r4 b4-.\< r4 b4-. | % 29
  r4 gis4-. r4 gis4-. | % 30
  r4 fis4-. r4 fis4-. | % 31
  r4 fis4-.\!\ff r4 fis4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 3" } { \clef "bass" \time 2,2,3 7/8 \key c \minor \mark \default c8->\mf^\markup { \italic "2 + 2 + 3" } c8-. c8-> c8-. c8-> c8-. g,8-. | % 1
  c8-> c8-. c8-> c8-. c8-> c8-. g,8-. | % 2
  f8-> f8-. f8-> f8-. f8-> f8-. c8-. | % 3
  c8-> c8-. c8-> c8-. c8-> c8-. g,8-. | % 4
  aes,8-> aes,8-. aes,8-> aes,8-. aes,8-> aes,8-. ees8-. | % 5
  g,8-> g,8-. g,8-> g,8-. g,8-> g,8-. d8-. | % 6
  g,8-> g,8-. g,8-> g,8-. g,8-> g,8-. d8-. | % 7
  c8-> c8-. c8-> c8-. c8-> c8-. g,8-. | % 8
  \break
  \time 3,2 5/4 \key g \minor \mark \default R1*5/4 | % 9
  R1*5/4 | % 10
  R1*5/4 | % 11
  R1*5/4 | % 12
  R1*5/4 | % 13
  R1*5/4 | % 14
  R1*5/4 | % 15
  R1*5/4 | % 16
  \break
  \time 2,2,3 7/8 \key c \minor \mark \default c8->\f c8-. c8-> c8-. c8-> c8-. g,8-. | % 17
  c8-> c8-. c8-> c8-. c8-> c8-. g,8-. | % 18
  f8-> f8-. f8-> f8-. f8-> f8-. c8-. | % 19
  c8-> c8-. c8-> c8-. c8-> c8-. g,8-. | % 20
  aes,8-> aes,8-. aes,8-> aes,8-. aes,8-> aes,8-. ees8-. | % 21
  g,8-> g,8-. g,8-> g,8-. g,8-> g,8-. d8-. | % 22
  g,8-> g,8-. g,8-> g,8-. g,8-> g,8-. d8-. | % 23
  c8-> c8-. c8-> c8-. c8-> c8-. g,8-. | % 24
  \break
  \time 4/4 \key b \major \mark \default b,4-. r4 fis,4-. r4 | % 25
  e4-. r4 b,4-. r4 | % 26
  fis4-. r4 cis4-. r4 | % 27
  b,4-. r4 fis,4-. r4 | % 28
  b,4-.\< r4 fis,4-. r4 | % 29
  e4-. r4 b,4-. r4 | % 30
  fis4-. r4 cis4-. r4 | % 31
  b4-.\!\ff r4 fis4-. r4 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Euph." } { \clef "bass" \time 2,2,3 7/8 \key c \minor \mark \default g4->\mf^\markup { \italic "2 + 2 + 3" } g4-> g4.-> | % 1
  g4-> g4-> g4.-> | % 2
  aes4-> aes4-> aes4.-> | % 3
  c'4-> c'4-> c'4.-> | % 4
  c'4-> c'4-> c'4.-> | % 5
  b4-> b4-> b4.-> | % 6
  g4-> g4-> g4.-> | % 7
  g4-> g4-> g4.-> | % 8
  \break
  \time 3,2 5/4 \key g \minor \mark \default g2\p^\markup { \italic "legato" } g4 g2 | % 9
  fis2 fis4 fis2 | % 10
  g2 g4 g2 | % 11
  g2 g4 g2 | % 12
  bes2\< bes4 bes2 | % 13
  c'2 c'4 c'2 | % 14
  c'4 c'4 c'4 c'2 | % 15
  bes1~\! bes4 | % 16
  \break
  \time 2,2,3 7/8 \key c \minor \mark \default g4->\f g4-> g4.-> | % 17
  g4-> g4-> g4.-> | % 18
  aes4-> aes4-> aes4.-> | % 19
  c'4-> c'4-> c'4.-> | % 20
  c'4-> c'4-> c'4.-> | % 21
  b4-> b4-> b4.-> | % 22
  g4-> g4-> g4.-> | % 23
  g4-> g4-> g4.-> | % 24
  \break
  \time 4/4 \key b \major \mark \default r4 b4-. r4 b4-. | % 25
  r4 b4-. r4 b4-. | % 26
  r4 ais4-. r4 ais4-. | % 27
  r4 b4-. r4 b4-. | % 28
  r4 b4-.\< r4 b4-. | % 29
  r4 gis4-. r4 gis4-. | % 30
  r4 fis4-. r4 fis4-. | % 31
  r4 fis4-.\!\ff r4 fis4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Euph. TC" } { \clef "bass" \time 2,2,3 7/8 \key c \minor \mark \default g4->\mf^\markup { \italic "2 + 2 + 3" } g4-> g4.-> | % 1
  g4-> g4-> g4.-> | % 2
  aes4-> aes4-> aes4.-> | % 3
  c'4-> c'4-> c'4.-> | % 4
  c'4-> c'4-> c'4.-> | % 5
  b4-> b4-> b4.-> | % 6
  g4-> g4-> g4.-> | % 7
  g4-> g4-> g4.-> | % 8
  \break
  \time 3,2 5/4 \key g \minor \mark \default g2\p^\markup { \italic "legato" } g4 g2 | % 9
  fis2 fis4 fis2 | % 10
  g2 g4 g2 | % 11
  g2 g4 g2 | % 12
  bes2\< bes4 bes2 | % 13
  c'2 c'4 c'2 | % 14
  c'4 c'4 c'4 c'2 | % 15
  bes1~\! bes4 | % 16
  \break
  \time 2,2,3 7/8 \key c \minor \mark \default g4->\f g4-> g4.-> | % 17
  g4-> g4-> g4.-> | % 18
  aes4-> aes4-> aes4.-> | % 19
  c'4-> c'4-> c'4.-> | % 20
  c'4-> c'4-> c'4.-> | % 21
  b4-> b4-> b4.-> | % 22
  g4-> g4-> g4.-> | % 23
  g4-> g4-> g4.-> | % 24
  \break
  \time 4/4 \key b \major \mark \default r4 b4-. r4 b4-. | % 25
  r4 b4-. r4 b4-. | % 26
  r4 ais4-. r4 ais4-. | % 27
  r4 b4-. r4 b4-. | % 28
  r4 b4-.\< r4 b4-. | % 29
  r4 gis4-. r4 gis4-. | % 30
  r4 fis4-. r4 fis4-. | % 31
  r4 fis4-.\!\ff r4 fis4-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tuba" } { \clef "bass" \time 2,2,3 7/8 \key c \minor \mark \default c,8->\mf^\markup { \italic "2 + 2 + 3" } c,8-. c,8-> c,8-. c,8-> c,8-. g,,8-. | % 1
  c,8-> c,8-. c,8-> c,8-. c,8-> c,8-. g,,8-. | % 2
  f,8-> f,8-. f,8-> f,8-. f,8-> f,8-. c,8-. | % 3
  c,8-> c,8-. c,8-> c,8-. c,8-> c,8-. g,,8-. | % 4
  aes,,8-> aes,,8-. aes,,8-> aes,,8-. aes,,8-> aes,,8-. ees,8-. | % 5
  g,,8-> g,,8-. g,,8-> g,,8-. g,,8-> g,,8-. d,8-. | % 6
  g,,8-> g,,8-. g,,8-> g,,8-. g,,8-> g,,8-. d,8-. | % 7
  c,8-> c,8-. c,8-> c,8-. c,8-> c,8-. g,,8-. | % 8
  \break
  \time 3,2 5/4 \key g \minor \mark \default R1*5/4 | % 9
  R1*5/4 | % 10
  R1*5/4 | % 11
  R1*5/4 | % 12
  R1*5/4 | % 13
  R1*5/4 | % 14
  R1*5/4 | % 15
  R1*5/4 | % 16
  \break
  \time 2,2,3 7/8 \key c \minor \mark \default c,8->\f c,8-. c,8-> c,8-. c,8-> c,8-. g,,8-. | % 17
  c,8-> c,8-. c,8-> c,8-. c,8-> c,8-. g,,8-. | % 18
  f,8-> f,8-. f,8-> f,8-. f,8-> f,8-. c,8-. | % 19
  c,8-> c,8-. c,8-> c,8-. c,8-> c,8-. g,,8-. | % 20
  aes,,8-> aes,,8-. aes,,8-> aes,,8-. aes,,8-> aes,,8-. ees,8-. | % 21
  g,,8-> g,,8-. g,,8-> g,,8-. g,,8-> g,,8-. d,8-. | % 22
  g,,8-> g,,8-. g,,8-> g,,8-. g,,8-> g,,8-. d,8-. | % 23
  c,8-> c,8-. c,8-> c,8-. c,8-> c,8-. g,,8-. | % 24
  \break
  \time 4/4 \key b \major \mark \default b,,4-. r4 fis,,4-. r4 | % 25
  e,4-. r4 b,,4-. r4 | % 26
  fis,4-. r4 cis,4-. r4 | % 27
  b,,4-. r4 fis,,4-. r4 | % 28
  b,,4-.\< r4 fis,,4-. r4 | % 29
  e,4-. r4 b,,4-. r4 | % 30
  fis,4-. r4 cis,4-. r4 | % 31
  b,4-.\!\ff r4 fis,4-. r4 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bass" } { \clef "bass" \time 2,2,3 7/8 \key c \minor \mark \default c,8->\mf^\markup { \italic "2 + 2 + 3" } c,8-. c,8-> c,8-. c,8-> c,8-. g,,8-. | % 1
  c,8-> c,8-. c,8-> c,8-. c,8-> c,8-. g,,8-. | % 2
  f,8-> f,8-. f,8-> f,8-. f,8-> f,8-. c,8-. | % 3
  c,8-> c,8-. c,8-> c,8-. c,8-> c,8-. g,,8-. | % 4
  aes,,8-> aes,,8-. aes,,8-> aes,,8-. aes,,8-> aes,,8-. ees,8-. | % 5
  g,,8-> g,,8-. g,,8-> g,,8-. g,,8-> g,,8-. d,8-. | % 6
  g,,8-> g,,8-. g,,8-> g,,8-. g,,8-> g,,8-. d,8-. | % 7
  c,8-> c,8-. c,8-> c,8-. c,8-> c,8-. g,,8-. | % 8
  \break
  \time 3,2 5/4 \key g \minor \mark \default g,2\p^\markup { \italic "legato" } g,4 g,2 | % 9
  d2 d4 d2 | % 10
  ees,2 ees,4 ees,2 | % 11
  c,2 c,4 c,2 | % 12
  g,2\< g,4 g,2 | % 13
  c,2 c,4 c,2 | % 14
  d,4 d,4 d,4 d,2 | % 15
  g,1~\! g,4 | % 16
  \break
  \time 2,2,3 7/8 \key c \minor \mark \default c,8->\f c,8-. c,8-> c,8-. c,8-> c,8-. g,,8-. | % 17
  c,8-> c,8-. c,8-> c,8-. c,8-> c,8-. g,,8-. | % 18
  f,8-> f,8-. f,8-> f,8-. f,8-> f,8-. c,8-. | % 19
  c,8-> c,8-. c,8-> c,8-. c,8-> c,8-. g,,8-. | % 20
  aes,,8-> aes,,8-. aes,,8-> aes,,8-. aes,,8-> aes,,8-. ees,8-. | % 21
  g,,8-> g,,8-. g,,8-> g,,8-. g,,8-> g,,8-. d,8-. | % 22
  g,,8-> g,,8-. g,,8-> g,,8-. g,,8-> g,,8-. d,8-. | % 23
  c,8-> c,8-. c,8-> c,8-. c,8-> c,8-. g,,8-. | % 24
  \break
  \time 4/4 \key b \major \mark \default b,,4-. r4 fis,,4-. r4 | % 25
  e,4-. r4 b,,4-. r4 | % 26
  fis,4-. r4 cis,4-. r4 | % 27
  b,,4-. r4 fis,,4-. r4 | % 28
  b,,4-.\< r4 fis,,4-. r4 | % 29
  e,4-. r4 b,,4-. r4 | % 30
  fis,4-. r4 cis,4-. r4 | % 31
  b,4-.\!\ff r4 fis,4-. r4 | % 32
 \bar "|." } >>
\new StaffGroup << \new Staff \with { instrumentName = "Timp." } { \clef "bass" \time 2,2,3 7/8 \mark \default c4->\mf^\markup { \italic "2 + 2 + 3" } c4-> c4-> r8 | % 1
  c4-> c4-> c4-> r8 | % 2
  c4-> c4-> c4-> r8 | % 3
  c4-> c4-> c4-> r8 | % 4
  c4-> c4-> c4-> r8 | % 5
  g,4-> g,4-> g,4-> r8 | % 6
  g,4-> g,4-> g,4-> r8 | % 7
  c4-> c4-> c4-> r8 | % 8
  \break
  \time 3,2 5/4 \mark \default g,1--\p^\markup { \italic "legato" } r4 | % 9
  R1*5/4 | % 10
  g,1-- r4 | % 11
  R1*5/4 | % 12
  g,1--\< r4 | % 13
  R1*5/4 | % 14
  d,1-- r4 | % 15
  g,1--\! r4 | % 16
  \break
  \time 2,2,3 7/8 \mark \default c4->\f c4-> c4-> r8 | % 17
  c4-> c4-> c4-> r8 | % 18
  c4-> c4-> c4-> r8 | % 19
  c4-> c4-> c4-> r8 | % 20
  c4-> c4-> c4-> r8 | % 21
  g,4-> g,4-> g,4-> r8 | % 22
  g,4-> g,4-> g,4-> r8 | % 23
  c4-> c4-> c4-> r8 | % 24
  \break
  \time 4/4 \mark \default b,2-. b,2-. | % 25
  b,2.-. b,4-. | % 26
  fis,2-. fis,2-. | % 27
  b,2-. b,2-. | % 28
  b,2-.\< b,2-. | % 29
  b,2.-. b,4-. | % 30
  fis,2-. fis,2-. | % 31
  b,2-.\!\ff b,2-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Mal." } { \clef "treble" \time 2,2,3 7/8 \key c \minor \mark \default g'8->\mf^\markup { \italic "2 + 2 + 3" } c''8-. c''8-> ees''8-. ees''8-> g''8-. c'''8-. | % 1
  c''8-> ees''8-. ees''8-> g''8-. g''8-> c'''8-. g'8-. | % 2
  f'8-> aes'8-. aes'8-> c''8-. c''8-> f''8-. aes''8-. | % 3
  c''8-> ees''8-. ees''8-> g''8-. g''8-> c'''8-. g'8-. | % 4
  aes'8-> c''8-. c''8-> ees''8-. ees''8-> aes''8-. c'''8-. | % 5
  g'8-> b'8-. b'8-> d''8-. d''8-> f''8-. g''8-. | % 6
  f'8-> g'8-. g'8-> b'8-. b'8-> d''8-. f''8-. | % 7
  c''8-> ees''8-. ees''8-> g''8-. g''8-> c'''8-. g'8-. | % 8
  \break
  \time 3,2 5/4 \key g \minor \mark \default g''4--\p^\markup { \italic "legato" } r4 d''4-- r2 | % 9
  fis''4-- r4 d''4-- r2 | % 10
  g''4-- r4 ees''4-- r2 | % 11
  c'''4-- r4 g''4-- r2 | % 12
  g''4--\< r4 d''4-- r2 | % 13
  c'''4-- r4 g''4-- r2 | % 14
  d''4-- r4 c''4-- r2 | % 15
  bes''4--\! r4 g''4-- r2 | % 16
  \break
  \time 2,2,3 7/8 \key c \minor \mark \default g'8->\f c''8-. c''8-> ees''8-. ees''8-> g''8-. c'''8-. | % 17
  c''8-> ees''8-. ees''8-> g''8-. g''8-> c'''8-. g'8-. | % 18
  f'8-> aes'8-. aes'8-> c''8-. c''8-> f''8-. aes''8-. | % 19
  c''8-> ees''8-. ees''8-> g''8-. g''8-> c'''8-. g'8-. | % 20
  aes'8-> c''8-. c''8-> ees''8-. ees''8-> aes''8-. c'''8-. | % 21
  g'8-> b'8-. b'8-> d''8-. d''8-> f''8-. g''8-. | % 22
  f'8-> g'8-. g'8-> b'8-. b'8-> d''8-. f''8-. | % 23
  c''8-> ees''8-. ees''8-> g''8-. g''8-> c'''8-. g'8-. | % 24
  \break
  \time 4/4 \key b \major \mark \default r4 b'4-. r4 dis''4-. | % 25
  r4 e''4-. r4 gis''4-. | % 26
  r4 ais'4-. r4 cis''4-. | % 27
  fis'4-> b'4-. dis''4-. fis''4-. | % 28
  r4 b'4-.\< r4 dis''4-. | % 29
  r4 e''4-. r4 gis''4-. | % 30
  r4 ais'4-. r4 cis''4-. | % 31
  fis'4->\!\ff b'4-. dis''4-. fis''4-. | % 32
 \bar "|." }
\new DrumStaff \with { instrumentName = "S.D." \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table #'((snare default #f 0) (sidestick cross #f 0))) \override Clef.stencil = ##f } \drummode { \time 2,2,3 7/8 \mark \default r4 sn8->\mf^\markup { \italic "2 + 2 + 3" } r2 | % 1
  r4 sn8-> r8 sn8-> sn8 r8 | % 2
  r4 sn8-> r2 | % 3
  sn8-> r4. sn16 sn16 sn16 sn16 sn16 sn16-> | % 4
  r4 sn8-> r2 | % 5
  r4 sn8-> r8 sn8-> sn8 r8 | % 6
  r4 sn8-> r2 | % 7
  sn8-> r4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 8
  \break
  \time 3,2 5/4 \mark \default R1*5/4 | % 9
  R1*5/4 | % 10
  R1*5/4 | % 11
  R1*5/4 | % 12
  R1*5/4 | % 13
  R1*5/4 | % 14
  R1*5/4 | % 15
  sn1:32 sn4:32 | % 16
  \break
  \time 2,2,3 7/8 \mark \default r4 sn8->\f r2 | % 17
  r4 sn8-> r8 sn8-> sn8 r8 | % 18
  r4 sn8-> r2 | % 19
  sn8-> r4. sn16 sn16 sn16 sn16 sn16 sn16-> | % 20
  r4 sn8-> r2 | % 21
  r4 sn8-> r8 sn8-> sn8 r8 | % 22
  r4 sn8-> r2 | % 23
  sn8-> r4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 24
  \break
  \time 4/4 \mark \default sn4-> sn4 sn4-> sn4 | % 25
  sn4.-> sn8 sn4-> sn4 | % 26
  sn4-> sn8 sn8 sn4-> sn8 sn8 | % 27
  sn4-> sn4 sn8 sn8 sn8 sn8 | % 28
  sn4->\< sn4 sn4-> sn4 | % 29
  sn4.-> sn8 sn4-> sn4 | % 30
  sn4-> sn8 sn8 sn4-> sn8 sn8 | % 31
  sn4->\!\ff sn4 sn8 sn8 sn8 sn8 | % 32
 \bar "|." }
\new DrumStaff \with { instrumentName = "B.D./Aux" \override StaffSymbol.line-positions = #'(-1 1) drumStyleTable = #(alist->hash-table #'((bassdrum default #f -1) (crashcymbal cross #f 1) (ridecymbal cross #f 1))) \override Clef.stencil = ##f } \drummode { \time 2,2,3 7/8 \mark \default bd4->\mf^\markup { \italic "2 + 2 + 3" } bd4-> bd4-> r8 | % 1
  bd4-> bd4-> bd4-> r8 | % 2
  bd4-> <bd cymr>8-> r8 bd4-> r8 | % 3
  bd4-> bd4-> bd4-> r8 | % 4
  bd4-> bd4-> bd4-> r8 | % 5
  bd4-> bd4-> bd4-> r8 | % 6
  bd4-> <bd cymr>8-> r8 bd4-> r8 | % 7
  bd4-> bd4-> bd4-> r8 | % 8
  \break
  \time 3,2 5/4 \mark \default R1*5/4 | % 9
  R1*5/4 | % 10
  R1*5/4 | % 11
  R1*5/4 | % 12
  R1*5/4 | % 13
  R1*5/4 | % 14
  R1*5/4 | % 15
  R1*5/4 | % 16
  \break
  \time 2,2,3 7/8 \mark \default <bd cymc>4->\f bd4-> bd4-> r8 | % 17
  bd4-> bd4-> bd4-> r8 | % 18
  bd4-> <bd cymr>8-> r8 bd4-> r8 | % 19
  bd4-> bd4-> bd4-> r8 | % 20
  bd4-> bd4-> bd4-> r8 | % 21
  bd4-> bd4-> bd4-> r8 | % 22
  bd4-> <bd cymr>8-> r8 bd4-> r8 | % 23
  bd4-> bd4-> bd4-> r8 | % 24
  \break
  \time 4/4 \mark \default <bd cymc>2-> bd2 | % 25
  bd2 bd4 bd4 | % 26
  bd2 <bd cymr>2 | % 27
  bd2 bd4 bd4 | % 28
  bd2\< bd2 | % 29
  bd2 bd4 bd4 | % 30
  bd2 <bd cymr>2 | % 31
  <bd cymc>2->\!\ff bd4 bd4 | % 32
 \bar "|." } >> >> } }

\bookpart { \header { title = "No. 50"  footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \header { piece = "No. 50" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4. Play the accents sharply, make the chorus bigger than the verse, and let the key change lift the whole band." } << \new StaffGroup << \new Staff \with { instrumentName = "Fl. 1" } { \clef "treble" \time 4/4 \key e \minor \tempo "Driving rock" 4 = 126 \mark \default b''4.\mf^\markup { \italic "straight eighths" } g''8 e''4 g''4 | % 1
  c'''4. b''8 g''4 e''4 | % 2
  g''4. b''8 d'''4 b''4 | % 3
  d'''4. b''8 fis''4 a''4 | % 4
  e'''4. d'''8 b''4 g''4 | % 5
  c'''4. b''8 g''4 b''4 | % 6
  a''4. c'''8 e'''4 c'''4 | % 7
  b''2 dis'''4 b''4 | % 8
  \break
  \key g \major \mark \default g'4.\f^\markup { \italic "chorus: open up" } b'8 d''2 | % 9
  d''4. fis''8 d''4 a'4 | % 10
  e''4. d''8 b'4 g'4 | % 11
  c''4. e''8 g''4 e''4 | % 12
  g'4.\< b'8 d''4 g''4 | % 13
  a''4. g''8 fis''4 d''4 | % 14
  c''4. b'8 c''4 e''4 | % 15
  d''1\! | % 16
  \break
  \key e \minor \mark \default r4 e'''4->\mp r4 e'''4-> | % 17
  r4 e'''4-> r4 e'''4-> | % 18
  r4 b''4-> r4 b''4-> | % 19
  r4 a''4-> r4 a''8-> a''8-> | % 20
  r4 g''4->\< r4 g''4-> | % 21
  r4 g''4-> r4 g''4-> | % 22
  r4 a''4-> r4 a''4-> | % 23
  r4 g''4->\! r4 g''8-> g''8-> | % 24
  \break
  \key a \major \mark \default a'4.\ff^\markup { \italic "key change: lift" } cis''8 e''2 | % 25
  e''4. gis''8 e''4 b'4 | % 26
  fis''4. e''8 cis''4 a'4 | % 27
  d''4. fis''8 a''4 fis''4 | % 28
  a'4. cis''8 e''4 a''4 | % 29
  e''4. a''8 gis''4 e''4 | % 30
  d''4. cis''8 d''4 fis''4 | % 31
  e''1 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Fl. 2" } { \clef "treble" \time 4/4 \key e \minor \mark \default r4 e''4->\mf^\markup { \italic "straight eighths" } r4 e''4-> | % 1
  r4 e''4-> r4 e''4-> | % 2
  r4 b'4-> r4 b'4-> | % 3
  r4 a'4-> r4 a'8-> a'8-> | % 4
  r4 g'4-> r4 g'4-> | % 5
  r4 c''4-> r4 c''4-> | % 6
  r4 c''4-> r4 c''4-> | % 7
  r4 b'4-> r4 b'8-> b'8-> | % 8
  \break
  \key g \major \mark \default r4 g''4->\f^\markup { \italic "chorus: open up" } r4 g''4-> | % 9
  r4 fis''4-> r4 fis''4-> | % 10
  r4 e''4-> r4 e''4-> | % 11
  r4 e''4-> r4 e''8-> e''8-> | % 12
  r4 b'4->\< r4 b'4-> | % 13
  r4 d''4-> r4 d''4-> | % 14
  r4 e''4-> r4 e''4-> | % 15
  r4 d''4->\! r4 d''8-> d''8-> | % 16
  \break
  \key e \minor \mark \default b'4.\mp g'8 e'4 g'4 | % 17
  c''4. b'8 g'4 e'4 | % 18
  g'4. b'8 d''4 b'4 | % 19
  d''4. b'8 fis'4 a'4 | % 20
  e''4.\< d''8 b'4 g'4 | % 21
  c''4. b'8 g'4 b'4 | % 22
  a'4. c''8 e''4 c''4 | % 23
  e'1\! | % 24
  \break
  \key a \major \mark \default r4 cis''4->\ff^\markup { \italic "key change: lift" } r4 cis''4-> | % 25
  r4 b'4-> r4 b'4-> | % 26
  r4 a'4-> r4 a'4-> | % 27
  r4 a'4-> r4 a'8-> a'8-> | % 28
  r4 a'4-> r4 a'4-> | % 29
  r4 gis'4-> r4 gis'4-> | % 30
  r4 a'4-> r4 a'4-> | % 31
  r4 gis'4-> r4 gis'8-> gis'8-> | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Ob. 1" } { \clef "treble" \time 4/4 \key e \minor \mark \default b'4.\mf^\markup { \italic "straight eighths" } g'8 e'4 g'4 | % 1
  c''4. b'8 g'4 e'4 | % 2
  g'4. b'8 d''4 b'4 | % 3
  d''4. b'8 fis'4 a'4 | % 4
  e''4. d''8 b'4 g'4 | % 5
  c''4. b'8 g'4 b'4 | % 6
  a'4. c''8 e''4 c''4 | % 7
  b'2 dis''4 b'4 | % 8
  \break
  \key g \major \mark \default g'4.\f^\markup { \italic "chorus: open up" } b'8 d''2 | % 9
  d''4. fis''8 d''4 a'4 | % 10
  e''4. d''8 b'4 g'4 | % 11
  c''4. e''8 g''4 e''4 | % 12
  g'4.\< b'8 d''4 g''4 | % 13
  a''4. g''8 fis''4 d''4 | % 14
  c''4. b'8 c''4 e''4 | % 15
  d''1\! | % 16
  \break
  \key e \minor \mark \default r4 e''4->\mp r4 e''4-> | % 17
  r4 e''4-> r4 e''4-> | % 18
  r4 b'4-> r4 b'4-> | % 19
  r4 a'4-> r4 a'8-> a'8-> | % 20
  r4 g'4->\< r4 g'4-> | % 21
  r4 g'4-> r4 g'4-> | % 22
  r4 a'4-> r4 a'4-> | % 23
  r4 g'4->\! r4 g'8-> g'8-> | % 24
  \break
  \key a \major \mark \default a'4.\ff^\markup { \italic "key change: lift" } cis''8 e''2 | % 25
  e''4. gis''8 e''4 b'4 | % 26
  fis''4. e''8 cis''4 a'4 | % 27
  d''4. fis''8 a''4 fis''4 | % 28
  a'4. cis''8 e''4 a''4 | % 29
  e''4. a''8 gis''4 e''4 | % 30
  d''4. cis''8 d''4 fis''4 | % 31
  e''1 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Ob. 2" } { \clef "treble" \time 4/4 \key e \minor \mark \default r4 e''4->\mf^\markup { \italic "straight eighths" } r4 e''4-> | % 1
  r4 e''4-> r4 e''4-> | % 2
  r4 b'4-> r4 b'4-> | % 3
  r4 a'4-> r4 a'8-> a'8-> | % 4
  r4 g'4-> r4 g'4-> | % 5
  r4 c''4-> r4 c''4-> | % 6
  r4 c''4-> r4 c''4-> | % 7
  r4 b'4-> r4 b'8-> b'8-> | % 8
  \break
  \key g \major \mark \default r4 g'4->\f^\markup { \italic "chorus: open up" } r4 g'4-> | % 9
  r4 fis'4-> r4 fis'4-> | % 10
  r4 e'4-> r4 e'4-> | % 11
  r4 e'4-> r4 e'8-> e'8-> | % 12
  r4 b4->\< r4 b4-> | % 13
  r4 d'4-> r4 d'4-> | % 14
  r4 e'4-> r4 e'4-> | % 15
  r4 d'4->\! r4 d'8-> d'8-> | % 16
  \break
  \key e \minor \mark \default b'4.\mp g'8 e'4 g'4 | % 17
  c''4. b'8 g'4 e'4 | % 18
  g'4. b'8 d''4 b'4 | % 19
  d''4. b'8 fis'4 a'4 | % 20
  e''4.\< d''8 b'4 g'4 | % 21
  c''4. b'8 g'4 b'4 | % 22
  a'4. c''8 e''4 c''4 | % 23
  e'1\! | % 24
  \break
  \key a \major \mark \default r4 cis''4->\ff^\markup { \italic "key change: lift" } r4 cis''4-> | % 25
  r4 b'4-> r4 b'4-> | % 26
  r4 a'4-> r4 a'4-> | % 27
  r4 a'4-> r4 a'8-> a'8-> | % 28
  r4 a'4-> r4 a'4-> | % 29
  r4 gis'4-> r4 gis'4-> | % 30
  r4 a'4-> r4 a'4-> | % 31
  r4 gis'4-> r4 gis'8-> gis'8-> | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bsn. 1" } { \clef "bass" \time 4/4 \key e \minor \mark \default r4 g4->\mf^\markup { \italic "straight eighths" } r4 g4-> | % 1
  r4 g4-> r4 g4-> | % 2
  r4 g4-> r4 g4-> | % 3
  r4 fis4-> r4 fis8-> fis8-> | % 4
  r4 e4-> r4 e4-> | % 5
  r4 e4-> r4 e4-> | % 6
  r4 e4-> r4 e4-> | % 7
  r4 dis4-> r4 dis8-> dis8-> | % 8
  \break
  \key g \major \mark \default r4 b4->\f^\markup { \italic "chorus: open up" } r4 b4-> | % 9
  r4 a4-> r4 a4-> | % 10
  r4 g4-> r4 g4-> | % 11
  r4 g4-> r4 g8-> g8-> | % 12
  r4 g4->\< r4 g4-> | % 13
  r4 fis4-> r4 fis4-> | % 14
  r4 g4-> r4 g4-> | % 15
  r4 fis4->\! r4 fis8-> fis8-> | % 16
  \break
  \key e \minor \mark \default r4 g4->\mp r4 g4-> | % 17
  r4 g4-> r4 g4-> | % 18
  r4 g4-> r4 g4-> | % 19
  r4 fis4-> r4 fis8-> fis8-> | % 20
  r4 e4->\< r4 e4-> | % 21
  r4 e4-> r4 e4-> | % 22
  r4 c4-> r4 c4-> | % 23
  r4 b,4->\! r4 b,8-> b,8-> | % 24
  \break
  \key a \major \mark \default r4 a4->\ff^\markup { \italic "key change: lift" } r4 a4-> | % 25
  r4 gis4-> r4 gis4-> | % 26
  r4 fis4-> r4 fis4-> | % 27
  r4 fis4-> r4 fis8-> fis8-> | % 28
  r4 cis4-> r4 cis4-> | % 29
  r4 e4-> r4 e4-> | % 30
  r4 fis4-> r4 fis4-> | % 31
  r4 e4-> r4 e8-> e8-> | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bsn. 2" } { \clef "bass" \time 4/4 \key e \minor \mark \default e,8->\mf^\markup { \italic "straight eighths" } e,8-. e,8-. e,8-. e,8-> e,8-. b,8-. fis,8-. | % 1
  c,8-> c,8-. c,8-. c8-. c,8-> g,8-. c,8-. d,8-. | % 2
  g,8-> g,8-. g,8-. g,8-. g,8-> g,8-. d,8-. a,8-. | % 3
  d,8-> d,8-. d,8-. d8-. d,8-> a,8-. d,8-. e,8-. | % 4
  e,8-> e,8-. e,8-. e,8-. e,8-> e,8-. b,8-. fis,8-. | % 5
  c8-> c8-. c8-. c8-. c8-> g,8-. c8-. d8-. | % 6
  a,8-> a,8-. a,8-. a,8-. a,8-> a,8-. e,8-. b,8-. | % 7
  b,8-> b,8-. b,8-. b,8-. b,8-> fis,8-. b,8-. c8-. | % 8
  \break
  \key g \major \mark \default g,8->\f^\markup { \italic "chorus: open up" } g,8-. g,8-. g,8-. g,8-> g,8-. d,8-. a,8-. | % 9
  d,8-> d,8-. d,8-. d8-. d,8-> a,8-. d,8-. e,8-. | % 10
  e,8-> e,8-. e,8-. e,8-. e,8-> e,8-. b,8-. fis,8-. | % 11
  c,8-> c,8-. c,8-. c8-. c,8-> g,8-. c,8-. d,8-. | % 12
  g,8->\< g,8-. g,8-. g,8-. g,8-> g,8-. d,8-. a,8-. | % 13
  d8-> d8-. d8-. d8-. d8-> a,8-. d8-. d8-. | % 14
  c8-> c8-. c8-. c8-. c8-> c8-. g,8-. d8-. | % 15
  d,8->\! d,8-. d,8-. d8-. d,8-> a,8-. d,8-. e,8-. | % 16
  \break
  \key e \minor \mark \default e,8->\mp e,8-. e,8-. e,8-. e,8-> e,8-. b,8-. fis,8-. | % 17
  c,8-> c,8-. c,8-. c8-. c,8-> g,8-. c,8-. d,8-. | % 18
  g,8-> g,8-. g,8-. g,8-. g,8-> g,8-. d,8-. a,8-. | % 19
  d,8-> d,8-. d,8-. d8-. d,8-> a,8-. d,8-. e,8-. | % 20
  e,8->\< e,8-. e,8-. e,8-. e,8-> e,8-. b,8-. fis,8-. | % 21
  c8-> c8-. c8-. c8-. c8-> g,8-. c8-. d8-. | % 22
  a,8-> a,8-. a,8-. a,8-. a,8-> a,8-. e,8-. b,8-. | % 23
  e,8->\! e,8-. e,8-. e,8-. e,8-> b,8-. e,8-. fis,8-. | % 24
  \break
  \key a \major \mark \default a,8->\ff^\markup { \italic "key change: lift" } a,8-. a,8-. a,8-. a,8-> a,8-. e,8-. b,8-. | % 25
  e,8-> e,8-. e,8-. e,8-. e,8-> b,8-. e,8-. fis,8-. | % 26
  fis,8-> fis,8-. fis,8-. fis,8-. fis,8-> fis,8-. cis,8-. gis,8-. | % 27
  d,8-> d,8-. d,8-. d8-. d,8-> a,8-. d,8-. e,8-. | % 28
  a,8-> a,8-. a,8-. a,8-. a,8-> a,8-. e,8-. b,8-. | % 29
  e,8-> e,8-. e,8-. e,8-. e,8-> b,8-. e,8-. fis,8-. | % 30
  d8-> d8-. d8-. d8-. d8-> d8-. a,8-. d8-. | % 31
  e,8-> e,8-. e,8-. e,8-. e,8-> b,8-. e,8-. fis,8-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 1" } { \clef "treble" \time 4/4 \key e \minor \mark \default b'4.\mf^\markup { \italic "straight eighths" } g'8 e'4 g'4 | % 1
  c''4. b'8 g'4 e'4 | % 2
  g'4. b'8 d''4 b'4 | % 3
  d''4. b'8 fis'4 a'4 | % 4
  e''4. d''8 b'4 g'4 | % 5
  c''4. b'8 g'4 b'4 | % 6
  a'4. c''8 e''4 c''4 | % 7
  b'2 dis''4 b'4 | % 8
  \break
  \key g \major \mark \default g'4.\f^\markup { \italic "chorus: open up" } b'8 d''2 | % 9
  d''4. fis''8 d''4 a'4 | % 10
  e''4. d''8 b'4 g'4 | % 11
  c''4. e''8 g''4 e''4 | % 12
  g'4.\< b'8 d''4 g''4 | % 13
  a''4. g''8 fis''4 d''4 | % 14
  c''4. b'8 c''4 e''4 | % 15
  d''1\! | % 16
  \break
  \key e \minor \mark \default r4 e''4->\mp r4 e''4-> | % 17
  r4 e''4-> r4 e''4-> | % 18
  r4 b'4-> r4 b'4-> | % 19
  r4 a'4-> r4 a'8-> a'8-> | % 20
  r4 g'4->\< r4 g'4-> | % 21
  r4 g'4-> r4 g'4-> | % 22
  r4 a'4-> r4 a'4-> | % 23
  r4 g'4->\! r4 g'8-> g'8-> | % 24
  \break
  \key a \major \mark \default a'4.\ff^\markup { \italic "key change: lift" } cis''8 e''2 | % 25
  e''4. gis''8 e''4 b'4 | % 26
  fis''4. e''8 cis''4 a'4 | % 27
  d''4. fis''8 a''4 fis''4 | % 28
  a'4. cis''8 e''4 a''4 | % 29
  e''4. a''8 gis''4 e''4 | % 30
  d''4. cis''8 d''4 fis''4 | % 31
  e''1 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 2" } { \clef "treble" \time 4/4 \key e \minor \mark \default r4 e''4->\mf^\markup { \italic "straight eighths" } r4 e''4-> | % 1
  r4 e''4-> r4 e''4-> | % 2
  r4 b'4-> r4 b'4-> | % 3
  r4 a'4-> r4 a'8-> a'8-> | % 4
  r4 g'4-> r4 g'4-> | % 5
  r4 c''4-> r4 c''4-> | % 6
  r4 c''4-> r4 c''4-> | % 7
  r4 b'4-> r4 b'8-> b'8-> | % 8
  \break
  \key g \major \mark \default r4 g'4->\f^\markup { \italic "chorus: open up" } r4 g'4-> | % 9
  r4 fis'4-> r4 fis'4-> | % 10
  r4 e'4-> r4 e'4-> | % 11
  r4 e'4-> r4 e'8-> e'8-> | % 12
  r4 b4->\< r4 b4-> | % 13
  r4 d'4-> r4 d'4-> | % 14
  r4 e'4-> r4 e'4-> | % 15
  r4 d'4->\! r4 d'8-> d'8-> | % 16
  \break
  \key e \minor \mark \default r4 g'4->\mp r4 g'4-> | % 17
  r4 g'4-> r4 g'4-> | % 18
  r4 g'4-> r4 g'4-> | % 19
  r4 fis'4-> r4 fis'8-> fis'8-> | % 20
  r4 e'4->\< r4 e'4-> | % 21
  r4 e'4-> r4 e'4-> | % 22
  r4 c'4-> r4 c'4-> | % 23
  r4 b4->\! r4 b8-> b8-> | % 24
  \break
  \key a \major \mark \default r4 cis''4->\ff^\markup { \italic "key change: lift" } r4 cis''4-> | % 25
  r4 b'4-> r4 b'4-> | % 26
  r4 a'4-> r4 a'4-> | % 27
  r4 a'4-> r4 a'8-> a'8-> | % 28
  r4 a'4-> r4 a'4-> | % 29
  r4 gis'4-> r4 gis'4-> | % 30
  r4 a'4-> r4 a'4-> | % 31
  r4 gis'4-> r4 gis'8-> gis'8-> | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Cl. 3" } { \clef "treble" \time 4/4 \key e \minor \mark \default r4 g'4->\mf^\markup { \italic "straight eighths" } r4 g'4-> | % 1
  r4 g'4-> r4 g'4-> | % 2
  r4 g'4-> r4 g'4-> | % 3
  r4 fis'4-> r4 fis'8-> fis'8-> | % 4
  r4 e'4-> r4 e'4-> | % 5
  r4 e'4-> r4 e'4-> | % 6
  r4 e'4-> r4 e'4-> | % 7
  r4 dis'4-> r4 dis'8-> dis'8-> | % 8
  \break
  \key g \major \mark \default r4 b4->\f^\markup { \italic "chorus: open up" } r4 b4-> | % 9
  r4 a4-> r4 a4-> | % 10
  r4 g4-> r4 g4-> | % 11
  r4 g4-> r4 g8-> g8-> | % 12
  r4 g4->\< r4 g4-> | % 13
  r4 fis4-> r4 fis4-> | % 14
  r4 g4-> r4 g4-> | % 15
  r4 fis4->\! r4 fis8-> fis8-> | % 16
  \break
  \key e \minor \mark \default b4.\mp g8 e4 g4 | % 17
  c'4. b8 g4 e4 | % 18
  g4. b8 d'4 b4 | % 19
  d'4. b8 fis4 a4 | % 20
  e'4.\< d'8 b4 g4 | % 21
  c'4. b8 g4 b4 | % 22
  a4. c'8 e'4 c'4 | % 23
  e1\! | % 24
  \break
  \key a \major \mark \default r4 a'4->\ff^\markup { \italic "key change: lift" } r4 a'4-> | % 25
  r4 gis'4-> r4 gis'4-> | % 26
  r4 fis'4-> r4 fis'4-> | % 27
  r4 fis'4-> r4 fis'8-> fis'8-> | % 28
  r4 cis'4-> r4 cis'4-> | % 29
  r4 e'4-> r4 e'4-> | % 30
  r4 fis'4-> r4 fis'4-> | % 31
  r4 e'4-> r4 e'8-> e'8-> | % 32
 \bar "|." }
\new Staff \with { instrumentName = "B. Cl." } { \clef "bass" \time 4/4 \key e \minor \mark \default r4 g4->\mf^\markup { \italic "straight eighths" } r4 g4-> | % 1
  r4 g4-> r4 g4-> | % 2
  r4 g4-> r4 g4-> | % 3
  r4 fis4-> r4 fis8-> fis8-> | % 4
  r4 e4-> r4 e4-> | % 5
  r4 e4-> r4 e4-> | % 6
  r4 e4-> r4 e4-> | % 7
  r4 dis4-> r4 dis8-> dis8-> | % 8
  \break
  \key g \major \mark \default r4 b4->\f^\markup { \italic "chorus: open up" } r4 b4-> | % 9
  r4 a4-> r4 a4-> | % 10
  r4 g4-> r4 g4-> | % 11
  r4 g4-> r4 g8-> g8-> | % 12
  r4 g4->\< r4 g4-> | % 13
  r4 fis4-> r4 fis4-> | % 14
  r4 g4-> r4 g4-> | % 15
  r4 fis4->\! r4 fis8-> fis8-> | % 16
  \break
  \key e \minor \mark \default r4 g4->\mp r4 g4-> | % 17
  r4 g4-> r4 g4-> | % 18
  r4 g4-> r4 g4-> | % 19
  r4 fis4-> r4 fis8-> fis8-> | % 20
  r4 e4->\< r4 e4-> | % 21
  r4 e4-> r4 e4-> | % 22
  r4 c4-> r4 c4-> | % 23
  r4 b,4->\! r4 b,8-> b,8-> | % 24
  \break
  \key a \major \mark \default r4 a4->\ff^\markup { \italic "key change: lift" } r4 a4-> | % 25
  r4 gis4-> r4 gis4-> | % 26
  r4 fis4-> r4 fis4-> | % 27
  r4 fis4-> r4 fis8-> fis8-> | % 28
  r4 cis4-> r4 cis4-> | % 29
  r4 e4-> r4 e4-> | % 30
  r4 fis4-> r4 fis4-> | % 31
  r4 e4-> r4 e8-> e8-> | % 32
 \bar "|." }
\new Staff \with { instrumentName = "A. Sx. 1" } { \clef "treble" \time 4/4 \key e \minor \mark \default r4 e''4->\mf^\markup { \italic "straight eighths" } r4 e''4-> | % 1
  r4 e''4-> r4 e''4-> | % 2
  r4 b'4-> r4 b'4-> | % 3
  r4 a'4-> r4 a'8-> a'8-> | % 4
  r4 g'4-> r4 g'4-> | % 5
  r4 c''4-> r4 c''4-> | % 6
  r4 c''4-> r4 c''4-> | % 7
  r4 b'4-> r4 b'8-> b'8-> | % 8
  \break
  \key g \major \mark \default r4 g'4->\f^\markup { \italic "chorus: open up" } r4 g'4-> | % 9
  r4 fis'4-> r4 fis'4-> | % 10
  r4 e'4-> r4 e'4-> | % 11
  r4 e'4-> r4 e'8-> e'8-> | % 12
  r4 b4->\< r4 b4-> | % 13
  r4 d'4-> r4 d'4-> | % 14
  r4 e'4-> r4 e'4-> | % 15
  r4 d'4->\! r4 d'8-> d'8-> | % 16
  \break
  \key e \minor \mark \default r4 g'4->\mp r4 g'4-> | % 17
  r4 g'4-> r4 g'4-> | % 18
  r4 g'4-> r4 g'4-> | % 19
  r4 fis'4-> r4 fis'8-> fis'8-> | % 20
  r4 e'4->\< r4 e'4-> | % 21
  r4 e'4-> r4 e'4-> | % 22
  r4 c'4-> r4 c'4-> | % 23
  r4 b4->\! r4 b8-> b8-> | % 24
  \break
  \key a \major \mark \default r4 cis''4->\ff^\markup { \italic "key change: lift" } r4 cis''4-> | % 25
  r4 b'4-> r4 b'4-> | % 26
  r4 a'4-> r4 a'4-> | % 27
  r4 a'4-> r4 a'8-> a'8-> | % 28
  r4 a'4-> r4 a'4-> | % 29
  r4 gis'4-> r4 gis'4-> | % 30
  r4 a'4-> r4 a'4-> | % 31
  r4 gis'4-> r4 gis'8-> gis'8-> | % 32
 \bar "|." }
\new Staff \with { instrumentName = "A. Sx. 2" } { \clef "treble" \time 4/4 \key e \minor \mark \default r4 g'4->\mf^\markup { \italic "straight eighths" } r4 g'4-> | % 1
  r4 g'4-> r4 g'4-> | % 2
  r4 g'4-> r4 g'4-> | % 3
  r4 fis'4-> r4 fis'8-> fis'8-> | % 4
  r4 e'4-> r4 e'4-> | % 5
  r4 e'4-> r4 e'4-> | % 6
  r4 e'4-> r4 e'4-> | % 7
  r4 dis'4-> r4 dis'8-> dis'8-> | % 8
  \break
  \key g \major \mark \default r4 b'4->\f^\markup { \italic "chorus: open up" } r4 b'4-> | % 9
  r4 a'4-> r4 a'4-> | % 10
  r4 g'4-> r4 g'4-> | % 11
  r4 g'4-> r4 g'8-> g'8-> | % 12
  r4 g'4->\< r4 g'4-> | % 13
  r4 fis'4-> r4 fis'4-> | % 14
  r4 g'4-> r4 g'4-> | % 15
  r4 fis'4->\! r4 fis'8-> fis'8-> | % 16
  \break
  \key e \minor \mark \default r4 e'4->\mp r4 e'4-> | % 17
  r4 e'4-> r4 e'4-> | % 18
  r4 b4-> r4 b4-> | % 19
  r4 a4-> r4 a8-> a8-> | % 20
  r4 g4->\< r4 g4-> | % 21
  r4 g4-> r4 g4-> | % 22
  r4 a4-> r4 a4-> | % 23
  r4 g4->\! r4 g8-> g8-> | % 24
  \break
  \key a \major \mark \default r4 a'4->\ff^\markup { \italic "key change: lift" } r4 a'4-> | % 25
  r4 gis'4-> r4 gis'4-> | % 26
  r4 fis'4-> r4 fis'4-> | % 27
  r4 fis'4-> r4 fis'8-> fis'8-> | % 28
  r4 cis'4-> r4 cis'4-> | % 29
  r4 e'4-> r4 e'4-> | % 30
  r4 fis'4-> r4 fis'4-> | % 31
  r4 e'4-> r4 e'8-> e'8-> | % 32
 \bar "|." }
\new Staff \with { instrumentName = "T. Sx." } { \clef "treble_8" \time 4/4 \key e \minor \mark \default r4 g4->\mf^\markup { \italic "straight eighths" } r4 g4-> | % 1
  r4 g4-> r4 g4-> | % 2
  r4 g4-> r4 g4-> | % 3
  r4 fis4-> r4 fis8-> fis8-> | % 4
  r4 e4-> r4 e4-> | % 5
  r4 e4-> r4 e4-> | % 6
  r4 e4-> r4 e4-> | % 7
  r4 dis4-> r4 dis8-> dis8-> | % 8
  \break
  \key g \major \mark \default r4 b4->\f^\markup { \italic "chorus: open up" } r4 b4-> | % 9
  r4 a4-> r4 a4-> | % 10
  r4 g4-> r4 g4-> | % 11
  r4 g4-> r4 g8-> g8-> | % 12
  r4 g4->\< r4 g4-> | % 13
  r4 fis4-> r4 fis4-> | % 14
  r4 g4-> r4 g4-> | % 15
  r4 fis4->\! r4 fis8-> fis8-> | % 16
  \break
  \key e \minor \mark \default r4 g4->\mp r4 g4-> | % 17
  r4 g4-> r4 g4-> | % 18
  r4 g4-> r4 g4-> | % 19
  r4 fis4-> r4 fis8-> fis8-> | % 20
  r4 e4->\< r4 e4-> | % 21
  r4 e4-> r4 e4-> | % 22
  r4 c4-> r4 c4-> | % 23
  r4 b,4->\! r4 b,8-> b,8-> | % 24
  \break
  \key a \major \mark \default r4 a4->\ff^\markup { \italic "key change: lift" } r4 a4-> | % 25
  r4 gis4-> r4 gis4-> | % 26
  r4 fis4-> r4 fis4-> | % 27
  r4 fis4-> r4 fis8-> fis8-> | % 28
  r4 cis4-> r4 cis4-> | % 29
  r4 e4-> r4 e4-> | % 30
  r4 fis4-> r4 fis4-> | % 31
  r4 e4-> r4 e8-> e8-> | % 32
 \bar "|." }
\new Staff \with { instrumentName = "B. Sx." } { \clef "bass" \time 4/4 \key e \minor \mark \default e8->\mf^\markup { \italic "straight eighths" } e8-. e8-. e8-. e8-> e8-. b8-. fis8-. | % 1
  c8-> c8-. c8-. c'8-. c8-> g8-. c8-. d8-. | % 2
  g8-> g8-. g8-. g8-. g8-> g8-. d8-. a8-. | % 3
  d8-> d8-. d8-. d'8-. d8-> a8-. d8-. e8-. | % 4
  e8-> e8-. e8-. e8-. e8-> e8-. b8-. fis8-. | % 5
  c'8-> c'8-. c'8-. c'8-. c'8-> g8-. c'8-. d'8-. | % 6
  a8-> a8-. a8-. a8-. a8-> a8-. e8-. b8-. | % 7
  b8-> b8-. b8-. b8-. b8-> fis8-. b8-. c'8-. | % 8
  \break
  \key g \major \mark \default g8->\f^\markup { \italic "chorus: open up" } g8-. g8-. g8-. g8-> g8-. d8-. a8-. | % 9
  d8-> d8-. d8-. d'8-. d8-> a8-. d8-. e8-. | % 10
  e8-> e8-. e8-. e8-. e8-> e8-. b8-. fis8-. | % 11
  c8-> c8-. c8-. c'8-. c8-> g8-. c8-. d8-. | % 12
  g8->\< g8-. g8-. g8-. g8-> g8-. d8-. a8-. | % 13
  d'8-> d'8-. d'8-. d'8-. d'8-> a8-. d'8-. d'8-. | % 14
  c'8-> c'8-. c'8-. c'8-. c'8-> c'8-. g8-. d'8-. | % 15
  d8->\! d8-. d8-. d'8-. d8-> a8-. d8-. e8-. | % 16
  \break
  \key e \minor \mark \default e8->\mp e8-. e8-. e8-. e8-> e8-. b8-. fis8-. | % 17
  c8-> c8-. c8-. c'8-. c8-> g8-. c8-. d8-. | % 18
  g8-> g8-. g8-. g8-. g8-> g8-. d8-. a8-. | % 19
  d8-> d8-. d8-. d'8-. d8-> a8-. d8-. e8-. | % 20
  e8->\< e8-. e8-. e8-. e8-> e8-. b8-. fis8-. | % 21
  c'8-> c'8-. c'8-. c'8-. c'8-> g8-. c'8-. d'8-. | % 22
  a8-> a8-. a8-. a8-. a8-> a8-. e8-. b8-. | % 23
  e8->\! e8-. e8-. e8-. e8-> b8-. e8-. fis8-. | % 24
  \break
  \key a \major \mark \default a,8->\ff^\markup { \italic "key change: lift" } a,8-. a,8-. a,8-. a,8-> a,8-. e,8-. b,8-. | % 25
  e,8-> e,8-. e,8-. e,8-. e,8-> b,8-. e,8-. fis,8-. | % 26
  fis,8-> fis,8-. fis,8-. fis,8-. fis,8-> fis,8-. cis,8-. gis,8-. | % 27
  d,8-> d,8-. d,8-. d8-. d,8-> a,8-. d,8-. e,8-. | % 28
  a,8-> a,8-. a,8-. a,8-. a,8-> a,8-. e,8-. b,8-. | % 29
  e,8-> e,8-. e,8-. e,8-. e,8-> b,8-. e,8-. fis,8-. | % 30
  d8-> d8-. d8-. d8-. d8-> d8-. a,8-. d8-. | % 31
  e,8-> e,8-. e,8-. e,8-. e,8-> b,8-. e,8-. fis,8-. | % 32
 \bar "|." } >>
\new StaffGroup << \new Staff \with { instrumentName = "Tpt. 1" } { \clef "treble" \time 4/4 \key e \minor \mark \default b'4.\mf^\markup { \italic "straight eighths" } g'8 e'4 g'4 | % 1
  c''4. b'8 g'4 e'4 | % 2
  g'4. b'8 d''4 b'4 | % 3
  d''4. b'8 fis'4 a'4 | % 4
  e''4. d''8 b'4 g'4 | % 5
  c''4. b'8 g'4 b'4 | % 6
  a'4. c''8 e''4 c''4 | % 7
  b'2 dis''4 b'4 | % 8
  \break
  \key g \major \mark \default g'4.\f^\markup { \italic "chorus: open up" } b'8 d''2 | % 9
  d''4. fis''8 d''4 a'4 | % 10
  e''4. d''8 b'4 g'4 | % 11
  c''4. e''8 g''4 e''4 | % 12
  g'4.\< b'8 d''4 g''4 | % 13
  a''4. g''8 fis''4 d''4 | % 14
  c''4. b'8 c''4 e''4 | % 15
  d''1\! | % 16
  \break
  \key e \minor \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \key a \major \mark \default a'4.\ff^\markup { \italic "key change: lift" } cis''8 e''2 | % 25
  e''4. gis''8 e''4 b'4 | % 26
  fis''4. e''8 cis''4 a'4 | % 27
  d''4. fis''8 a''4 fis''4 | % 28
  a'4. cis''8 e''4 a''4 | % 29
  e''4. a''8 gis''4 e''4 | % 30
  d''4. cis''8 d''4 fis''4 | % 31
  e''1 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tpt. 2" } { \clef "treble" \time 4/4 \key e \minor \mark \default r4 e''4->\mf^\markup { \italic "straight eighths" } r4 e''4-> | % 1
  r4 e''4-> r4 e''4-> | % 2
  r4 b'4-> r4 b'4-> | % 3
  r4 a'4-> r4 a'8-> a'8-> | % 4
  r4 g'4-> r4 g'4-> | % 5
  r4 c''4-> r4 c''4-> | % 6
  r4 c''4-> r4 c''4-> | % 7
  r4 b'4-> r4 b'8-> b'8-> | % 8
  \break
  \key g \major \mark \default r4 g'4->\f^\markup { \italic "chorus: open up" } r4 g'4-> | % 9
  r4 fis'4-> r4 fis'4-> | % 10
  r4 e'4-> r4 e'4-> | % 11
  r4 e'4-> r4 e'8-> e'8-> | % 12
  r4 b4->\< r4 b4-> | % 13
  r4 d'4-> r4 d'4-> | % 14
  r4 e'4-> r4 e'4-> | % 15
  r4 d'4->\! r4 d'8-> d'8-> | % 16
  \break
  \key e \minor \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \key a \major \mark \default r4 cis''4->\ff^\markup { \italic "key change: lift" } r4 cis''4-> | % 25
  r4 b'4-> r4 b'4-> | % 26
  r4 a'4-> r4 a'4-> | % 27
  r4 a'4-> r4 a'8-> a'8-> | % 28
  r4 a'4-> r4 a'4-> | % 29
  r4 gis'4-> r4 gis'4-> | % 30
  r4 a'4-> r4 a'4-> | % 31
  r4 gis'4-> r4 gis'8-> gis'8-> | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tpt. 3" } { \clef "treble" \time 4/4 \key e \minor \mark \default r4 g'4->\mf^\markup { \italic "straight eighths" } r4 g'4-> | % 1
  r4 g'4-> r4 g'4-> | % 2
  r4 g'4-> r4 g'4-> | % 3
  r4 fis'4-> r4 fis'8-> fis'8-> | % 4
  r4 e'4-> r4 e'4-> | % 5
  r4 e'4-> r4 e'4-> | % 6
  r4 e'4-> r4 e'4-> | % 7
  r4 dis'4-> r4 dis'8-> dis'8-> | % 8
  \break
  \key g \major \mark \default r4 b'4->\f^\markup { \italic "chorus: open up" } r4 b'4-> | % 9
  r4 a'4-> r4 a'4-> | % 10
  r4 g'4-> r4 g'4-> | % 11
  r4 g'4-> r4 g'8-> g'8-> | % 12
  r4 g'4->\< r4 g'4-> | % 13
  r4 fis'4-> r4 fis'4-> | % 14
  r4 g'4-> r4 g'4-> | % 15
  r4 fis'4->\! r4 fis'8-> fis'8-> | % 16
  \break
  \key e \minor \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \key a \major \mark \default r4 a'4->\ff^\markup { \italic "key change: lift" } r4 a'4-> | % 25
  r4 gis'4-> r4 gis'4-> | % 26
  r4 fis'4-> r4 fis'4-> | % 27
  r4 fis'4-> r4 fis'8-> fis'8-> | % 28
  r4 cis'4-> r4 cis'4-> | % 29
  r4 e'4-> r4 e'4-> | % 30
  r4 fis'4-> r4 fis'4-> | % 31
  r4 e'4-> r4 e'8-> e'8-> | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Hn. 1" } { \clef "treble" \time 4/4 \key e \minor \mark \default r4 e'4->\mf^\markup { \italic "straight eighths" } r4 e'4-> | % 1
  r4 e'4-> r4 e'4-> | % 2
  r4 b4-> r4 b4-> | % 3
  r4 a4-> r4 a8-> a8-> | % 4
  r4 g4-> r4 g4-> | % 5
  r4 c'4-> r4 c'4-> | % 6
  r4 c'4-> r4 c'4-> | % 7
  r4 b4-> r4 b8-> b8-> | % 8
  \break
  \key g \major \mark \default r4 g'4->\f^\markup { \italic "chorus: open up" } r4 g'4-> | % 9
  r4 fis'4-> r4 fis'4-> | % 10
  r4 e'4-> r4 e'4-> | % 11
  r4 e'4-> r4 e'8-> e'8-> | % 12
  r4 b4->\< r4 b4-> | % 13
  r4 d'4-> r4 d'4-> | % 14
  r4 e'4-> r4 e'4-> | % 15
  r4 d'4->\! r4 d'8-> d'8-> | % 16
  \break
  \key e \minor \mark \default r4 g'4->\mp r4 g'4-> | % 17
  r4 g'4-> r4 g'4-> | % 18
  r4 g'4-> r4 g'4-> | % 19
  r4 fis'4-> r4 fis'8-> fis'8-> | % 20
  r4 e'4->\< r4 e'4-> | % 21
  r4 e'4-> r4 e'4-> | % 22
  r4 c'4-> r4 c'4-> | % 23
  r4 b4->\! r4 b8-> b8-> | % 24
  \break
  \key a \major \mark \default r4 cis'4->\ff^\markup { \italic "key change: lift" } r4 cis'4-> | % 25
  r4 b4-> r4 b4-> | % 26
  r4 a4-> r4 a4-> | % 27
  r4 a4-> r4 a8-> a8-> | % 28
  r4 a4-> r4 a4-> | % 29
  r4 gis4-> r4 gis4-> | % 30
  r4 a4-> r4 a4-> | % 31
  r4 gis4-> r4 gis8-> gis8-> | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Hn. 2" } { \clef "treble" \time 4/4 \key e \minor \mark \default r4 g4->\mf^\markup { \italic "straight eighths" } r4 g4-> | % 1
  r4 g4-> r4 g4-> | % 2
  r4 g4-> r4 g4-> | % 3
  r4 fis4-> r4 fis8-> fis8-> | % 4
  r4 e4-> r4 e4-> | % 5
  r4 e4-> r4 e4-> | % 6
  r4 e4-> r4 e4-> | % 7
  r4 dis4-> r4 dis8-> dis8-> | % 8
  \break
  \key g \major \mark \default r4 b4->\f^\markup { \italic "chorus: open up" } r4 b4-> | % 9
  r4 a4-> r4 a4-> | % 10
  r4 g4-> r4 g4-> | % 11
  r4 g4-> r4 g8-> g8-> | % 12
  r4 g4->\< r4 g4-> | % 13
  r4 fis4-> r4 fis4-> | % 14
  r4 g4-> r4 g4-> | % 15
  r4 fis4->\! r4 fis8-> fis8-> | % 16
  \break
  \key e \minor \mark \default r4 e'4->\mp r4 e'4-> | % 17
  r4 e'4-> r4 e'4-> | % 18
  r4 b4-> r4 b4-> | % 19
  r4 a4-> r4 a8-> a8-> | % 20
  r4 g4->\< r4 g4-> | % 21
  r4 g4-> r4 g4-> | % 22
  r4 a4-> r4 a4-> | % 23
  r4 g4->\! r4 g8-> g8-> | % 24
  \break
  \key a \major \mark \default r4 a4->\ff^\markup { \italic "key change: lift" } r4 a4-> | % 25
  r4 gis4-> r4 gis4-> | % 26
  r4 fis4-> r4 fis4-> | % 27
  r4 fis4-> r4 fis8-> fis8-> | % 28
  r4 cis4-> r4 cis4-> | % 29
  r4 e4-> r4 e4-> | % 30
  r4 fis4-> r4 fis4-> | % 31
  r4 e4-> r4 e8-> e8-> | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 1" } { \clef "bass" \time 4/4 \key e \minor \mark \default r4 e'4->\mf^\markup { \italic "straight eighths" } r4 e'4-> | % 1
  r4 e'4-> r4 e'4-> | % 2
  r4 b4-> r4 b4-> | % 3
  r4 a4-> r4 a8-> a8-> | % 4
  r4 g4-> r4 g4-> | % 5
  r4 c'4-> r4 c'4-> | % 6
  r4 c'4-> r4 c'4-> | % 7
  r4 b4-> r4 b8-> b8-> | % 8
  \break
  \key g \major \mark \default r4 g4->\f^\markup { \italic "chorus: open up" } r4 g4-> | % 9
  r4 fis4-> r4 fis4-> | % 10
  r4 e4-> r4 e4-> | % 11
  r4 e4-> r4 e8-> e8-> | % 12
  r4 b,4->\< r4 b,4-> | % 13
  r4 d4-> r4 d4-> | % 14
  r4 e4-> r4 e4-> | % 15
  r4 d4->\! r4 d8-> d8-> | % 16
  \break
  \key e \minor \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \key a \major \mark \default r4 cis'4->\ff^\markup { \italic "key change: lift" } r4 cis'4-> | % 25
  r4 b4-> r4 b4-> | % 26
  r4 a4-> r4 a4-> | % 27
  r4 a4-> r4 a8-> a8-> | % 28
  r4 a4-> r4 a4-> | % 29
  r4 gis4-> r4 gis4-> | % 30
  r4 a4-> r4 a4-> | % 31
  r4 gis4-> r4 gis8-> gis8-> | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 2" } { \clef "bass" \time 4/4 \key e \minor \mark \default r4 g4->\mf^\markup { \italic "straight eighths" } r4 g4-> | % 1
  r4 g4-> r4 g4-> | % 2
  r4 g4-> r4 g4-> | % 3
  r4 fis4-> r4 fis8-> fis8-> | % 4
  r4 e4-> r4 e4-> | % 5
  r4 e4-> r4 e4-> | % 6
  r4 e4-> r4 e4-> | % 7
  r4 dis4-> r4 dis8-> dis8-> | % 8
  \break
  \key g \major \mark \default r4 b4->\f^\markup { \italic "chorus: open up" } r4 b4-> | % 9
  r4 a4-> r4 a4-> | % 10
  r4 g4-> r4 g4-> | % 11
  r4 g4-> r4 g8-> g8-> | % 12
  r4 g4->\< r4 g4-> | % 13
  r4 fis4-> r4 fis4-> | % 14
  r4 g4-> r4 g4-> | % 15
  r4 fis4->\! r4 fis8-> fis8-> | % 16
  \break
  \key e \minor \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \key a \major \mark \default r4 a4->\ff^\markup { \italic "key change: lift" } r4 a4-> | % 25
  r4 gis4-> r4 gis4-> | % 26
  r4 fis4-> r4 fis4-> | % 27
  r4 fis4-> r4 fis8-> fis8-> | % 28
  r4 cis4-> r4 cis4-> | % 29
  r4 e4-> r4 e4-> | % 30
  r4 fis4-> r4 fis4-> | % 31
  r4 e4-> r4 e8-> e8-> | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tbn. 3" } { \clef "bass" \time 4/4 \key e \minor \mark \default e8->\mf^\markup { \italic "straight eighths" } e8-. e8-. e8-. e8-> e8-. b8-. fis8-. | % 1
  c8-> c8-. c8-. c'8-. c8-> g8-. c8-. d8-. | % 2
  g8-> g8-. g8-. g8-. g8-> g8-. d8-. a8-. | % 3
  d8-> d8-. d8-. d'8-. d8-> a8-. d8-. e8-. | % 4
  e8-> e8-. e8-. e8-. e8-> e8-. b8-. fis8-. | % 5
  c'8-> c'8-. c'8-. c'8-. c'8-> g8-. c'8-. d'8-. | % 6
  a8-> a8-. a8-. a8-. a8-> a8-. e8-. b8-. | % 7
  b8-> b8-. b8-. b8-. b8-> fis8-. b8-. c'8-. | % 8
  \break
  \key g \major \mark \default g8->\f^\markup { \italic "chorus: open up" } g8-. g8-. g8-. g8-> g8-. d8-. a8-. | % 9
  d8-> d8-. d8-. d'8-. d8-> a8-. d8-. e8-. | % 10
  e8-> e8-. e8-. e8-. e8-> e8-. b8-. fis8-. | % 11
  c8-> c8-. c8-. c'8-. c8-> g8-. c8-. d8-. | % 12
  g8->\< g8-. g8-. g8-. g8-> g8-. d8-. a8-. | % 13
  d'8-> d'8-. d'8-. d'8-. d'8-> a8-. d'8-. d'8-. | % 14
  c'8-> c'8-. c'8-. c'8-. c'8-> c'8-. g8-. d'8-. | % 15
  d8->\! d8-. d8-. d'8-. d8-> a8-. d8-. e8-. | % 16
  \break
  \key e \minor \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \key a \major \mark \default a8->\ff^\markup { \italic "key change: lift" } a8-. a8-. a8-. a8-> a8-. e8-. b8-. | % 25
  e8-> e8-. e8-. e8-. e8-> b8-. e8-. fis8-. | % 26
  fis8-> fis8-. fis8-. fis8-. fis8-> fis8-. cis8-. gis8-. | % 27
  d8-> d8-. d8-. d'8-. d8-> a8-. d8-. e8-. | % 28
  a8-> a8-. a8-. a8-. a8-> a8-. e8-. b8-. | % 29
  e8-> e8-. e8-. e8-. e8-> b8-. e8-. fis8-. | % 30
  d'8-> d'8-. d'8-. d'8-. d'8-> d'8-. a8-. d'8-. | % 31
  e8-> e8-. e8-. e8-. e8-> b8-. e8-. fis8-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Euph." } { \clef "bass" \time 4/4 \key e \minor \mark \default r4 g4->\mf^\markup { \italic "straight eighths" } r4 g4-> | % 1
  r4 g4-> r4 g4-> | % 2
  r4 g4-> r4 g4-> | % 3
  r4 fis4-> r4 fis8-> fis8-> | % 4
  r4 e4-> r4 e4-> | % 5
  r4 e4-> r4 e4-> | % 6
  r4 e4-> r4 e4-> | % 7
  r4 dis4-> r4 dis8-> dis8-> | % 8
  \break
  \key g \major \mark \default r4 b4->\f^\markup { \italic "chorus: open up" } r4 b4-> | % 9
  r4 a4-> r4 a4-> | % 10
  r4 g4-> r4 g4-> | % 11
  r4 g4-> r4 g8-> g8-> | % 12
  r4 g4->\< r4 g4-> | % 13
  r4 fis4-> r4 fis4-> | % 14
  r4 g4-> r4 g4-> | % 15
  r4 fis4->\! r4 fis8-> fis8-> | % 16
  \break
  \key e \minor \mark \default r4 g4->\mp r4 g4-> | % 17
  r4 g4-> r4 g4-> | % 18
  r4 g4-> r4 g4-> | % 19
  r4 fis4-> r4 fis8-> fis8-> | % 20
  r4 e4->\< r4 e4-> | % 21
  r4 e4-> r4 e4-> | % 22
  r4 c4-> r4 c4-> | % 23
  r4 b,4->\! r4 b,8-> b,8-> | % 24
  \break
  \key a \major \mark \default r4 a4->\ff^\markup { \italic "key change: lift" } r4 a4-> | % 25
  r4 gis4-> r4 gis4-> | % 26
  r4 fis4-> r4 fis4-> | % 27
  r4 fis4-> r4 fis8-> fis8-> | % 28
  r4 cis4-> r4 cis4-> | % 29
  r4 e4-> r4 e4-> | % 30
  r4 fis4-> r4 fis4-> | % 31
  r4 e4-> r4 e8-> e8-> | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Euph. TC" } { \clef "bass" \time 4/4 \key e \minor \mark \default r4 g4->\mf^\markup { \italic "straight eighths" } r4 g4-> | % 1
  r4 g4-> r4 g4-> | % 2
  r4 g4-> r4 g4-> | % 3
  r4 fis4-> r4 fis8-> fis8-> | % 4
  r4 e4-> r4 e4-> | % 5
  r4 e4-> r4 e4-> | % 6
  r4 e4-> r4 e4-> | % 7
  r4 dis4-> r4 dis8-> dis8-> | % 8
  \break
  \key g \major \mark \default r4 b4->\f^\markup { \italic "chorus: open up" } r4 b4-> | % 9
  r4 a4-> r4 a4-> | % 10
  r4 g4-> r4 g4-> | % 11
  r4 g4-> r4 g8-> g8-> | % 12
  r4 g4->\< r4 g4-> | % 13
  r4 fis4-> r4 fis4-> | % 14
  r4 g4-> r4 g4-> | % 15
  r4 fis4->\! r4 fis8-> fis8-> | % 16
  \break
  \key e \minor \mark \default r4 g4->\mp r4 g4-> | % 17
  r4 g4-> r4 g4-> | % 18
  r4 g4-> r4 g4-> | % 19
  r4 fis4-> r4 fis8-> fis8-> | % 20
  r4 e4->\< r4 e4-> | % 21
  r4 e4-> r4 e4-> | % 22
  r4 c4-> r4 c4-> | % 23
  r4 b,4->\! r4 b,8-> b,8-> | % 24
  \break
  \key a \major \mark \default r4 a4->\ff^\markup { \italic "key change: lift" } r4 a4-> | % 25
  r4 gis4-> r4 gis4-> | % 26
  r4 fis4-> r4 fis4-> | % 27
  r4 fis4-> r4 fis8-> fis8-> | % 28
  r4 cis4-> r4 cis4-> | % 29
  r4 e4-> r4 e4-> | % 30
  r4 fis4-> r4 fis4-> | % 31
  r4 e4-> r4 e8-> e8-> | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Tuba" } { \clef "bass" \time 4/4 \key e \minor \mark \default e,8->\mf^\markup { \italic "straight eighths" } e,8-. e,8-. e,8-. e,8-> e,8-. b,8-. fis,8-. | % 1
  c,8-> c,8-. c,8-. c8-. c,8-> g,8-. c,8-. d,8-. | % 2
  g,8-> g,8-. g,8-. g,8-. g,8-> g,8-. d,8-. a,8-. | % 3
  d,8-> d,8-. d,8-. d8-. d,8-> a,8-. d,8-. e,8-. | % 4
  e,8-> e,8-. e,8-. e,8-. e,8-> e,8-. b,8-. fis,8-. | % 5
  c8-> c8-. c8-. c8-. c8-> g,8-. c8-. d8-. | % 6
  a,8-> a,8-. a,8-. a,8-. a,8-> a,8-. e,8-. b,8-. | % 7
  b,8-> b,8-. b,8-. b,8-. b,8-> fis,8-. b,8-. c8-. | % 8
  \break
  \key g \major \mark \default g,8->\f^\markup { \italic "chorus: open up" } g,8-. g,8-. g,8-. g,8-> g,8-. d,8-. a,8-. | % 9
  d,8-> d,8-. d,8-. d8-. d,8-> a,8-. d,8-. e,8-. | % 10
  e,8-> e,8-. e,8-. e,8-. e,8-> e,8-. b,8-. fis,8-. | % 11
  c,8-> c,8-. c,8-. c8-. c,8-> g,8-. c,8-. d,8-. | % 12
  g,8->\< g,8-. g,8-. g,8-. g,8-> g,8-. d,8-. a,8-. | % 13
  d8-> d8-. d8-. d8-. d8-> a,8-. d8-. d8-. | % 14
  c8-> c8-. c8-. c8-. c8-> c8-. g,8-. d8-. | % 15
  d,8->\! d,8-. d,8-. d8-. d,8-> a,8-. d,8-. e,8-. | % 16
  \break
  \key e \minor \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \key a \major \mark \default a,8->\ff^\markup { \italic "key change: lift" } a,8-. a,8-. a,8-. a,8-> a,8-. e,8-. b,8-. | % 25
  e,8-> e,8-. e,8-. e,8-. e,8-> b,8-. e,8-. fis,8-. | % 26
  fis,8-> fis,8-. fis,8-. fis,8-. fis,8-> fis,8-. cis,8-. gis,8-. | % 27
  d,8-> d,8-. d,8-. d8-. d,8-> a,8-. d,8-. e,8-. | % 28
  a,8-> a,8-. a,8-. a,8-. a,8-> a,8-. e,8-. b,8-. | % 29
  e,8-> e,8-. e,8-. e,8-. e,8-> b,8-. e,8-. fis,8-. | % 30
  d8-> d8-. d8-. d8-. d8-> d8-. a,8-. d8-. | % 31
  e,8-> e,8-. e,8-. e,8-. e,8-> b,8-. e,8-. fis,8-. | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Bass" } { \clef "bass" \time 4/4 \key e \minor \mark \default e,8->\mf^\markup { \italic "straight eighths" } e,8-. e,8-. e,8-. e,8-> e,8-. b,8-. fis,8-. | % 1
  c,8-> c,8-. c,8-. c8-. c,8-> g,8-. c,8-. d,8-. | % 2
  g,8-> g,8-. g,8-. g,8-. g,8-> g,8-. d,8-. a,8-. | % 3
  d,8-> d,8-. d,8-. d8-. d,8-> a,8-. d,8-. e,8-. | % 4
  e,8-> e,8-. e,8-. e,8-. e,8-> e,8-. b,8-. fis,8-. | % 5
  c8-> c8-. c8-. c8-. c8-> g,8-. c8-. d8-. | % 6
  a,8-> a,8-. a,8-. a,8-. a,8-> a,8-. e,8-. b,8-. | % 7
  b,8-> b,8-. b,8-. b,8-. b,8-> fis,8-. b,8-. c8-. | % 8
  \break
  \key g \major \mark \default g,8->\f^\markup { \italic "chorus: open up" } g,8-. g,8-. g,8-. g,8-> g,8-. d,8-. a,8-. | % 9
  d,8-> d,8-. d,8-. d8-. d,8-> a,8-. d,8-. e,8-. | % 10
  e,8-> e,8-. e,8-. e,8-. e,8-> e,8-. b,8-. fis,8-. | % 11
  c,8-> c,8-. c,8-. c8-. c,8-> g,8-. c,8-. d,8-. | % 12
  g,8->\< g,8-. g,8-. g,8-. g,8-> g,8-. d,8-. a,8-. | % 13
  d8-> d8-. d8-. d8-. d8-> a,8-. d8-. d8-. | % 14
  c8-> c8-. c8-. c8-. c8-> c8-. g,8-. d8-. | % 15
  d,8->\! d,8-. d,8-. d8-. d,8-> a,8-. d,8-. e,8-. | % 16
  \break
  \key e \minor \mark \default e,8->\mp e,8-. e,8-. e,8-. e,8-> e,8-. b,8-. fis,8-. | % 17
  c,8-> c,8-. c,8-. c8-. c,8-> g,8-. c,8-. d,8-. | % 18
  g,8-> g,8-. g,8-. g,8-. g,8-> g,8-. d,8-. a,8-. | % 19
  d,8-> d,8-. d,8-. d8-. d,8-> a,8-. d,8-. e,8-. | % 20
  e,8->\< e,8-. e,8-. e,8-. e,8-> e,8-. b,8-. fis,8-. | % 21
  c8-> c8-. c8-. c8-. c8-> g,8-. c8-. d8-. | % 22
  a,8-> a,8-. a,8-. a,8-. a,8-> a,8-. e,8-. b,8-. | % 23
  e,8->\! e,8-. e,8-. e,8-. e,8-> b,8-. e,8-. fis,8-. | % 24
  \break
  \key a \major \mark \default a,8->\ff^\markup { \italic "key change: lift" } a,8-. a,8-. a,8-. a,8-> a,8-. e,8-. b,8-. | % 25
  e,8-> e,8-. e,8-. e,8-. e,8-> b,8-. e,8-. fis,8-. | % 26
  fis,8-> fis,8-. fis,8-. fis,8-. fis,8-> fis,8-. cis,8-. gis,8-. | % 27
  d,8-> d,8-. d,8-. d8-. d,8-> a,8-. d,8-. e,8-. | % 28
  a,8-> a,8-. a,8-. a,8-. a,8-> a,8-. e,8-. b,8-. | % 29
  e,8-> e,8-. e,8-. e,8-. e,8-> b,8-. e,8-. fis,8-. | % 30
  d8-> d8-. d8-. d8-. d8-> d8-. a,8-. d8-. | % 31
  e,8-> e,8-. e,8-. e,8-. e,8-> b,8-. e,8-. fis,8-. | % 32
 \bar "|." } >>
\new StaffGroup << \new Staff \with { instrumentName = "Timp." } { \clef "bass" \time 4/4 \mark \default e,4-.\mf^\markup { \italic "straight eighths" } r4 e,4-. r4 | % 1
  e,4-. r4 e,4-. r4 | % 2
  b,4-. r4 b,4-. r4 | % 3
  e,4-. r4 e,4-. r4 | % 4
  e,4-. r4 e,4-. r4 | % 5
  e,4-. r4 e,4-. r4 | % 6
  e,4-. r4 e,4-. r4 | % 7
  b,4-. r4 b,4-. r4 | % 8
  \break
  \mark \default g,4-.\f^\markup { \italic "chorus: open up" } r4 g,4-. r4 | % 9
  d,4-. r4 d,4-. r4 | % 10
  g,4-. r4 g,4-. r4 | % 11
  g,4-. r4 g,4-. r4 | % 12
  g,4-.\< r4 g,4-. r4 | % 13
  d,4-. r4 d,4-. r4 | % 14
  g,4-. r4 g,4-. r4 | % 15
  d,4-.\! r4 d,4-. r4 | % 16
  \break
  \mark \default e,4-.\mp r4 e,4-. r4 | % 17
  e,4-. r4 e,4-. r4 | % 18
  b,4-. r4 b,4-. r4 | % 19
  e,4-. r4 e,4-. r4 | % 20
  e,4-.\< r4 e,4-. r4 | % 21
  e,4-. r4 e,4-. r4 | % 22
  e,4-. r4 e,4-. r4 | % 23
  e,4-.\! r4 e,4-. r4 | % 24
  \break
  \mark \default a,4-.\ff^\markup { \italic "key change: lift" } r4 a,4-. r4 | % 25
  e,4-. r4 e,4-. r4 | % 26
  a,4-. r4 a,4-. r4 | % 27
  a,4-. r4 a,4-. r4 | % 28
  a,4-. r4 a,4-. r4 | % 29
  e,4-. r4 e,4-. r4 | % 30
  a,4-. r4 a,4-. r4 | % 31
  e,4-. r4 e,4-. r4 | % 32
 \bar "|." }
\new Staff \with { instrumentName = "Mal." } { \clef "treble" \time 4/4 \key e \minor \mark \default g'8->\mf^\markup { \italic "straight eighths" } e''8-. g'8-> e''8-. g'8-> e''8-. b'8-> e''8-. | % 1
  c''8-> g''8-. c''8-> g''8-. c''8-> g''8-. e''8-> g''8-. | % 2
  g'8-> d''8-. g'8-> d''8-. g'8-> d''8-. b'8-> d''8-. | % 3
  a'8-> fis''8-. a'8-> fis''8-. a'8-> fis''8-. d''8-> fis''8-. | % 4
  g'8-> e''8-. g'8-> e''8-. g'8-> e''8-. b'8-> e''8-. | % 5
  c''8-> g''8-. c''8-> g''8-. c''8-> g''8-. e''8-> g''8-. | % 6
  a'8-> e''8-. a'8-> e''8-. a'8-> e''8-. c''8-> e''8-. | % 7
  b'8-> fis''8-. b'8-> fis''8-. b'8-> fis''8-. dis''8-> fis''8-. | % 8
  \break
  \key g \major \mark \default g'8->\f^\markup { \italic "chorus: open up" } d''8-. g'8-> d''8-. g'8-> d''8-. b'8-> d''8-. | % 9
  a'8-> fis''8-. a'8-> fis''8-. a'8-> fis''8-. d''8-> fis''8-. | % 10
  g'8-> e''8-. g'8-> e''8-. g'8-> e''8-. b'8-> e''8-. | % 11
  c''8-> g''8-. c''8-> g''8-. c''8-> g''8-. e''8-> g''8-. | % 12
  g'8->\< d''8-. g'8-> d''8-. g'8-> d''8-. b'8-> d''8-. | % 13
  a'8-> fis''8-. a'8-> fis''8-. a'8-> fis''8-. d''8-> fis''8-. | % 14
  g'8-> e''8-. g'8-> e''8-. g'8-> e''8-. c''8-> e''8-. | % 15
  a'8->\! fis''8-. a'8-> fis''8-. a'8-> fis''8-. d''8-> fis''8-. | % 16
  \break
  \key e \minor \mark \default g'8->\mp e''8-. g'8-> e''8-. g'8-> e''8-. b'8-> e''8-. | % 17
  c''8-> g''8-. c''8-> g''8-. c''8-> g''8-. e''8-> g''8-. | % 18
  g'8-> d''8-. g'8-> d''8-. g'8-> d''8-. b'8-> d''8-. | % 19
  a'8-> fis''8-. a'8-> fis''8-. a'8-> fis''8-. d''8-> fis''8-. | % 20
  g'8->\< e''8-. g'8-> e''8-. g'8-> e''8-. b'8-> e''8-. | % 21
  c''8-> g''8-. c''8-> g''8-. c''8-> g''8-. e''8-> g''8-. | % 22
  a'8-> e''8-. a'8-> e''8-. a'8-> e''8-. c''8-> e''8-. | % 23
  b'8->\! g''8-. b'8-> g''8-. b'8-> g''8-. e''8-> g''8-. | % 24
  \break
  \key a \major \mark \default a'8->\ff^\markup { \italic "key change: lift" } e''8-. a'8-> e''8-. a'8-> e''8-. cis''8-> e''8-. | % 25
  b'8-> gis''8-. b'8-> gis''8-. b'8-> gis''8-. e''8-> gis''8-. | % 26
  fis'8-> cis''8-. fis'8-> cis''8-. fis'8-> cis''8-. a'8-> cis''8-. | % 27
  a'8-> fis''8-. a'8-> fis''8-. a'8-> fis''8-. d''8-> fis''8-. | % 28
  a'8-> e''8-. a'8-> e''8-. a'8-> e''8-. cis''8-> e''8-. | % 29
  b'8-> gis''8-. b'8-> gis''8-. b'8-> gis''8-. e''8-> gis''8-. | % 30
  fis'8-> d''8-. fis'8-> d''8-. fis'8-> d''8-. a'8-> d''8-. | % 31
  b'8-> gis''8-. b'8-> gis''8-. b'8-> gis''8-. e''8-> gis''8-. | % 32
 \bar "|." }
\new DrumStaff \with { instrumentName = "S.D." \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table #'((snare default #f 0) (sidestick cross #f 0))) \override Clef.stencil = ##f } \drummode { \time 4/4 \mark \default r4 sn4->\mf^\markup { \italic "straight eighths" } r4 sn4-> | % 1
  r4 sn4-> r8 sn8-. sn4-> | % 2
  r8 sn8-. sn4-> sn8-. r8 sn4-> | % 3
  r4 sn4-> r4 sn16 sn16 sn16 sn16-> | % 4
  r4 sn4-> r4 sn4-> | % 5
  r4 sn4-> r8 sn8-. sn4-> | % 6
  r8 sn8-. sn4-> sn8-. r8 sn4-> | % 7
  r4 sn4-> sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 8
  \break
  \mark \default r4 sn4->\f^\markup { \italic "chorus: open up" } r4 sn4-> | % 9
  r4 sn4-> r8 sn8-. sn4-> | % 10
  r8 sn8-. sn4-> sn8-. r8 sn4-> | % 11
  r4 sn4-> r4 sn16 sn16 sn16 sn16-> | % 12
  r4 sn4->\< r4 sn4-> | % 13
  r4 sn4-> r8 sn8-. sn4-> | % 14
  r8 sn8-. sn4-> sn8-. r8 sn4-> | % 15
  r4 sn4->\! sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 16
  \break
  \mark \default r4 sn4->\mp r4 sn4-> | % 17
  r4 sn4-> r8 sn8-. sn4-> | % 18
  r8 sn8-. sn4-> sn8-. r8 sn4-> | % 19
  r4 sn4-> r4 sn16 sn16 sn16 sn16-> | % 20
  r4 sn4->\< r4 sn4-> | % 21
  r4 sn4-> r8 sn8-. sn4-> | % 22
  r8 sn8-. sn4-> sn8-. r8 sn4-> | % 23
  r4 sn4->\! sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 24
  \break
  \mark \default r4 sn4->\ff^\markup { \italic "key change: lift" } r4 sn4-> | % 25
  r4 sn4-> r8 sn8-. sn4-> | % 26
  r8 sn8-. sn4-> sn8-. r8 sn4-> | % 27
  r4 sn4-> r4 sn16 sn16 sn16 sn16-> | % 28
  r4 sn4-> r4 sn4-> | % 29
  r4 sn4-> r8 sn8-. sn4-> | % 30
  r8 sn8-. sn4-> sn8-. r8 sn4-> | % 31
  r4 sn4-> r4 sn16 sn16 sn16 sn16-> | % 32
 \bar "|." }
\new DrumStaff \with { instrumentName = "B.D./Aux" \override StaffSymbol.line-positions = #'(-1 1) drumStyleTable = #(alist->hash-table #'((bassdrum default #f -1) (crashcymbal cross #f 1) (ridecymbal cross #f 1))) \override Clef.stencil = ##f } \drummode { \time 4/4 \mark \default <bd cymr>4\mf^\markup { \italic "straight eighths" } cymr4 <bd cymr>4 cymr4 | % 1
  <bd cymr>4 cymr8 bd8 <bd cymr>4 cymr4 | % 2
  <bd cymr>8 bd8 cymr4 <bd cymr>4 <bd cymr>4 | % 3
  <bd cymr>4 cymr4 <bd cymr>8 bd8 cymr4 | % 4
  <bd cymr>4 cymr4 <bd cymr>4 cymr4 | % 5
  <bd cymr>4 cymr8 bd8 <bd cymr>4 cymr4 | % 6
  <bd cymr>8 bd8 cymr4 <bd cymr>4 <bd cymr>4 | % 7
  <bd cymr>4 cymr4 <bd cymr>8 bd8 cymr4 | % 8
  \break
  \mark \default <bd cymc>4->\f^\markup { \italic "chorus: open up" } cymr4 <bd cymr>4 cymr4 | % 9
  <bd cymr>4 cymr8 bd8 <bd cymr>4 cymr4 | % 10
  <bd cymr>8 bd8 cymr4 <bd cymr>4 <bd cymr>4 | % 11
  <bd cymr>4 cymr4 <bd cymr>8 bd8 cymr4 | % 12
  <bd cymr>4\< cymr4 <bd cymr>4 cymr4 | % 13
  <bd cymr>4 cymr8 bd8 <bd cymr>4 cymr4 | % 14
  <bd cymr>8 bd8 cymr4 <bd cymr>4 <bd cymr>4 | % 15
  <bd cymr>4\! cymr4 <bd cymr>8 bd8 cymr4 | % 16
  \break
  \mark \default <bd cymc>4->\mp cymr4 <bd cymr>4 cymr4 | % 17
  <bd cymr>4 cymr8 bd8 <bd cymr>4 cymr4 | % 18
  <bd cymr>8 bd8 cymr4 <bd cymr>4 <bd cymr>4 | % 19
  <bd cymr>4 cymr4 <bd cymr>8 bd8 cymr4 | % 20
  <bd cymr>4\< cymr4 <bd cymr>4 cymr4 | % 21
  <bd cymr>4 cymr8 bd8 <bd cymr>4 cymr4 | % 22
  <bd cymr>8 bd8 cymr4 <bd cymr>4 <bd cymr>4 | % 23
  <bd cymr>4\! cymr4 <bd cymr>8 bd8 cymr4 | % 24
  \break
  \mark \default <bd cymc>4->\ff^\markup { \italic "key change: lift" } cymr4 <bd cymr>4 cymr4 | % 25
  <bd cymr>4 cymr8 bd8 <bd cymr>4 cymr4 | % 26
  <bd cymr>8 bd8 cymr4 <bd cymr>4 <bd cymr>4 | % 27
  <bd cymr>4 cymr4 <bd cymr>8 bd8 cymr4 | % 28
  <bd cymr>4 cymr4 <bd cymr>4 cymr4 | % 29
  <bd cymr>4 cymr8 bd8 <bd cymr>4 cymr4 | % 30
  <bd cymr>8 bd8 cymr4 <bd cymr>4 <bd cymr>4 | % 31
  <bd cymc>4-> cymr4 <bd cymr>8 bd8 cymr4 | % 32
 \bar "|." } >> >> } }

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

\bookpart { \header { title = "No. 1" instrument = \markup { Trombone 1 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Breathe together and keep every long note full and connected, with a steady half-note pulse. Listen across the band so the chords balance." } \new Staff { \clef bass \compressMMRests \time 4/4 \key bes \major \tempo "Andante" 4 = 72 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default d4\mf d4 d4 d4 | % 9
  ees4 ees4 ees4 ees4 \breathe | % 10
  ees2 c4 c4 | % 11
  a,4 a,4 a,2 \breathe | % 12
  d4 d4 d4 d4 | % 13
  d4 d4 d4 d4 \breathe | % 14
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
  ees4 ees4 ees4 ees4 \breathe | % 26
  ees2 c4 c4 | % 27
  a,4 a,4 a,2 \breathe | % 28
  bes,2 bes,4 bes,4 | % 29
  bes,2 bes,2 \breathe | % 30
  c4^\markup { \italic "rit." } c4 c4 c4 | % 31
  d1\mf | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 100" opus = "Lock your eighth notes to the rhythm section and keep the anticipations (the 'and' of 2 and 4) light and short. The last section turns to major, so let it shine." } \new Staff { \clef bass \compressMMRests \time 4/4 \key d \minor \tempo "Latin groove" 4 = 112 \mark \default r8 a8-.\mf^\markup { \italic "light and bouncy" } r8 a8-. r8 a8-. r8 a8-. | % 1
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
 } }

\bookpart { \header { title = "No. 1" instrument = \markup { Trombone 1 — Band Sight-Reading: Book 1 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Swing the eighth notes, long then short, over a relaxed, steady quarter-note pulse. Phrase the bridge softly and build into the last section." } \new Staff { \clef bass \compressMMRests \time 4/4 \key c \minor \tempo "Medium swing" 4 = 108 \mark \default r4 ees'4-.\mf^\markup { \italic "swing eighths" } r4 ees'4-. | % 1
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
 }
\score { \header { piece = "No. 100" opus = "Count 7/8 as 2+2+3 and 5/4 as 3+2, keeping the eighth note constant. Read the new key signature at the finale before you play it." } \new Staff { \clef bass \compressMMRests \time 2,2,3 7/8 \key c \minor \tempo "Driving" 4 = 96 \mark \default ees4->\mf^\markup { \italic "2 + 2 + 3" } ees4-> ees4.-> | % 1
  ees4-> ees4-> ees4.-> | % 2
  f4-> f4-> f4.-> | % 3
  ees4-> ees4-> ees4.-> | % 4
  ees4-> ees4-> ees4.-> \breathe | % 5
  f4-> f4-> f4.-> | % 6
  f4-> f4-> f4.-> | % 7
  ees4-> ees4-> ees4.-> | % 8
  \break
  \time 3,2 5/4 \key g \minor \tempo "Lyrical" 4 = 72 \mark \default R1*5/4 | % 9
  R1*5/4 | % 10
  R1*5/4 | % 11
  R1*5/4 | % 12
  R1*5/4 | % 13
  R1*5/4 | % 14
  R1*5/4 | % 15
  R1*5/4 | % 16
  \break
  \time 2,2,3 7/8 \key c \minor \tempo "Tempo I" 4 = 96 \mark \default ees4->\f ees4-> ees4.-> | % 17
  ees4-> ees4-> ees4.-> | % 18
  f4-> f4-> f4.-> | % 19
  ees4-> ees4-> ees4.-> | % 20
  ees4-> ees4-> ees4.-> \breathe | % 21
  f4-> f4-> f4.-> | % 22
  f4-> f4-> f4.-> | % 23
  ees4-> ees4-> ees4.-> | % 24
  \break
  \time 4/4 \key b \major \tempo "Maestoso" 4 = 76 \mark \default r4 dis4-. r4 dis4-. | % 25
  r4 e4-. r4 e4-. | % 26
  r4 e4-. r4 e4-. | % 27
  r4 dis4-. r4 dis4-. | % 28
  r4 fis4-.\< r4 fis4-. | % 29
  r4 e4-. r4 e4-. | % 30
  r4 e4-. r4 e4-. | % 31
  r4 dis4-.\!\ff r4 dis4-. | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 50" instrument = \markup { Trombone 1 — Band Sight-Reading: Book 2 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 50" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4. Play the accents sharply, make the chorus bigger than the verse, and let the key change lift the whole band." } \new Staff { \clef bass \compressMMRests \time 4/4 \key e \minor \tempo "Driving rock" 4 = 126 \mark \default r4 e'4->\mf^\markup { \italic "straight eighths" } r4 e'4-> | % 1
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
 } }

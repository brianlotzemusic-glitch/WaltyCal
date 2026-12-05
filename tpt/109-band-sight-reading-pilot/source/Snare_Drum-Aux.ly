\version "2.24.3"
#(set-global-staff-size 18)

\paper { paper-width = 8.5\in paper-height = 11\in left-margin = 0.6\in right-margin = 0.6\in top-margin = 0.55\in bottom-margin = 0.6\in
  indent = 0 ragged-right = ##f ragged-bottom = ##f ragged-last-bottom = ##f page-breaking = #ly:minimal-breaking
  system-system-spacing = #'((basic-distance . 34) (minimum-distance . 24) (padding . 6) (stretchability . 400))
  scoreTitleMarkup = ##f
  bookTitleMarkup = \markup { \column { \fill-line { \fontsize #3 \bold \fromproperty #'header:title }
       \fill-line { \italic \fromproperty #'header:subtitle } \fill-line { \bold \fromproperty #'header:instrument \null } \vspace #0.3 } }
  oddFooterMarkup = \markup { \fill-line { \fontsize #-2 \fromproperty #'header:footer } }
  evenFooterMarkup = \markup { \fill-line { \fontsize #-2 \fromproperty #'header:footer } } }
\layout { \context { \Score \override BarNumber.break-visibility = #end-of-line-invisible barNumberVisibility = #all-bar-numbers-visible
    \override BarNumber.font-size = #-3 \override RehearsalMark.stencil = #(make-stencil-boxer 0.1 0.8 ly:text-interface::print)
    \override RehearsalMark.font-size = #1 \override MultiMeasureRest.expand-limit = #1 \override MetronomeMark.padding = #1.2
    \override RehearsalMark.padding = #0.8 }
  \context { \Staff \override TimeSignature.break-align-anchor-alignment = #CENTER } }

\header { tagline = ##f }

\bookpart { \header { title = "001  First Light" subtitle = "Year 1 · Chorale" instrument = \markup { Snare Drum / Aux } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table #'((snare default #f 0))) \override Clef.stencil = ##f } \drummode { \compressMMRests \time 4/4 \tempo "Andante" 4 = 72 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default sn4\mf sn4 sn4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn4 sn4 | % 11
  sn4 sn4 sn4 sn4 | % 12
  sn4 sn4 sn4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn4 sn4 | % 15
  sn4 sn4 sn4 sn4 | % 16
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
  \mark \default sn4\f sn4 sn4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn4 sn4 | % 27
  sn4 sn4 sn4 sn4 | % 28
  sn4 sn4 sn4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn4 sn4 | % 31
  sn1:32\mf | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "025  Harvest Waltz" subtitle = "Year 1 · Waltz, folk-song style" instrument = \markup { Snare Drum / Aux } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table #'((snare default #f 0))) \override Clef.stencil = ##f } \drummode { \compressMMRests \time 3/4 \tempo "Moderato waltz" 4 = 120 \mark \default r4 sn4-.\mf sn4-. | % 1
  r4 sn4-. sn4-. | % 2
  r4 sn4-. sn4-. | % 3
  r4 sn4-. sn4-. | % 4
  r4 sn4-. sn4-. | % 5
  r4 sn4-. sn4-. | % 6
  r4 sn4-. sn4-. | % 7
  r4 sn4-. sn4-. | % 8
  \break
  \mark \default r4 sn4-.\f sn4-. | % 9
  r4 sn4-. sn4-. | % 10
  r4 sn4-. sn4-. | % 11
  r4 sn4-. sn4-. | % 12
  r4 sn4-. sn4-. | % 13
  r4 sn4-. sn4-. | % 14
  r4 sn4-. sn4-. | % 15
  r4 sn4-. sn4-. | % 16
  \break
  \tempo "Più calmo" 4 = 108 \mark \default R1*3/4 | % 17
  R1*3/4 | % 18
  R1*3/4 | % 19
  R1*3/4 | % 20
  R1*3/4 | % 21
  R1*3/4 | % 22
  R1*3/4 | % 23
  sn2.:32 | % 24
  \break
  \tempo "A tempo" 4 = 120 \mark \default r4 sn4-.\mf sn4-. | % 25
  r4 sn4-. sn4-. | % 26
  r4 sn4-. sn4-. | % 27
  r4 sn4-. sn4-. | % 28
  r4 sn4-.\< sn4-. | % 29
  r4 sn4-. sn4-. | % 30
  r4 sn4-.\! sn4-. | % 31
  r4 sn4-.\f sn4-. | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "050  Parade Ground" subtitle = "Year 1 · March" instrument = \markup { Snare Drum / Aux } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table #'((snare default #f 0))) \override Clef.stencil = ##f } \drummode { \compressMMRests \time 2/4 \tempo "March" 4 = 116 \mark \default sn8->\f sn8 sn8-> sn8 | % 1
  sn8-> sn8 sn8-> sn8 | % 2
  sn8-> sn8 sn8-> sn8 | % 3
  sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 4
  \mark \default sn8->\mf sn8 sn8-> sn8 | % 5
  sn8-> sn8 sn8-> sn8 | % 6
  sn8-> sn8 sn8-> sn8 | % 7
  sn8-> sn8 sn8-> sn8 | % 8
  \break
  sn8-> sn8 sn8-> sn8 | % 9
  sn8-> sn8 sn8-> sn8 | % 10
  sn8-> sn8 sn8-> sn8 | % 11
  sn8-> sn8 sn8-> sn8 | % 12
  \mark \default sn8->\f sn8 sn8-> sn8 | % 13
  sn8-> sn8 sn8-> sn8 | % 14
  sn8-> sn8 sn8-> sn8 | % 15
  sn8-> sn8 sn8-> sn8 | % 16
  \break
  sn8-> sn8 sn8-> sn8 | % 17
  sn8-> sn8 sn8-> sn8 | % 18
  sn8-> sn8 sn8-> sn8 | % 19
  sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 20
  \tempo "Trio" 4 = 108 \mark \default sn8->\p^\markup { \italic "legato" } sn8 sn8-> sn8 | % 21
  sn8-> sn8 sn8-> sn8 | % 22
  sn8-> sn8 sn8-> sn8 | % 23
  sn8-> sn8 sn8-> sn8 | % 24
  \break
  sn8-> sn8 sn8-> sn8 | % 25
  sn8-> sn8 sn8-> sn8 | % 26
  sn8-> sn8 sn8-> sn8 | % 27
  sn8-> sn8 sn8-> sn8 | % 28
  \tempo "Più mosso" 4 = 126 \mark \default sn8->\ff^\markup { \italic "grandioso" } sn8 sn8-> sn8 | % 29
  sn8-> sn8 sn8-> sn8 | % 30
  sn8-> sn8 sn8-> sn8 | % 31
  sn8-> sn8 sn8-> sn8 | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "075  Blue Lantern" subtitle = "Year 1 · Medium swing" instrument = \markup { Snare Drum / Aux } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table #'((snare default #f 0))) \override Clef.stencil = ##f } \drummode { \compressMMRests \time 4/4 \tempo "Medium swing" 4 = 108 \mark \default r4 sn4-.\mf^\markup { \italic "swing eighths" } r4 sn4-. | % 1
  r4 sn4-. r4 sn4-. | % 2
  r4 sn4-. r4 sn4-. | % 3
  r4 sn4-. r4 sn4-. | % 4
  r4 sn4-. r4 sn4-. | % 5
  r4 sn4-. r4 sn4-. | % 6
  r4 sn4-. r4 sn4-. | % 7
  r4 sn4-. r4 sn4-. | % 8
  \break
  \mark \default r4 sn4-. r4 sn4-. | % 9
  r4 sn4-. r4 sn4-. | % 10
  r4 sn4-. r4 sn4-. | % 11
  r4 sn4-. r4 sn4-. | % 12
  r4 sn4-. r4 sn4-. | % 13
  r4 sn4-. r4 sn4-. | % 14
  r4 sn4-. r4 sn4-. | % 15
  r4 sn4-. r4 sn4-. | % 16
  \break
  \mark \default r4 sn4-.\mp^\markup { \italic "bridge" } r4 sn4-. | % 17
  r4 sn4-. r4 sn4-. | % 18
  r4 sn4-. r4 sn4-. | % 19
  r4 sn4-. r4 sn4-. | % 20
  r4 sn4-.\< r4 sn4-. | % 21
  r4 sn4-. r4 sn4-. | % 22
  r4 sn4-. r4 sn4-. | % 23
  r4 sn4-.\! r4 sn4-. | % 24
  \break
  \mark \default r4 sn4-.\f r4 sn4-. | % 25
  r4 sn4-. r4 sn4-. | % 26
  r4 sn4-. r4 sn4-. | % 27
  r4 sn4-. r4 sn4-. | % 28
  r4 sn4-. r4 sn4-. | % 29
  r4 sn4-. r4 sn4-. | % 30
  r4 sn4-.^\markup { \italic "rit." } r4 sn4-. | % 31
  r4 sn4-.\mf r4 sn4-. | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "100  Harbor Lights" subtitle = "Year 1 · Jig, hymn and maestoso" instrument = \markup { Snare Drum / Aux } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table #'((snare default #f 0))) \override Clef.stencil = ##f } \drummode { \compressMMRests \time 6/8 \tempo "Jig tempo" 4. = 84 \mark \default sn8->\mf^\markup { \italic "dancing" } sn8 sn8 sn8-> sn8 sn8 | % 1
  sn8-> sn8 sn8 sn8-> sn8 sn8 | % 2
  sn8-> sn8 sn8 sn8-> sn8 sn8 | % 3
  sn8-> sn8 sn8 sn8-> sn8 sn8 | % 4
  sn8-> sn8 sn8 sn8-> sn8 sn8 | % 5
  sn8-> sn8 sn8 sn8-> sn8 sn8 | % 6
  sn8-> sn8 sn8 sn8-> sn8 sn8 | % 7
  sn8-> sn8 sn8 sn8-> sn8 sn8 | % 8
  \break
  \tempo "Lyrical" 4. = 72 \mark \default R1*6/8 | % 9
  R1*6/8 | % 10
  R1*6/8 | % 11
  R1*6/8 | % 12
  R1*6/8 | % 13
  R1*6/8 | % 14
  R1*6/8 | % 15
  sn2.:32 | % 16
  \break
  \time 2/2 \tempo "Maestoso" 2 = 80 \mark \default sn4->\f sn4 sn4-> sn4 | % 17
  sn4-> sn4 sn4-> sn4 | % 18
  sn4-> sn4 sn4-> sn4 | % 19
  sn4-> sn4 sn4-> sn4 | % 20
  sn4-> sn4 sn4-> sn4 | % 21
  sn4-> sn4 sn4-> sn4 | % 22
  sn4-> sn4 sn4-> sn4 | % 23
  sn4-> sn4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 24
  \break
  \time 6/8 \tempo "Più mosso" 4. = 96 \mark \default sn8-> sn8 sn8 sn8-> sn8 sn8 | % 25
  sn8-> sn8 sn8 sn8-> sn8 sn8 | % 26
  sn8-> sn8 sn8 sn8-> sn8 sn8 | % 27
  sn8-> sn8 sn8 sn8-> sn8 sn8 | % 28
  sn8->\< sn8 sn8 sn8-> sn8 sn8 | % 29
  sn8-> sn8 sn8 sn8-> sn8 sn8 | % 30
  sn8->\! sn8 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 31
  sn8->\ff sn8 sn8 sn8-> sn8 sn8 | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "100  Crossroads" subtitle = "Year 4 · Odd meters and a key change" instrument = \markup { Snare Drum / Aux } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table #'((snare default #f 0))) \override Clef.stencil = ##f } \drummode { \compressMMRests \time 2,2,3 7/8 \tempo "Driving" 4 = 96 \mark \default r4 sn8->\mf^\markup { \italic "2 + 2 + 3" } r2 | % 1
  r4 sn8-> r2 | % 2
  r4 sn8-> r2 | % 3
  r4 sn8-> r2 | % 4
  r4 sn8-> r2 | % 5
  r4 sn8-> r2 | % 6
  r4 sn8-> r2 | % 7
  r4 sn8-> r2 | % 8
  \break
  \time 3,2 5/4 \tempo "Lyrical" 4 = 72 \mark \default R1*5/4 | % 9
  R1*5/4 | % 10
  R1*5/4 | % 11
  R1*5/4 | % 12
  R1*5/4 | % 13
  R1*5/4 | % 14
  R1*5/4 | % 15
  sn1:32 sn4:32 | % 16
  \break
  \time 2,2,3 7/8 \tempo "Tempo I" 4 = 96 \mark \default r4 sn8->\f r2 | % 17
  r4 sn8-> r2 | % 18
  r4 sn8-> r2 | % 19
  r4 sn8-> r2 | % 20
  r4 sn8-> r2 | % 21
  r4 sn8-> r2 | % 22
  r4 sn8-> r2 | % 23
  r4 sn8-> sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 24
  \break
  \time 4/4 \tempo "Maestoso" 4 = 76 \mark \default sn4-> sn4 sn4-> sn4 | % 25
  sn4-> sn4 sn4-> sn4 | % 26
  sn4-> sn4 sn4-> sn4 | % 27
  sn4-> sn4 sn4-> sn4 | % 28
  sn4->\< sn4 sn4-> sn4 | % 29
  sn4-> sn4 sn4-> sn4 | % 30
  sn4-> sn4 sn4-> sn4 | % 31
  sn4->\!\ff sn4 sn4-> sn4 | % 32
 \bar "|." }
 } }

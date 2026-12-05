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

\bookpart { \header { title = "001  First Light" subtitle = "Year 1 · Chorale" instrument = \markup { Bass Drum / Cymbals } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-1 1) drumStyleTable = #(alist->hash-table #'((bassdrum default #f -1) (crashcymbal cross #f 1))) \override Clef.stencil = ##f } \drummode { \compressMMRests \time 4/4 \tempo "Andante" 4 = 72 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default bd2\mf bd2 | % 9
  bd2 bd2 | % 10
  bd2 bd2 | % 11
  bd2 bd2 | % 12
  bd2 bd2 | % 13
  bd2 bd2 | % 14
  bd2 bd2 | % 15
  bd2 bd2 | % 16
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
  bd2 bd2 | % 26
  bd2 bd2 | % 27
  bd2 bd2 | % 28
  bd2 bd2 | % 29
  bd2 bd2 | % 30
  bd2^\markup { \italic "rit." } bd2 | % 31
  cymc2->\mf r2 | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "025  Harvest Waltz" subtitle = "Year 1 · Waltz, folk-song style" instrument = \markup { Bass Drum / Cymbals } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-1 1) drumStyleTable = #(alist->hash-table #'((bassdrum default #f -1) (crashcymbal cross #f 1))) \override Clef.stencil = ##f } \drummode { \compressMMRests \time 3/4 \tempo "Moderato waltz" 4 = 120 \mark \default bd4\mf r2 | % 1
  bd4 r2 | % 2
  bd4 r2 | % 3
  bd4 r2 | % 4
  bd4 r2 | % 5
  bd4 r2 | % 6
  bd4 r2 | % 7
  bd4 r2 | % 8
  \break
  \mark \default bd4\f r2 | % 9
  bd4 r2 | % 10
  bd4 r2 | % 11
  bd4 r2 | % 12
  bd4 r2 | % 13
  bd4 r2 | % 14
  bd4 r2 | % 15
  bd4 r2 | % 16
  \break
  \tempo "Più calmo" 4 = 108 \mark \default R1*3/4 | % 17
  R1*3/4 | % 18
  R1*3/4 | % 19
  R1*3/4 | % 20
  R1*3/4 | % 21
  R1*3/4 | % 22
  R1*3/4 | % 23
  R1*3/4 | % 24
  \break
  \tempo "A tempo" 4 = 120 \mark \default bd4\mf r2 | % 25
  bd4 r2 | % 26
  bd4 r2 | % 27
  bd4 r2 | % 28
  bd4\< r2 | % 29
  bd4 r2 | % 30
  bd4\! r2 | % 31
  <bd cymc>4->\f r2 | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "050  Parade Ground" subtitle = "Year 1 · March" instrument = \markup { Bass Drum / Cymbals } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-1 1) drumStyleTable = #(alist->hash-table #'((bassdrum default #f -1) (crashcymbal cross #f 1))) \override Clef.stencil = ##f } \drummode { \compressMMRests \time 2/4 \tempo "March" 4 = 116 \mark \default bd4\f bd4 | % 1
  bd4 bd4 | % 2
  bd4 bd4 | % 3
  bd4 bd4 | % 4
  \mark \default <bd cymc>4->\mf bd4 | % 5
  bd4 bd4 | % 6
  bd4 bd4 | % 7
  bd4 bd4 | % 8
  \break
  bd4 bd4 | % 9
  bd4 bd4 | % 10
  bd4 bd4 | % 11
  bd4 bd4 | % 12
  \mark \default bd4\f bd4 | % 13
  bd4 bd4 | % 14
  bd4 bd4 | % 15
  bd4 bd4 | % 16
  \break
  bd4 bd4 | % 17
  bd4 bd4 | % 18
  bd4 bd4 | % 19
  bd4 bd4 | % 20
  \tempo "Trio" 4 = 108 \mark \default bd4\p^\markup { \italic "legato" } bd4 | % 21
  bd4 bd4 | % 22
  bd4 bd4 | % 23
  bd4 bd4 | % 24
  \break
  bd4 bd4 | % 25
  bd4 bd4 | % 26
  bd4 bd4 | % 27
  bd4 bd4 | % 28
  \tempo "Più mosso" 4 = 126 \mark \default bd4\ff^\markup { \italic "grandioso" } bd4 | % 29
  bd4 bd4 | % 30
  bd4 bd4 | % 31
  <bd cymc>4-> bd4 | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "075  Blue Lantern" subtitle = "Year 1 · Medium swing" instrument = \markup { Bass Drum / Cymbals } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-1 1) drumStyleTable = #(alist->hash-table #'((bassdrum default #f -1) (crashcymbal cross #f 1))) \override Clef.stencil = ##f } \drummode { \compressMMRests \time 4/4 \tempo "Medium swing" 4 = 108 \mark \default bd4--\mf^\markup { \italic "swing eighths" } r4 bd4-- r4 | % 1
  bd4-- r4 bd4-- r4 | % 2
  bd4-- r4 bd4-- r4 | % 3
  bd4-- r4 bd4-- r4 | % 4
  bd4-- r4 bd4-- r4 | % 5
  bd4-- r4 bd4-- r4 | % 6
  bd4-- r4 bd4-- r4 | % 7
  bd4-- r4 bd4-- r4 | % 8
  \break
  \mark \default bd4-- r4 bd4-- r4 | % 9
  bd4-- r4 bd4-- r4 | % 10
  bd4-- r4 bd4-- r4 | % 11
  bd4-- r4 bd4-- r4 | % 12
  bd4-- r4 bd4-- r4 | % 13
  bd4-- r4 bd4-- r4 | % 14
  bd4-- r4 bd4-- r4 | % 15
  bd4-- r4 bd4-- r4 | % 16
  \break
  \mark \default bd4--\mp^\markup { \italic "bridge" } r4 bd4-- r4 | % 17
  bd4-- r4 bd4-- r4 | % 18
  bd4-- r4 bd4-- r4 | % 19
  bd4-- r4 bd4-- r4 | % 20
  bd4--\< r4 bd4-- r4 | % 21
  bd4-- r4 bd4-- r4 | % 22
  bd4-- r4 bd4-- r4 | % 23
  bd4--\! r4 bd4-- r4 | % 24
  \break
  \mark \default <bd cymc>4->\f r4 bd4-- r4 | % 25
  bd4-- r4 bd4-- r4 | % 26
  bd4-- r4 bd4-- r4 | % 27
  bd4-- r4 bd4-- r4 | % 28
  bd4-- r4 bd4-- r4 | % 29
  bd4-- r4 bd4-- r4 | % 30
  bd4--^\markup { \italic "rit." } r4 bd4-- r4 | % 31
  <bd cymc>4->\mf r4 bd4-- r4 | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "100  Harbor Lights" subtitle = "Year 1 · Jig, hymn and maestoso" instrument = \markup { Bass Drum / Cymbals } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-1 1) drumStyleTable = #(alist->hash-table #'((bassdrum default #f -1) (crashcymbal cross #f 1))) \override Clef.stencil = ##f } \drummode { \compressMMRests \time 6/8 \tempo "Jig tempo" 4. = 84 \mark \default bd4.\mf^\markup { \italic "dancing" } bd4. | % 1
  bd4. bd4. | % 2
  bd4. bd4. | % 3
  bd4. bd4. | % 4
  bd4. bd4. | % 5
  bd4. bd4. | % 6
  bd4. bd4. | % 7
  bd4. bd4. | % 8
  \break
  \tempo "Lyrical" 4. = 72 \mark \default R1*6/8 | % 9
  R1*6/8 | % 10
  R1*6/8 | % 11
  R1*6/8 | % 12
  R1*6/8 | % 13
  R1*6/8 | % 14
  R1*6/8 | % 15
  R1*6/8 | % 16
  \break
  \time 2/2 \tempo "Maestoso" 2 = 80 \mark \default <bd cymc>4->\f r4 bd2 | % 17
  bd2 bd2 | % 18
  bd2 bd2 | % 19
  bd2 bd2 | % 20
  bd2 bd2 | % 21
  bd2 bd2 | % 22
  bd2 bd2 | % 23
  bd2 bd2 | % 24
  \break
  \time 6/8 \tempo "Più mosso" 4. = 96 \mark \default bd4. bd4. | % 25
  bd4. bd4. | % 26
  bd4. bd4. | % 27
  bd4. bd4. | % 28
  bd4.\< bd4. | % 29
  bd4. bd4. | % 30
  bd4.\! bd4. | % 31
  <bd cymc>4->\ff r8 bd4. | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "100  Crossroads" subtitle = "Year 4 · Odd meters and a key change" instrument = \markup { Bass Drum / Cymbals } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-1 1) drumStyleTable = #(alist->hash-table #'((bassdrum default #f -1) (crashcymbal cross #f 1))) \override Clef.stencil = ##f } \drummode { \compressMMRests \time 2,2,3 7/8 \tempo "Driving" 4 = 96 \mark \default bd4->\mf^\markup { \italic "2 + 2 + 3" } bd8-> r8 bd8-> r4 | % 1
  bd4-> bd8-> r8 bd8-> r4 | % 2
  bd4-> bd8-> r8 bd8-> r4 | % 3
  bd4-> bd8-> r8 bd8-> r4 | % 4
  bd4-> bd8-> r8 bd8-> r4 | % 5
  bd4-> bd8-> r8 bd8-> r4 | % 6
  bd4-> bd8-> r8 bd8-> r4 | % 7
  bd4-> bd8-> r8 bd8-> r4 | % 8
  \break
  \time 3,2 5/4 \tempo "Lyrical" 4 = 72 \mark \default R1*5/4 | % 9
  R1*5/4 | % 10
  R1*5/4 | % 11
  R1*5/4 | % 12
  R1*5/4 | % 13
  R1*5/4 | % 14
  R1*5/4 | % 15
  R1*5/4 | % 16
  \break
  \time 2,2,3 7/8 \tempo "Tempo I" 4 = 96 \mark \default bd4->\f bd8-> r8 bd8-> r4 | % 17
  bd4-> bd8-> r8 bd8-> r4 | % 18
  bd4-> bd8-> r8 bd8-> r4 | % 19
  bd4-> bd8-> r8 bd8-> r4 | % 20
  bd4-> bd8-> r8 bd8-> r4 | % 21
  bd4-> bd8-> r8 bd8-> r4 | % 22
  bd4-> bd8-> r8 bd8-> r4 | % 23
  bd4-> bd8-> r8 bd8-> r4 | % 24
  \break
  \time 4/4 \tempo "Maestoso" 4 = 76 \mark \default <bd cymc>4-> r4 bd2 | % 25
  bd2 bd2 | % 26
  bd2 bd2 | % 27
  bd2 bd2 | % 28
  bd2\< bd2 | % 29
  bd2 bd2 | % 30
  bd2 bd2 | % 31
  <bd cymc>4->\!\ff r4 bd2 | % 32
 \bar "|." }
 } }

\version "2.24.3"
#(set-global-staff-size 16)

\paper { paper-width = 8.5\in paper-height = 11\in left-margin = 0.55\in right-margin = 0.55\in top-margin = 0.45\in bottom-margin = 0.5\in
  indent = 0 ragged-right = ##f ragged-bottom = ##t ragged-last-bottom = ##t page-breaking = #ly:minimal-breaking
  system-system-spacing = #'((basic-distance . 15) (minimum-distance . 11) (padding . 3) (stretchability . 3))
  score-system-spacing = #'((basic-distance . 12) (minimum-distance . 9) (padding . 2) (stretchability . 0))
  markup-system-spacing = #'((basic-distance . 6) (minimum-distance . 4) (padding . 1) (stretchability . 0))
  score-markup-spacing = #'((basic-distance . 9) (minimum-distance . 6) (padding . 1) (stretchability . 0))
  scoreTitleMarkup = \markup { \column { \vspace #1.5
       \fill-line { \fontsize #6 \fromproperty #'header:piece }
       \vspace #0.2
       \override #'(line-width . 112) \fontsize #0 \italic \wordwrap-field #'header:opus \vspace #0.6 } }
  bookTitleMarkup = ##f
  oddHeaderMarkup = \markup { \fill-line { \bold \fromproperty #'header:instrument \fromproperty #'page:page-number-string } }
  evenHeaderMarkup = \markup { \fill-line { \bold \fromproperty #'header:instrument \fromproperty #'page:page-number-string } }
  oddFooterMarkup = \markup { \fill-line { \fontsize #-3 \fromproperty #'header:footer } }
  evenFooterMarkup = \markup { \fill-line { \fontsize #-3 \fromproperty #'header:footer } } }
\layout { \context { \Score \override BarNumber.break-visibility = #end-of-line-invisible barNumberVisibility = #all-bar-numbers-visible
    \override BarNumber.font-size = #-3 \override RehearsalMark.stencil = #(make-stencil-boxer 0.1 0.8 ly:text-interface::print)
    \override RehearsalMark.font-size = #1 \override MultiMeasureRest.expand-limit = #1 \override MetronomeMark.padding = #1.2
    \override RehearsalMark.padding = #0.8 }
  \context { \Staff \override TimeSignature.break-align-anchor-alignment = #CENTER } }

\header { tagline = ##f }

\bookpart { \header { title = "No. 1" instrument = \markup { Snare Drum / Aux — Year 1 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Breathe together and keep every long note full and connected, with a steady half-note pulse. Listen across the band so the chords balance." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table #'((snare default #f 0) (sidestick cross #f 0))) \override Clef.stencil = ##f } \drummode { \compressMMRests \time 4/4 \tempo "Andante" 4 = 72 \mark \default R1*4/4 | % 1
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
 }
\score { \header { piece = "No. 25" opus = "Feel one beat to the bar: a gentle 'one', then two light pulses. Sing the slower middle section softly, then return to the first tempo." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table #'((snare default #f 0) (sidestick cross #f 0))) \override Clef.stencil = ##f } \drummode { \compressMMRests \time 3/4 \tempo "Moderato waltz" 4 = 120 \mark \default r4 sn4-.\mf sn4-. | % 1
  r4 sn8-. sn8 sn4-. | % 2
  r4 sn4-. sn4-> | % 3
  r4 sn4-. sn8-> sn8-> | % 4
  r4 sn4-. sn4-. | % 5
  r4 sn8-. sn8 sn4-. | % 6
  r4 sn4-. sn4-> | % 7
  r4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 8
  \break
  \mark \default r4 sn4-.\f sn4-. | % 9
  r4 sn8-. sn8 sn4-. | % 10
  r4 sn4-. sn4-> | % 11
  r4 sn4-. sn8-> sn8-> | % 12
  r4 sn4-. sn4-. | % 13
  r4 sn8-. sn8 sn4-. | % 14
  r4 sn4-. sn4-> | % 15
  r4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 16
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
  r4 sn8-. sn8 sn4-. | % 26
  r4 sn4-. sn4-> | % 27
  r4 sn4-. sn8-> sn8-> | % 28
  r4 sn4-.\< sn4-. | % 29
  r4 sn8-. sn8 sn4-. | % 30
  r4 sn4-.\! sn4-> | % 31
  r4 sn4-.\f sn8-> sn8-> | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 50" instrument = \markup { Snare Drum / Aux — Year 1 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 50" opus = "Play the eighths short and the accents strong, and keep the march tempo steady. Make the trio smooth and legato, then drive into the finish." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table #'((snare default #f 0) (sidestick cross #f 0))) \override Clef.stencil = ##f } \drummode { \compressMMRests \time 2/4 \tempo "March" 4 = 116 \mark \default sn8->\f sn8 sn8-> sn8 | % 1
  sn8 sn8 sn4-> | % 2
  sn8-> sn8 sn8 sn8-> | % 3
  sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 4
  \mark \default sn8->\mf sn8 sn8-> sn8 | % 5
  sn8 sn8 sn4-> | % 6
  sn8-> sn8 sn8 sn8-> | % 7
  sn8 sn8 sn8-> sn8-> | % 8
  \break
  sn8-> sn8 sn8-> sn8 | % 9
  sn8 sn8 sn4-> | % 10
  sn8-> sn8 sn8 sn8-> | % 11
  sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 12
  \mark \default sn8->\f sn8 sn8-> sn8 | % 13
  sn8 sn8 sn4-> | % 14
  sn8-> sn8 sn8 sn8-> | % 15
  sn8 sn8 sn8-> sn8-> | % 16
  \break
  sn8-> sn8 sn8-> sn8 | % 17
  sn8 sn8 sn4-> | % 18
  sn8-> sn8 sn8 sn8-> | % 19
  sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 20
  \tempo "Trio" 4 = 108 \mark \default sn8->\p^\markup { \italic "legato" } sn8 sn8-> sn8 | % 21
  sn8 sn8 sn4-> | % 22
  sn8-> sn8 sn8 sn8-> | % 23
  sn8 sn8 sn8-> sn8-> | % 24
  \break
  sn8-> sn8 sn8-> sn8 | % 25
  sn8 sn8 sn4-> | % 26
  sn8-> sn8 sn8 sn8-> | % 27
  sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 28
  \tempo "Più mosso" 4 = 126 \mark \default sn8->\ff^\markup { \italic "grandioso" } sn8 sn8-> sn8 | % 29
  sn8 sn8 sn4-> | % 30
  sn8-> sn8 sn8 sn8-> | % 31
  sn8 sn8 sn8-> sn8-> | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 75" opus = "Swing the eighth notes, long then short, over a relaxed, steady quarter-note pulse. Phrase the bridge softly and build into the last section." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table #'((snare default #f 0) (sidestick cross #f 0))) \override Clef.stencil = ##f } \drummode { \compressMMRests \time 4/4 \tempo "Medium swing" 4 = 108 \mark \default r4. sn8-.\mf^\markup { \italic "swing eighths" } r4. sn8-. | % 1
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
 } }

\bookpart { \header { title = "No. 100" instrument = \markup { Snare Drum / Aux — Year 1 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 100" opus = "The tempo and key change at nearly every rehearsal letter, so read each key signature and tempo mark before you play and keep the beat steady through every change." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table #'((snare default #f 0) (sidestick cross #f 0))) \override Clef.stencil = ##f } \drummode { \compressMMRests \time 6/8 \tempo "Jig tempo" 4. = 84 \mark \default sn8->\mf^\markup { \italic "dancing" } sn8 sn8 sn8-> sn8 sn8 | % 1
  sn4.-> sn8 sn8 sn8 | % 2
  sn8-> sn8 sn8 sn4.-> | % 3
  sn4.-> sn8 sn8 sn8-> | % 4
  sn8-> sn8 sn8 sn8-> sn8 sn8 | % 5
  sn4.-> sn8 sn8 sn8 | % 6
  sn8-> sn8 sn8 sn4.-> | % 7
  r4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 8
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
  sn4 sn4 sn2-> | % 18
  sn4-> sn4 sn4 sn4-> | % 19
  sn4 sn4 sn4-> sn4-> | % 20
  sn4-> sn4 sn4-> sn4 | % 21
  sn4 sn4 sn2-> | % 22
  sn4-> sn4 sn4 sn4-> | % 23
  sn4 sn4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 24
  \break
  \time 6/8 \tempo "Più mosso" 4. = 96 \mark \default sn8-> sn8 sn8 sn8-> sn8 sn8 | % 25
  sn4.-> sn8 sn8 sn8 | % 26
  sn8-> sn8 sn8 sn4.-> | % 27
  sn4.-> sn8 sn8 sn8-> | % 28
  sn8->\< sn8 sn8 sn8-> sn8 sn8 | % 29
  sn4.-> sn8 sn8 sn8 | % 30
  sn8->\! sn8 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 31
  sn4.->\ff sn8 sn8 sn8-> | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 60" instrument = \markup { Snare Drum / Aux — Year 2 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 60" opus = "Lock your eighth notes to the rhythm section and keep the anticipations (the 'and' of 2 and 4) light and short. The last section turns to major, so let it shine." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table #'((snare default #f 0) (sidestick cross #f 0))) \override Clef.stencil = ##f } \drummode { \compressMMRests \time 4/4 \tempo "Latin groove" 4 = 112 \mark \default ss8\mf^\markup { \italic "light and bouncy" } r4 ss8 r4 ss8 r8 | % 1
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
 } }

\bookpart { \header { title = "No. 80" instrument = \markup { Snare Drum / Aux — Year 3 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 80" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4. Play the accents sharply, make the chorus bigger than the verse, and let the key change lift the whole band." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table #'((snare default #f 0) (sidestick cross #f 0))) \override Clef.stencil = ##f } \drummode { \compressMMRests \time 4/4 \tempo "Driving rock" 4 = 126 \mark \default r4 sn4->\mf^\markup { \italic "straight eighths" } r4 sn4-> | % 1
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
 } }

\bookpart { \header { title = "No. 100" instrument = \markup { Snare Drum / Aux — Year 4 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 100" opus = "Count 7/8 as 2+2+3 and 5/4 as 3+2, keeping the eighth note constant. Read the new key signature at the finale before you play it." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table #'((snare default #f 0) (sidestick cross #f 0))) \override Clef.stencil = ##f } \drummode { \compressMMRests \time 2,2,3 7/8 \tempo "Driving" 4 = 96 \mark \default r4 sn8->\mf^\markup { \italic "2 + 2 + 3" } r2 | % 1
  r4 sn8-> r8 sn8-> sn8 r8 | % 2
  r4 sn8-> r2 | % 3
  sn8-> r4. sn16 sn16 sn16 sn16 sn16 sn16-> | % 4
  r4 sn8-> r2 | % 5
  r4 sn8-> r8 sn8-> sn8 r8 | % 6
  r4 sn8-> r2 | % 7
  sn8-> r4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 8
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
  r4 sn8-> r8 sn8-> sn8 r8 | % 18
  r4 sn8-> r2 | % 19
  sn8-> r4. sn16 sn16 sn16 sn16 sn16 sn16-> | % 20
  r4 sn8-> r2 | % 21
  r4 sn8-> r8 sn8-> sn8 r8 | % 22
  r4 sn8-> r2 | % 23
  sn8-> r4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 24
  \break
  \time 4/4 \tempo "Maestoso" 4 = 76 \mark \default sn4-> sn4 sn4-> sn4 | % 25
  sn4.-> sn8 sn4-> sn4 | % 26
  sn4-> sn8 sn8 sn4-> sn8 sn8 | % 27
  sn4-> sn4 sn8 sn8 sn8 sn8 | % 28
  sn4->\< sn4 sn4-> sn4 | % 29
  sn4.-> sn8 sn4-> sn4 | % 30
  sn4-> sn8 sn8 sn4-> sn8 sn8 | % 31
  sn4->\!\ff sn4 sn8 sn8 sn8 sn8 | % 32
 \bar "|." }
 } }

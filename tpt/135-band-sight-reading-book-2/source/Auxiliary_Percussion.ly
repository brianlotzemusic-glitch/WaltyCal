\version "2.24.3"
#(set-global-staff-size 14.5)

\paper { paper-width = 8.5\in paper-height = 11\in left-margin = 0.55\in right-margin = 0.55\in top-margin = 0.45\in bottom-margin = 0.5\in
  indent = 0 ragged-right = ##f ragged-bottom = ##t ragged-last-bottom = ##t page-breaking = #ly:minimal-breaking
  system-system-spacing = #'((basic-distance . 16) (minimum-distance . 11) (padding . 3) (stretchability . 3))
  score-system-spacing = #'((basic-distance . 12) (minimum-distance . 9) (padding . 2) (stretchability . 0))
  markup-system-spacing = #'((basic-distance . 6) (minimum-distance . 4) (padding . 1) (stretchability . 0))
  score-markup-spacing = #'((basic-distance . 9) (minimum-distance . 6) (padding . 1) (stretchability . 0))
  scoreTitleMarkup = \markup { \column { \vspace #1.6
       \line {
         \vcenter \override #'(font-name . "TeX Gyre Schola Bold") \fontsize #10 \fromproperty #'header:number
         \hspace #1.4 \vcenter \with-color #(x11-color 'grey55) \override #'(thickness . 1.6) \draw-line #'(0 . 5.2) \hspace #1.6
         \vcenter \column {
           \with-color #(x11-color 'grey35) \fontsize #-1 \bold "FOCUS"
           \vspace #0.2
           \override #'(line-width . 112) \fontsize #-0.5 \wordwrap-field #'header:opus } }
       \vspace #0.5 \with-color #(x11-color 'grey70) \draw-hline \vspace #0.4 } }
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

\bookpart {  \header { title = "No. 1" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 1" number = "1" opus = "Ride cymbal. Play the swing ride pattern: a quarter on 1, then 2 and the 'and' of 2 together, a quarter on 3, then 4 and the 'and' of 4; the pairs are swung (long-short), and the crash marked Cr. replaces the ride on the downbeat. Play a light, rolling pulse (swing the eighth notes), and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Easy swing" 4 = 126 \mark \default cymr4^\markup { \tiny \bold "Ride cymbal" }\mf cymr8 cymr8 cymr4 cymr8 cymr8 | % 1
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 2
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 3
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 4
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 5
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 6
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 7
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 8
  \break
  \mark \default cymc4->^\markup { \tiny \bold "Cr." }\mp cymr8 cymr8 cymr4 cymr8 cymr8 | % 9
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 10
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 11
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 12
  cymr4\< cymr8 cymr8 cymr4 cymr8 cymr8 | % 13
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 14
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 15
  cymr4\! cymr8 cymr8 cymr4 cymr8 cymr8 | % 16
  \break
  \mark \default cymc4->^\markup { \tiny \bold "Cr." }\f cymr8 cymr8 cymr4 cymr8 cymr8 | % 17
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 18
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 19
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 20
  cymr4\< cymr8 cymr8 cymr4 cymr8 cymr8 | % 21
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 22
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 23
  cymr4\! cymr8 cymr8 cymr4 cymr8 cymr8 | % 24
  \break
  \mark \default cymc4->^\markup { \tiny \bold "Cr." }\mf cymr8 cymr8 cymr4 cymr8 cymr8 | % 25
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 26
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 27
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 28
  cymr4\> cymr8 cymr8 cymr4 cymr8 cymr8 | % 29
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 30
  cymr4^\markup { \italic "rit." } cymr8 cymr8 cymr4 cymr8 cymr8 | % 31
  cymc4->^\markup { \tiny \bold "Cr." }\!\mp r4 r2 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 2" number = "2" opus = "Shaker and Tambourine. Keep the shaker small and quick: the accented notes come from a firmer push, and the rest are barely heard. Hold the tambourine at an angle, strike it with your fingertips or the heel of your hand, and shake it for the long notes. Play a gentle lilt on beats 2 and 3, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 3/4 \tempo "Tempo di valse" 4 = 114 \mark \default mar8->^\markup { \tiny \bold "Shaker" }\mp mar8 mar8 mar8 mar8-> mar8 | % 1
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 2
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 3
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 | % 4
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 5
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 6
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 7
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 | % 8
  \break
  \mark \default mar4->\mf mar8 mar8 mar8-> mar8 | % 9
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 10
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 11
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 | % 12
  mar8->\< mar8 mar8 mar8 mar8-> mar8 | % 13
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 14
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 15
  mar16->\! mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 | % 16
  \break
  \tempo "Più mosso" 4 = 123 \mark \default tamb4->^\markup { \tiny \bold "Tambourine" }\f r4 r4 | % 17
  tamb4-> tamb4 tamb4 | % 18
  tamb4-> tamb4 tamb4 | % 19
  tamb4-> tamb4 tamb4 | % 20
  tamb8->\< tamb8 tamb8 tamb8 tamb8 tamb8 | % 21
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 | % 22
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 | % 23
  tamb8->\! tamb8 tamb8 tamb8 tamb8 tamb8 | % 24
  \break
  \mark \default cymc4->^\markup { \tiny \bold "Suspended cymbal" }\mf r4 r4 | % 25
  cymr4 r4 r4 | % 26
  cymr4 r4 r4 | % 27
  r2 cymr4 | % 28
  cymr2.:32\> | % 29
  cymr4 r4 r4 | % 30
  cymr4^\markup { \italic "rit." } r4 r4 | % 31
  cymc2.:32->^\markup { \tiny \bold "Cr." }\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 3" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 3" number = "3" opus = "Suspended cymbal and Triangle. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 3/4 \tempo "Adagio" 4 = 64 \mark \default cymr2.:32^\markup { \tiny \bold "Suspended cymbal" }\p | % 1
  cymr4 r4 r4 | % 2
  cymr4 r4 r4 | % 3
  r2 cymr4 | % 4
  cymr2.:32 | % 5
  cymr4 r4 r4 | % 6
  cymr4 r4 r4 | % 7
  r2 cymr4 | % 8
  \break
  \mark \default tri4->^\markup { \tiny \bold "Triangle" }\mp tri4 tri4 | % 9
  r4 tri4 tri4 | % 10
  r4 tri4 tri4 | % 11
  r4 tri4 tri4 | % 12
  tri4->\< r4 r4 | % 13
  r4 tri4 tri4 | % 14
  tri4-> r4 r4 | % 15
  tri4->\! r4 tri4:32 | % 16
  \break
  \mark \default tri4->\mf tri4 tri4 | % 17
  r4 tri4 tri4 | % 18
  r4 tri4 tri4 | % 19
  r4 tri4 tri4 | % 20
  tri4->\< r4 r4 | % 21
  r4 tri4 tri4 | % 22
  tri4-> r4 r4 | % 23
  tri4->\! r4 tri4:32 | % 24
  \break
  \mark \default mar4->^\markup { \tiny \bold "Shaker" }\f mar8 mar8 mar8-> mar8 | % 25
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 26
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 27
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 | % 28
  mar8->\> mar8 mar8 mar8 mar8-> mar8 | % 29
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 30
  mar8->^\markup { \italic "rit." } mar8 mar8 mar8 mar8-> mar8 | % 31
  mar4->\!\mp r4 r4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 4" number = "4" opus = "Suspended cymbal and Triangle. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Play a steady two-step pulse, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 2/2 \tempo "Allegro maestoso" 2 = 52 \mark \default cymr1:32^\markup { \tiny \bold "Suspended cymbal" }\f | % 1
  cymr2 r2 | % 2
  cymr2 r2 | % 3
  r2 cymr2 | % 4
  cymr1:32 | % 5
  cymr2 r2 | % 6
  cymr2 r2 | % 7
  r2 cymr2 | % 8
  \break
  \mark \default cymc2->^\markup { \tiny \bold "Cr." }\mp r2 | % 9
  cymr2 r2 | % 10
  cymr2 r2 | % 11
  r2 cymr2 | % 12
  cymr1:32\< | % 13
  cymr2 r2 | % 14
  cymr2 r2 | % 15
  r2 cymr2\! | % 16
  \break
  \tempo "Più mosso" 2 = 56 \mark \default tri2->^\markup { \tiny \bold "Triangle" }\f r2 | % 17
  r2 tri2 | % 18
  tri2-> r2 | % 19
  tri2-> tri2:32 | % 20
  tri2->\< tri2 | % 21
  r2 tri2 | % 22
  tri2-> tri2 | % 23
  tri2->\! tri2 | % 24
  \break
  \mark \default cymc2->^\markup { \tiny \bold "Suspended cymbal" }\ff cymr2 | % 25
  cymr2 cymr2 | % 26
  cymr2 cymr2 | % 27
  cymr2 cymr2 | % 28
  cymr2->\> r2 | % 29
  cymr2 r2 | % 30
  cymr2^\markup { \italic "rit." } r2 | % 31
  cymc1:32->^\markup { \tiny \bold "Cr." }\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 5" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 5" number = "5" opus = "Suspended cymbal and Tambourine. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Hold the tambourine at an angle, strike it with your fingertips or the heel of your hand, and shake it for the long notes. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 2/2 \tempo "Allegretto" 4 = 86 \mark \default cymr1:32^\markup { \tiny \bold "Suspended cymbal" }\mp | % 1
  cymr2 r2 | % 2
  cymr2 r2 | % 3
  r2 cymr2 | % 4
  cymr1:32 | % 5
  cymr2 r2 | % 6
  cymr2 r2 | % 7
  r2 cymr2 | % 8
  \break
  \mark \default tamb4->^\markup { \tiny \bold "Tambourine" } r4 r2 | % 9
  tamb2-> tamb2 | % 10
  tamb2-> tamb2 | % 11
  tamb2-> tamb2 | % 12
  tamb8->\< r8 r4 tamb8 r8 r4 | % 13
  tamb8-> r8 r4 tamb8 r8 r4 | % 14
  tamb8-> r8 r4 tamb8 r8 r4 | % 15
  tamb8->\! r8 r4 tamb8 r8 r4 | % 16
  \break
  \mark \default tri2->^\markup { \tiny \bold "Triangle" }\mf tri2 | % 17
  r2 tri2 | % 18
  tri2-> tri2 | % 19
  tri2-> tri2 | % 20
  r2 tri2\< | % 21
  r2 tri2 | % 22
  r2 tri2 | % 23
  r2 tri2\! | % 24
  \break
  \mark \default cymc2->^\markup { \tiny \bold "Suspended cymbal" }\f r2 | % 25
  cymr2 r2 | % 26
  cymr2 r2 | % 27
  r2 cymr2 | % 28
  cymr1:32\> | % 29
  cymr2 r2 | % 30
  cymr2^\markup { \italic "rit." } r2 | % 31
  cymc1:32->^\markup { \tiny \bold "Cr." }\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 6" number = "6" opus = "Shaker and Wood block. Keep the shaker small and quick: the accented notes come from a firmer push, and the rest are barely heard. Strike the wood block near the edge with a medium stick; play short, dry notes that never cover the melody. Play a light, even, off-beat dance, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Latin groove" 4 = 106 \mark \default mar8->^\markup { \tiny \bold "Shaker" }\mf mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 1
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 2
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 3
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 4
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 5
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 6
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 7
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 8
  \break
  \mark \default mar4->\mp mar8 mar8 mar8-> mar8 mar8 mar8 | % 9
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 10
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 11
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 12
  mar8->\< mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 13
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 14
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 15
  mar16->\! mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 16
  \break
  \tempo "Più mosso" 4 = 114 \mark \default wbh4->^\markup { \tiny \bold "Wood block" }\mf r8 wbh8 r4 wbh8 r8 | % 17
  r4 wbh8 r8 wbh8 r8 r4 | % 18
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 19
  r4 wbh8 r8 wbh8 r8 r4 | % 20
  r4 wbh8\< r8 wbh8 r8 r4 | % 21
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 22
  r4 wbh8 r8 wbh8 r8 r4 | % 23
  wbh8\! r8 r8 wbh8 r4 wbh8 r8 | % 24
  \break
  \mark \default wbh4->\f r8 wbh8 r4 wbh8 r8 | % 25
  r4 wbh8 r8 wbh8 r8 r4 | % 26
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 27
  r4 wbh8 r8 wbh8 r8 r4 | % 28
  r4 wbh8\> r8 wbh8 r8 r4 | % 29
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 30
  r4 wbh8^\markup { \italic "rit." } r8 wbh8 r8 r4 | % 31
  wbh4->\!\mp r4 r2 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 7" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 7" number = "7" opus = "Shaker and Suspended cymbal. Keep the shaker small and quick: the accented notes come from a firmer push, and the rest are barely heard. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Play a steady backbeat, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Rock" 4 = 118 \mark \default mar8->^\markup { \tiny \bold "Shaker" }\mf mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 1
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 2
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 3
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 4
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 5
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 6
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 7
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 8
  \break
  \mark \default mar4->\mp mar8 mar8 mar8-> mar8 mar8 mar8 | % 9
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 10
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 11
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 12
  mar8->\< mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 13
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 14
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 15
  mar16->\! mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 16
  \break
  \mark \default mar4->\f mar8 mar8 mar8-> mar8 mar8 mar8 | % 17
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 18
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 19
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 20
  mar8->\< mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 21
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 22
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 23
  mar16->\! mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 24
  \break
  \mark \default cymc4->^\markup { \tiny \bold "Suspended cymbal" }\ff cymr4 cymr4 cymr4 | % 25
  cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 | % 26
  cymr4 cymr4 cymr4 cymr4 | % 27
  cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 | % 28
  cymr2->\> cymr2 | % 29
  cymr2 cymr2 | % 30
  cymr2^\markup { \italic "rit." } cymr2 | % 31
  cymc1:32->^\markup { \tiny \bold "Cr." }\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 8" number = "8" opus = "Triangle and Tambourine. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Hold the tambourine at an angle, strike it with your fingertips or the heel of your hand, and shake it for the long notes. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Moderato" 4 = 66 \mark \default tri4->^\markup { \tiny \bold "Triangle" }\p tri4 tri4 tri4 | % 1
  r4 tri4 r4 tri4 | % 2
  tri4-> tri4 tri4 tri4 | % 3
  tri4-> tri4 tri4 tri4 | % 4
  r4 tri4 r4 tri4 | % 5
  r4 tri4 r4 tri4 | % 6
  r4 tri4 r4 tri4 | % 7
  r4 tri4 r4 tri4 | % 8
  \break
  \mark \default tri4->\mp tri4 tri4 tri4 | % 9
  r4 tri4 r4 tri4 | % 10
  tri4-> tri4 tri4 tri4 | % 11
  tri4-> tri4 tri4 tri4 | % 12
  r4 tri4\< r4 tri4 | % 13
  r4 tri4 r4 tri4 | % 14
  r4 tri4 r4 tri4 | % 15
  r4 tri4\! r4 tri4 | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default tri4->\mf tri4 tri4 tri4 | % 17
  r4 tri4 r4 tri4 | % 18
  tri4-> tri4 tri4 tri4 | % 19
  tri4-> tri4 tri4 tri4 | % 20
  r4 tri4\< r4 tri4 | % 21
  r4 tri4 r4 tri4 | % 22
  r4 tri4 r4 tri4 | % 23
  r4 tri4\! r4 tri4 | % 24
  \break
  \mark \default tamb4->^\markup { \tiny \bold "Tambourine" }\f r4 r2 | % 25
  tamb4-> tamb4 tamb4 tamb4 | % 26
  tamb4-> tamb4 tamb4 tamb4 | % 27
  tamb4-> tamb4 tamb4 tamb4 | % 28
  tamb8->\> tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 | % 29
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 | % 30
  tamb8->^\markup { \italic "rit." } tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 | % 31
  tamb4:32->\!\mp r4 r2 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 9" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 9" number = "9" opus = "Triangle and Shaker. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Keep the shaker small and quick: the accented notes come from a firmer push, and the rest are barely heard. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 2/2 \tempo "Moderato" 4 = 84 \mark \default r2 tri2^\markup { \tiny \bold "Triangle" }\mp | % 1
  r2 tri2 | % 2
  r2 tri2 | % 3
  r2 tri2 | % 4
  tri2-> r2 | % 5
  r2 tri2 | % 6
  tri2-> r2 | % 7
  tri2-> tri2:32 | % 8
  \break
  \mark \default tri2-> tri2 | % 9
  r2 tri2 | % 10
  r2 tri2 | % 11
  r2 tri2 | % 12
  tri2->\< r2 | % 13
  r2 tri2 | % 14
  tri2-> r2 | % 15
  tri2->\! tri2:32 | % 16
  \break
  \mark \default tri2->\mf tri2 | % 17
  r2 tri2 | % 18
  r2 tri2 | % 19
  r2 tri2 | % 20
  tri2->\< r2 | % 21
  r2 tri2 | % 22
  tri2-> r2 | % 23
  tri2->\! tri2:32 | % 24
  \break
  \mark \default mar4->^\markup { \tiny \bold "Shaker" }\f r4 mar8 mar8 mar8 mar8 | % 25
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 26
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 27
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 28
  mar8->\> mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 29
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 30
  mar8->^\markup { \italic "rit." } mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 31
  mar4->\!\mp r4 r2 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 10" number = "10" opus = "Shaker. Keep the shaker small and quick: the accented notes come from a firmer push, and the rest are barely heard. Play a syncopated, offbeat pulse, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Allegro moderato" 4 = 106 \mark \default mar8->^\markup { \tiny \bold "Shaker" }\mf mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 1
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 2
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 3
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 4
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 5
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 6
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 7
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 8
  \break
  \mark \default mar4->\mp mar8 mar8 mar8-> mar8 mar8 mar8 | % 9
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 10
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 11
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 12
  mar8->\< mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 13
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 14
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 15
  mar16->\! mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 16
  \break
  \tempo "Più mosso" 4 = 114 \mark \default mar4->\mf mar8 mar8 mar8-> mar8 mar8 mar8 | % 17
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 18
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 19
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 20
  mar8->\< mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 21
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 22
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 23
  mar16->\! mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 24
  \break
  \mark \default mar4->\f mar8 mar8 mar8-> mar8 mar8 mar8 | % 25
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 26
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 27
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 28
  mar8->\> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 29
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 30
  mar8->^\markup { \italic "rit." } mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 31
  mar4->\!\mp r4 r2 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 11" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 11" number = "11" opus = "Triangle and Tambourine. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Hold the tambourine at an angle, strike it with your fingertips or the heel of your hand, and shake it for the long notes. Play a steady two-step pulse, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 2/2 \tempo "Moderato" 2 = 48 \mark \default tri2->^\markup { \tiny \bold "Triangle" }\f tri2 | % 1
  r2 tri2 | % 2
  tri2-> tri2 | % 3
  tri2-> tri2 | % 4
  r2 tri2 | % 5
  r2 tri2 | % 6
  r2 tri2 | % 7
  r2 tri2 | % 8
  \break
  \mark \default tamb4->^\markup { \tiny \bold "Tambourine" }\mp r4 r2 | % 9
  tamb2-> tamb2 | % 10
  tamb2-> tamb2 | % 11
  tamb2-> tamb2 | % 12
  tamb8->\< r8 r4 tamb8 r8 r4 | % 13
  tamb8-> r8 r4 tamb8 r8 r4 | % 14
  tamb8-> r8 r4 tamb8 r8 r4 | % 15
  tamb8->\! r8 r4 tamb8 r8 r4 | % 16
  \break
  \mark \default tri2->^\markup { \tiny \bold "Triangle" }\f tri2 | % 17
  r2 tri2 | % 18
  tri2-> tri2 | % 19
  tri2-> tri2 | % 20
  r2 tri2\< | % 21
  r2 tri2 | % 22
  r2 tri2 | % 23
  r2 tri2\! | % 24
  \break
  \mark \default tri2->\ff tri2 | % 25
  r2 tri2 | % 26
  tri2-> tri2 | % 27
  tri2-> tri2 | % 28
  r2 tri2\> | % 29
  r2 tri2 | % 30
  r2 tri2^\markup { \italic "rit." } | % 31
  tri1:32->\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 12" number = "12" opus = "Suspended cymbal and Triangle. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 2/2 \tempo "Andante" 4 = 58 \mark \default cymr1:32^\markup { \tiny \bold "Suspended cymbal" }\p | % 1
  cymr2 r2 | % 2
  cymr2 r2 | % 3
  r2 cymr2 | % 4
  cymr1:32 | % 5
  cymr2 r2 | % 6
  cymr2 r2 | % 7
  r2 cymr2 | % 8
  \break
  \mark \default tri2->^\markup { \tiny \bold "Triangle" }\mp tri2 | % 9
  r2 tri2 | % 10
  r2 tri2 | % 11
  r2 tri2 | % 12
  tri2->\< r2 | % 13
  r2 tri2 | % 14
  tri2-> r2 | % 15
  tri2->\! tri2:32 | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default wbh4->^\markup { \tiny \bold "Wood block" }\f r4 r4 wbh8 r8 | % 17
  r4 wbh8 r8 wbh8 r8 r4 | % 18
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 19
  r4 wbh8 r8 wbh8 r8 r4 | % 20
  r4 wbh8\< r8 wbh8 r8 r4 | % 21
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 22
  r4 wbh8 r8 wbh8 r8 r4 | % 23
  wbh8\! r8 r8 wbh8 r4 wbh8 r8 | % 24
  \break
  \mark \default cymc2->^\markup { \tiny \bold "Suspended cymbal" }\mf r2 | % 25
  cymr2 r2 | % 26
  cymr2 r2 | % 27
  r2 cymr2 | % 28
  cymr1:32\> | % 29
  cymr2 r2 | % 30
  cymr2^\markup { \italic "rit." } r2 | % 31
  cymc1:32->^\markup { \tiny \bold "Cr." }\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 13" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 13" number = "13" opus = "Triangle and Wood block. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Strike the wood block near the edge with a medium stick; play short, dry notes that never cover the melody. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Andante" 4 = 58 \mark \default tri4->^\markup { \tiny \bold "Triangle" }\p r4 r2 | % 1
  r4 tri4 r4 tri4 | % 2
  tri4-> r4 r2 | % 3
  tri4-> r4 r4 tri4:32 | % 4
  tri4-> tri4 tri4 tri4 | % 5
  r4 tri4 r4 tri4 | % 6
  tri4-> tri4 tri4 tri4 | % 7
  tri4-> tri4 tri4 tri4 | % 8
  \break
  \mark \default tri4->\mp r4 r2 | % 9
  r4 tri4 r4 tri4 | % 10
  tri4-> r4 r2 | % 11
  tri4-> r4 r4 tri4:32 | % 12
  tri4->\< tri4 tri4 tri4 | % 13
  r4 tri4 r4 tri4 | % 14
  tri4-> tri4 tri4 tri4 | % 15
  tri4->\! tri4 tri4 tri4 | % 16
  \break
  \mark \default wbh4->^\markup { \tiny \bold "Wood block" }\mf wbh8 r8 wbh8 r8 r4 | % 17
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 18
  r4 wbh8 r8 wbh8 r8 r4 | % 19
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 20
  wbh8\< r8 r8 wbh8 r4 wbh8 r8 | % 21
  r4 wbh8 r8 wbh8 r8 r4 | % 22
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 23
  r4 wbh8\! r8 wbh8 r8 r4 | % 24
  \break
  \mark \default tamb4->^\markup { \tiny \bold "Tambourine" }\f tamb4-> r4 tamb4-> | % 25
  r4 tamb4-> r4 tamb4-> | % 26
  r4 tamb4-> r4 tamb4-> | % 27
  tamb4 tamb4-> r4 tamb4-> | % 28
  tamb1:32\> | % 29
  tamb4-> tamb4 tamb4 tamb4 | % 30
  tamb4->^\markup { \italic "rit." } tamb4 tamb4 tamb4 | % 31
  tamb4:32->\!\mp r4 r2 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 14" number = "14" opus = "Shaker. Keep the shaker small and quick: the accented notes come from a firmer push, and the rest are barely heard. Play a steady backbeat, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Straight eighths" 4 = 124 \mark \default mar8->^\markup { \tiny \bold "Shaker" }\mf mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 1
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 2
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 3
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 4
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 5
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 6
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 7
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 8
  \break
  \mark \default mar4->\mp mar8 mar8 mar8-> mar8 mar8 mar8 | % 9
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 10
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 11
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 12
  mar8->\< mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 13
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 14
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 15
  mar16->\! mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 16
  \break
  \tempo "Più mosso" 4 = 133 \mark \default mar4->\f mar8 mar8 mar8-> mar8 mar8 mar8 | % 17
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 18
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 19
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 20
  mar8->\< mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 21
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 22
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 23
  mar16->\! mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 24
  \break
  \mark \default mar4->\ff mar8 mar8 mar8-> mar8 mar8 mar8 | % 25
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 26
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 27
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 28
  mar8->\> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 29
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 30
  mar8->^\markup { \italic "rit." } mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 31
  mar4->\!\mp r4 r2 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 15" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 15" number = "15" opus = "Triangle and Suspended cymbal. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Moderato" 4 = 86 \mark \default r4 tri4^\markup { \tiny \bold "Triangle" }\mp r4 tri4 | % 1
  r4 tri4 r4 tri4 | % 2
  r4 tri4 r4 tri4 | % 3
  r4 tri4 r4 tri4 | % 4
  tri4-> r4 r2 | % 5
  r4 tri4 r4 tri4 | % 6
  tri4-> r4 r2 | % 7
  tri4-> r4 r4 tri4:32 | % 8
  \break
  \mark \default tri4-> tri4 r4 tri4 | % 9
  r4 tri4 r4 tri4 | % 10
  r4 tri4 r4 tri4 | % 11
  r4 tri4 r4 tri4 | % 12
  tri4->\< r4 r2 | % 13
  r4 tri4 r4 tri4 | % 14
  tri4-> r4 r2 | % 15
  tri4->\! r4 r4 tri4:32 | % 16
  \break
  \mark \default tri4->\mf tri4 r4 tri4 | % 17
  r4 tri4 r4 tri4 | % 18
  r4 tri4 r4 tri4 | % 19
  r4 tri4 r4 tri4 | % 20
  tri4->\< r4 r2 | % 21
  r4 tri4 r4 tri4 | % 22
  tri4-> r4 r2 | % 23
  tri4->\! r4 r4 tri4:32 | % 24
  \break
  \mark \default cymc4->^\markup { \tiny \bold "Suspended cymbal" }\f r4 r2 | % 25
  cymr4 r4 r2 | % 26
  cymr4 r4 r2 | % 27
  r2 r4 cymr4 | % 28
  cymr1:32\> | % 29
  cymr4 r4 r2 | % 30
  cymr4^\markup { \italic "rit." } r4 r2 | % 31
  cymc1:32->^\markup { \tiny \bold "Cr." }\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 16" number = "16" opus = "Tambourine and Crash cymbals. Hold the tambourine at an angle, strike it with your fingertips or the heel of your hand, and shake it for the long notes. Hold the cymbals loosely, let them ring, and stop the sound on the rests; play the marked beats only. Play a steady two-step pulse, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 2/4 \tempo "Alla marcia" 4 = 106 \mark \default tamb4->^\markup { \tiny \bold "Tambourine" }\mf tamb4-> | % 1
  tamb4-> tamb4-> | % 2
  tamb4-> tamb4-> | % 3
  tamb4-> tamb4-> | % 4
  tamb2:32 | % 5
  tamb4-> tamb4 | % 6
  tamb4-> tamb4 | % 7
  tamb4-> tamb4 | % 8
  \break
  \mark \default tamb4->\f tamb4-> | % 9
  tamb4-> tamb4-> | % 10
  tamb4-> tamb4-> | % 11
  tamb4-> tamb4-> | % 12
  tamb2:32\< | % 13
  tamb4-> tamb4 | % 14
  tamb4-> tamb4 | % 15
  tamb4->\! tamb4 | % 16
  \break
  \tempo "Più mosso" 4 = 114 \mark \default tamb4-> tamb4-> | % 17
  tamb4-> tamb4-> | % 18
  tamb4-> tamb4-> | % 19
  tamb4-> tamb4-> | % 20
  tamb2:32\< | % 21
  tamb4-> tamb4 | % 22
  tamb4-> tamb4 | % 23
  tamb4->\! tamb4 | % 24
  \break
  \mark \default cymc4->^\markup { \tiny \bold "Crash cymbals" }\ff r4 | % 25
  cymc4 r4 | % 26
  cymc4 r4 | % 27
  cymc4 r4 | % 28
  cymc4->\> r4 | % 29
  cymc4 r4 | % 30
  cymc4^\markup { \italic "rit." } r4 | % 31
  cymc2->\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 17" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 17" number = "17" opus = "Wood block and Shaker. Strike the wood block near the edge with a medium stick; play short, dry notes that never cover the melody. Keep the shaker small and quick: the accented notes come from a firmer push, and the rest are barely heard. Play a syncopated, offbeat pulse, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Vivace" 4 = 110 \mark \default wbh8^\markup { \tiny \bold "Wood block" }\mf r8 r8 wbh8 r4 wbh8 r8 | % 1
  r4 wbh8 r8 wbh8 r8 r4 | % 2
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 3
  r4 wbh8 r8 wbh8 r8 r4 | % 4
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 5
  r4 wbh8 r8 wbh8 r8 r4 | % 6
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 7
  r4 wbh8 r8 wbh8 r8 r4 | % 8
  \break
  \mark \default mar4->^\markup { \tiny \bold "Shaker" }\mp mar8 mar8 mar8-> mar8 mar8 mar8 | % 9
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 10
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 11
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 12
  mar8->\< mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 13
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 14
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 15
  mar16->\! mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 16
  \break
  \mark \default wbh4->^\markup { \tiny \bold "Wood block" }\mf r8 wbh8 r4 wbh8 r8 | % 17
  r4 wbh8 r8 wbh8 r8 r4 | % 18
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 19
  r4 wbh8 r8 wbh8 r8 r4 | % 20
  wbh8\< r8 r8 wbh8 r4 wbh8 r8 | % 21
  r4 wbh8 r8 wbh8 r8 r4 | % 22
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 23
  r4 wbh8\! r8 wbh8 r8 r4 | % 24
  \break
  \mark \default wbh4->\f r8 wbh8 r4 wbh8 r8 | % 25
  r4 wbh8 r8 wbh8 r8 r4 | % 26
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 27
  r4 wbh8 r8 wbh8 r8 r4 | % 28
  wbh8\> r8 r8 wbh8 r4 wbh8 r8 | % 29
  r4 wbh8 r8 wbh8 r8 r4 | % 30
  wbh8^\markup { \italic "rit." } r8 r8 wbh8 r4 wbh8 r8 | % 31
  wbh4->\!\mp r4 r2 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 18" number = "18" opus = "Triangle. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 3/4 \tempo "Adagio" 4 = 72 \mark \default r4 tri4^\markup { \tiny \bold "Triangle" }\p tri4 | % 1
  r4 tri4 tri4 | % 2
  r4 tri4 tri4 | % 3
  r4 tri4 tri4 | % 4
  tri4-> r4 r4 | % 5
  r4 tri4 tri4 | % 6
  tri4-> r4 r4 | % 7
  tri4-> r4 tri4:32 | % 8
  \break
  \mark \default tri4->\mp tri4 tri4 | % 9
  r4 tri4 tri4 | % 10
  r4 tri4 tri4 | % 11
  r4 tri4 tri4 | % 12
  tri4->\< r4 r4 | % 13
  r4 tri4 tri4 | % 14
  tri4-> r4 r4 | % 15
  tri4->\! r4 tri4:32 | % 16
  \break
  \tempo "Più mosso" 4 = 77 \mark \default tri4->\mf tri4 tri4 | % 17
  r4 tri4 tri4 | % 18
  r4 tri4 tri4 | % 19
  r4 tri4 tri4 | % 20
  tri4->\< r4 r4 | % 21
  r4 tri4 tri4 | % 22
  tri4-> r4 r4 | % 23
  tri4->\! r4 tri4:32 | % 24
  \break
  \mark \default tri4->\f tri4 tri4 | % 25
  r4 tri4 tri4 | % 26
  r4 tri4 tri4 | % 27
  r4 tri4 tri4 | % 28
  tri4->\> r4 r4 | % 29
  r4 tri4 tri4 | % 30
  tri4->^\markup { \italic "rit." } r4 r4 | % 31
  tri2.:32->\!\mp | % 32
 \bar "|." } }
 } }

\bookpart { \paper { system-system-spacing = #'((basic-distance . 11.5) (minimum-distance . 8) (padding . 1.5) (stretchability . 1)) } \header { title = "No. 19" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 19" number = "19" opus = "Suspended cymbal and Tambourine. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Hold the tambourine at an angle, strike it with your fingertips or the heel of your hand, and shake it for the long notes. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Allegro" 4 = 80 \mark \default cymr1:32^\markup { \tiny \bold "Suspended cymbal" }\mp | % 1
  cymr4 r4 r2 | % 2
  cymr4 r4 r2 | % 3
  r2 r4 cymr4 | % 4
  cymr1:32 | % 5
  cymr4 r4 r2 | % 6
  cymr4 r4 r2 | % 7
  r2 r4 cymr4 | % 8
  \break
  \mark \default tamb4->^\markup { \tiny \bold "Tambourine" } tamb4-> r4 tamb4-> | % 9
  r4 tamb4-> r4 tamb4-> | % 10
  r4 tamb4-> r4 tamb4-> | % 11
  tamb4 tamb4-> r4 tamb4-> | % 12
  tamb1:32\< | % 13
  tamb4-> tamb4 tamb4 tamb4 | % 14
  tamb4-> tamb4 tamb4 tamb4 | % 15
  tamb4->\! tamb4 tamb4 tamb4 | % 16
  \break
  \mark \default wbh4->^\markup { \tiny \bold "Wood block" }\mf wbh8 r8 wbh8 r8 r4 | % 17
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 18
  r4 wbh8 r8 wbh8 r8 r4 | % 19
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 20
  wbh8\< r8 r8 wbh8 r4 wbh8 r8 | % 21
  r4 wbh8 r8 wbh8 r8 r4 | % 22
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 23
  r4 wbh8\! r8 wbh8 r8 r4 | % 24
  \break
  \mark \default cymc4->^\markup { \tiny \bold "Suspended cymbal" }\f r4 r2 | % 25
  cymr4 r4 r2 | % 26
  cymr4 r4 r2 | % 27
  r2 r4 cymr4 | % 28
  cymr1:32\> | % 29
  cymr4 r4 r2 | % 30
  cymr4^\markup { \italic "rit." } r4 r2 | % 31
  cymc1:32->^\markup { \tiny \bold "Cr." }\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 20" number = "20" opus = "Tambourine and Suspended cymbal. Hold the tambourine at an angle, strike it with your fingertips or the heel of your hand, and shake it for the long notes. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Play a gentle lilt on beats 2 and 3, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 3/4 \tempo "Tempo di valse" 4 = 108 \mark \default tamb2.:32^\markup { \tiny \bold "Tambourine" }\mp | % 1
  tamb4-> tamb4 tamb4 | % 2
  tamb4-> tamb4 tamb4 | % 3
  tamb4-> tamb4 tamb4 | % 4
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 | % 5
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 | % 6
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 | % 7
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 | % 8
  \break
  \mark \default cymc4->^\markup { \tiny \bold "Suspended cymbal" }\mf r4 cymr4 | % 9
  cymr2 cymr4 | % 10
  cymr2 cymr4 | % 11
  cymr2 cymr4 | % 12
  cymr4\< cymr4 cymr4 | % 13
  cymr4 cymr4 cymr4 | % 14
  cymr4 cymr4 cymr4 | % 15
  cymr4\! cymr4 cymr4 | % 16
  \break
  \tempo "Più mosso" 4 = 116 \mark \default tamb4->^\markup { \tiny \bold "Tambourine" }\f r4 r4 | % 17
  tamb4-> tamb4 tamb4 | % 18
  tamb4-> tamb4 tamb4 | % 19
  tamb4-> tamb4 tamb4 | % 20
  tamb8->\< tamb8 tamb8 tamb8 tamb8 tamb8 | % 21
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 | % 22
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 | % 23
  tamb8->\! tamb8 tamb8 tamb8 tamb8 tamb8 | % 24
  \break
  \mark \default tri4->^\markup { \tiny \bold "Triangle" }\mf tri4 tri4 | % 25
  r4 tri4 tri4 | % 26
  tri4-> tri4 tri4 | % 27
  tri4-> tri4 tri4 | % 28
  r4 tri4\> tri4 | % 29
  r4 tri4 tri4 | % 30
  r4 tri4^\markup { \italic "rit." } tri4 | % 31
  tri2.:32->\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 21" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 21" number = "21" opus = "Shaker. Keep the shaker small and quick: the accented notes come from a firmer push, and the rest are barely heard. Play a steady backbeat, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Driving rock" 4 = 112 \mark \default mar8->^\markup { \tiny \bold "Shaker" }\mf mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 1
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 2
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 3
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 4
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 5
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 6
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 7
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 8
  \break
  \mark \default mar4->\mp mar8 mar8 mar8-> mar8 mar8 mar8 | % 9
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 10
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 11
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 12
  mar8->\< mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 13
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 14
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 15
  mar16->\! mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 16
  \break
  \mark \default mar4->\f mar8 mar8 mar8-> mar8 mar8 mar8 | % 17
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 18
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 19
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 20
  mar8->\< mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 21
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 22
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 23
  mar16->\! mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 24
  \break
  \mark \default mar4->\ff mar8 mar8 mar8-> mar8 mar8 mar8 | % 25
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 26
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 27
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 28
  mar8->\> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 29
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 30
  mar8->^\markup { \italic "rit." } mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 31
  mar4->\!\mp r4 r2 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 22" number = "22" opus = "Triangle and Shaker. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Keep the shaker small and quick: the accented notes come from a firmer push, and the rest are barely heard. Play a gentle lilt on beats 2 and 3, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 3/4 \tempo "Adagio" 4 = 54 \mark \default tri4->^\markup { \tiny \bold "Triangle" }\pp r4 r4 | % 1
  r4 tri4 tri4 | % 2
  tri4-> r4 r4 | % 3
  tri4-> r4 tri4:32 | % 4
  tri4-> tri4 tri4 | % 5
  r4 tri4 tri4 | % 6
  tri4-> tri4 tri4 | % 7
  tri4-> tri4 tri4 | % 8
  \break
  \mark \default mar4->^\markup { \tiny \bold "Shaker" }\p mar8 mar8 mar8-> mar8 | % 9
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 10
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 11
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 | % 12
  mar8->\< mar8 mar8 mar8 mar8-> mar8 | % 13
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 14
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 15
  mar16->\! mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 | % 16
  \break
  \tempo "Più mosso" 4 = 58 \mark \default tri4->^\markup { \tiny \bold "Triangle" }\mp r4 r4 | % 17
  r4 tri4 tri4 | % 18
  tri4-> r4 r4 | % 19
  tri4-> r4 tri4:32 | % 20
  tri4->\< tri4 tri4 | % 21
  r4 tri4 tri4 | % 22
  tri4-> tri4 tri4 | % 23
  tri4->\! tri4 tri4 | % 24
  \break
  \mark \default tri4->\p r4 r4 | % 25
  r4 tri4 tri4 | % 26
  tri4-> r4 r4 | % 27
  tri4-> r4 tri4:32 | % 28
  tri4->\> tri4 tri4 | % 29
  r4 tri4 tri4 | % 30
  tri4->^\markup { \italic "rit." } tri4 tri4 | % 31
  tri2.:32->\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 23" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 23" number = "23" opus = "Suspended cymbal and Wood block. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Strike the wood block near the edge with a medium stick; play short, dry notes that never cover the melody. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 3/4 \tempo "Moderato" 4 = 66 \mark \default cymr2.:32^\markup { \tiny \bold "Suspended cymbal" }\p | % 1
  cymr4 r4 r4 | % 2
  cymr4 r4 r4 | % 3
  r2 cymr4 | % 4
  cymr2.:32 | % 5
  cymr4 r4 r4 | % 6
  cymr4 r4 r4 | % 7
  r2 cymr4 | % 8
  \break
  \mark \default wbh4->^\markup { \tiny \bold "Wood block" }\mp wbh4 wbh4 | % 9
  r4 wbh4 r4 | % 10
  wbh4 wbh4 wbh4 | % 11
  r4 wbh4 r4 | % 12
  wbh4\< wbh4 wbh4 | % 13
  r4 wbh4 r4 | % 14
  wbh4 wbh4 wbh4 | % 15
  r4 wbh4\! r4 | % 16
  \break
  \mark \default wbh4->\mf wbh4 wbh4 | % 17
  r4 wbh4 r4 | % 18
  wbh4 wbh4 wbh4 | % 19
  r4 wbh4 r4 | % 20
  wbh4\< wbh4 wbh4 | % 21
  r4 wbh4 r4 | % 22
  wbh4 wbh4 wbh4 | % 23
  r4 wbh4\! r4 | % 24
  \break
  \mark \default mar4->^\markup { \tiny \bold "Shaker" }\f mar8 mar8 mar8-> mar8 | % 25
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 26
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 27
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 | % 28
  mar8->\> mar8 mar8 mar8 mar8-> mar8 | % 29
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 30
  mar8->^\markup { \italic "rit." } mar8 mar8 mar8 mar8-> mar8 | % 31
  mar4->\!\mp r4 r4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 24" number = "24" opus = "Suspended cymbal and Wood block. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Strike the wood block near the edge with a medium stick; play short, dry notes that never cover the melody. Play a syncopated, offbeat pulse, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Allegretto" 4 = 96 \mark \default cymr1:32^\markup { \tiny \bold "Suspended cymbal" }\mf | % 1
  cymr4 r4 r2 | % 2
  cymr4 r4 r2 | % 3
  r2 r4 cymr4 | % 4
  cymr1:32 | % 5
  cymr4 r4 r2 | % 6
  cymr4 r4 r2 | % 7
  r2 r4 cymr4 | % 8
  \break
  \mark \default wbh4->^\markup { \tiny \bold "Wood block" }\mp r8 wbh8 r4 wbh8 r8 | % 9
  r4 wbh8 r8 wbh8 r8 r4 | % 10
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 11
  r4 wbh8 r8 wbh8 r8 r4 | % 12
  r4 wbh8\< r8 wbh8 r8 r4 | % 13
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 14
  r4 wbh8 r8 wbh8 r8 r4 | % 15
  wbh8\! r8 r8 wbh8 r4 wbh8 r8 | % 16
  \break
  \tempo "Più mosso" 4 = 103 \mark \default mar4->^\markup { \tiny \bold "Shaker" }\mf mar8 mar8 mar8-> mar8 mar8 mar8 | % 17
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 18
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 19
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 20
  mar8->\< mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 21
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 22
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 23
  mar16->\! mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 24
  \break
  \mark \default tri4->^\markup { \tiny \bold "Triangle" }\f tri4 r4 tri4 | % 25
  r4 tri4 r4 tri4 | % 26
  r4 tri4 r4 tri4 | % 27
  r4 tri4 r4 tri4 | % 28
  tri4->\> r4 r2 | % 29
  r4 tri4 r4 tri4 | % 30
  tri4->^\markup { \italic "rit." } r4 r2 | % 31
  tri1:32->\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 25" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 25" number = "25" opus = "Suspended cymbal and Tambourine. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Hold the tambourine at an angle, strike it with your fingertips or the heel of your hand, and shake it for the long notes. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 2/2 \tempo "Allegro" 4 = 82 \mark \default cymr1:32^\markup { \tiny \bold "Suspended cymbal" }\mp | % 1
  cymr2 r2 | % 2
  cymr2 r2 | % 3
  r2 cymr2 | % 4
  cymr1:32 | % 5
  cymr2 r2 | % 6
  cymr2 r2 | % 7
  r2 cymr2 | % 8
  \break
  \mark \default tamb4->^\markup { \tiny \bold "Tambourine" } r4 tamb2-> | % 9
  tamb2-> tamb2-> | % 10
  tamb2-> tamb2-> | % 11
  tamb2-> tamb2-> | % 12
  tamb1:32\< | % 13
  tamb2-> tamb2 | % 14
  tamb2-> tamb2 | % 15
  tamb2->\! tamb2 | % 16
  \break
  \mark \default mar4->^\markup { \tiny \bold "Shaker" }\mf r4 mar8 mar8 mar8 mar8 | % 17
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 18
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 19
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 20
  mar8->\< mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 21
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 22
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 23
  mar8->\! mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 24
  \break
  \mark \default tamb4->^\markup { \tiny \bold "Tambourine" }\f r4 tamb2-> | % 25
  tamb2-> tamb2-> | % 26
  tamb2-> tamb2-> | % 27
  tamb2-> tamb2-> | % 28
  tamb1:32\> | % 29
  tamb2-> tamb2 | % 30
  tamb2->^\markup { \italic "rit." } tamb2 | % 31
  tamb4:32->\!\mp r4 r2 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 26" number = "26" opus = "Ride cymbal. Play the swing ride pattern: a quarter on 1, then 2 and the 'and' of 2 together, a quarter on 3, then 4 and the 'and' of 4; the pairs are swung (long-short), and the crash marked Cr. replaces the ride on the downbeat. Play a light, rolling pulse (swing the eighth notes), and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo \markup { \bold "Swing!" \concat { "(" \note {8} #UP \note {8} #UP " = " \note {4} #UP \raise #1 \tiny "3" \note {8} #UP ")" } } 4 = 110 \mark \default cymr4^\markup { \tiny \bold "Ride cymbal" }\mf cymr8 cymr8 cymr4 cymr8 cymr8 | % 1
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 2
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 3
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 4
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 5
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 6
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 7
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 8
  \break
  \mark \default cymc4->^\markup { \tiny \bold "Cr." }\mp cymr8 cymr8 cymr4 cymr8 cymr8 | % 9
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 10
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 11
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 12
  cymr4\< cymr8 cymr8 cymr4 cymr8 cymr8 | % 13
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 14
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 15
  cymr4\! cymr8 cymr8 cymr4 cymr8 cymr8 | % 16
  \break
  \tempo "Più mosso" 4 = 118 \mark \default cymc4->^\markup { \tiny \bold "Cr." }\f cymr8 cymr8 cymr4 cymr8 cymr8 | % 17
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 18
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 19
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 20
  cymr4\< cymr8 cymr8 cymr4 cymr8 cymr8 | % 21
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 22
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 23
  cymr4\! cymr8 cymr8 cymr4 cymr8 cymr8 | % 24
  \break
  \mark \default cymc4->^\markup { \tiny \bold "Cr." }\mf cymr8 cymr8 cymr4 cymr8 cymr8 | % 25
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 26
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 27
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 28
  cymr4\> cymr8 cymr8 cymr4 cymr8 cymr8 | % 29
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 30
  cymr4^\markup { \italic "rit." } cymr8 cymr8 cymr4 cymr8 cymr8 | % 31
  cymc4->^\markup { \tiny \bold "Cr." }\!\mp r4 r2 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 27" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 27" number = "27" opus = "Tambourine and Triangle. Hold the tambourine at an angle, strike it with your fingertips or the heel of your hand, and shake it for the long notes. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Play a gentle lilt on beats 2 and 3, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 3/4 \tempo "Waltz" 4 = 110 \mark \default tamb8->^\markup { \tiny \bold "Tambourine" }\mp tamb8 tamb8 tamb8 tamb8 tamb8 | % 1
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 | % 2
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 | % 3
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 | % 4
  r4 tamb4-> r4 | % 5
  r4 tamb4-> r4 | % 6
  r4 tamb4-> r4 | % 7
  tamb4 tamb4-> r4 | % 8
  \break
  \mark \default tamb4->\mf tamb8 tamb8 tamb8 tamb8 | % 9
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 | % 10
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 | % 11
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 | % 12
  r4 tamb4->\< r4 | % 13
  r4 tamb4-> r4 | % 14
  r4 tamb4-> r4 | % 15
  tamb4\! tamb4-> r4 | % 16
  \break
  \mark \default tamb4->\f tamb8 tamb8 tamb8 tamb8 | % 17
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 | % 18
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 | % 19
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 | % 20
  r4 tamb4->\< r4 | % 21
  r4 tamb4-> r4 | % 22
  r4 tamb4-> r4 | % 23
  tamb4\! tamb4-> r4 | % 24
  \break
  \mark \default tri4->^\markup { \tiny \bold "Triangle" }\mf tri4 tri4 | % 25
  r4 tri4 tri4 | % 26
  r4 tri4 tri4 | % 27
  r4 tri4 tri4 | % 28
  tri4->\> r4 r4 | % 29
  r4 tri4 tri4 | % 30
  tri4->^\markup { \italic "rit." } r4 r4 | % 31
  tri2.:32->\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 28" number = "28" opus = "Triangle and Wood block. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Strike the wood block near the edge with a medium stick; play short, dry notes that never cover the melody. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Andante" 4 = 64 \mark \default tri4->^\markup { \tiny \bold "Triangle" }\p r4 r2 | % 1
  r4 tri4 r4 tri4 | % 2
  tri4-> r4 r2 | % 3
  tri4-> r4 r4 tri4:32 | % 4
  tri4-> tri4 tri4 tri4 | % 5
  r4 tri4 r4 tri4 | % 6
  tri4-> tri4 tri4 tri4 | % 7
  tri4-> tri4 tri4 tri4 | % 8
  \break
  \mark \default wbh4->^\markup { \tiny \bold "Wood block" }\mp wbh8 r8 wbh8 r8 r4 | % 9
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 10
  r4 wbh8 r8 wbh8 r8 r4 | % 11
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 12
  wbh8\< r8 r8 wbh8 r4 wbh8 r8 | % 13
  r4 wbh8 r8 wbh8 r8 r4 | % 14
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 15
  r4 wbh8\! r8 wbh8 r8 r4 | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default wbh4->\mf wbh8 r8 wbh8 r8 r4 | % 17
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 18
  r4 wbh8 r8 wbh8 r8 r4 | % 19
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 20
  wbh8\< r8 r8 wbh8 r4 wbh8 r8 | % 21
  r4 wbh8 r8 wbh8 r8 r4 | % 22
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 23
  r4 wbh8\! r8 wbh8 r8 r4 | % 24
  \break
  \mark \default cymc4->^\markup { \tiny \bold "Suspended cymbal" }\f r4 r2 | % 25
  cymr4 r4 r2 | % 26
  cymr4 r4 r2 | % 27
  r2 r4 cymr4 | % 28
  cymr1:32\> | % 29
  cymr4 r4 r2 | % 30
  cymr4^\markup { \italic "rit." } r4 r2 | % 31
  cymc1:32->^\markup { \tiny \bold "Cr." }\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 29" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 29" number = "29" opus = "Triangle and Wood block. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Strike the wood block near the edge with a medium stick; play short, dry notes that never cover the melody. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 2/2 \tempo "Allegretto" 4 = 98 \mark \default tri2->^\markup { \tiny \bold "Triangle" }\mp tri2 | % 1
  r2 tri2 | % 2
  tri2-> tri2 | % 3
  tri2-> tri2 | % 4
  r2 tri2 | % 5
  r2 tri2 | % 6
  r2 tri2 | % 7
  r2 tri2 | % 8
  \break
  \mark \default tri2-> tri2 | % 9
  r2 tri2 | % 10
  tri2-> tri2 | % 11
  tri2-> tri2 | % 12
  r2 tri2\< | % 13
  r2 tri2 | % 14
  r2 tri2 | % 15
  r2 tri2\! | % 16
  \break
  \mark \default tri2->\mf tri2 | % 17
  r2 tri2 | % 18
  tri2-> tri2 | % 19
  tri2-> tri2 | % 20
  r2 tri2\< | % 21
  r2 tri2 | % 22
  r2 tri2 | % 23
  r2 tri2\! | % 24
  \break
  \mark \default wbh4->^\markup { \tiny \bold "Wood block" }\f r4 r4 wbh8 r8 | % 25
  r4 wbh8 r8 wbh8 r8 r4 | % 26
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 27
  r4 wbh8 r8 wbh8 r8 r4 | % 28
  wbh8\> r8 r8 wbh8 r4 wbh8 r8 | % 29
  r4 wbh8 r8 wbh8 r8 r4 | % 30
  wbh8^\markup { \italic "rit." } r8 r8 wbh8 r4 wbh8 r8 | % 31
  wbh4->\!\mp r4 r2 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 30" number = "30" opus = "Suspended cymbal and Wood block. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Strike the wood block near the edge with a medium stick; play short, dry notes that never cover the melody. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Andante" 4 = 74 \mark \default cymr1:32^\markup { \tiny \bold "Suspended cymbal" }\p | % 1
  cymr4 r4 r2 | % 2
  cymr4 r4 r2 | % 3
  r2 r4 cymr4 | % 4
  cymr1:32 | % 5
  cymr4 r4 r2 | % 6
  cymr4 r4 r2 | % 7
  r2 r4 cymr4 | % 8
  \break
  \mark \default wbh4->^\markup { \tiny \bold "Wood block" }\mp r8 wbh8 r4 wbh8 r8 | % 9
  r4 wbh8 r8 wbh8 r8 r4 | % 10
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 11
  r4 wbh8 r8 wbh8 r8 r4 | % 12
  r4 wbh8\< r8 wbh8 r8 r4 | % 13
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 14
  r4 wbh8 r8 wbh8 r8 r4 | % 15
  wbh8\! r8 r8 wbh8 r4 wbh8 r8 | % 16
  \break
  \tempo "Più mosso" 4 = 79 \mark \default wbh4->\f r8 wbh8 r4 wbh8 r8 | % 17
  r4 wbh8 r8 wbh8 r8 r4 | % 18
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 19
  r4 wbh8 r8 wbh8 r8 r4 | % 20
  r4 wbh8\< r8 wbh8 r8 r4 | % 21
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 22
  r4 wbh8 r8 wbh8 r8 r4 | % 23
  wbh8\! r8 r8 wbh8 r4 wbh8 r8 | % 24
  \break
  \mark \default cymc4->^\markup { \tiny \bold "Suspended cymbal" }\mf r4 r2 | % 25
  cymr4 r4 r2 | % 26
  cymr4 r4 r2 | % 27
  r2 r4 cymr4 | % 28
  cymr1:32\> | % 29
  cymr4 r4 r2 | % 30
  cymr4^\markup { \italic "rit." } r4 r2 | % 31
  cymc1:32->^\markup { \tiny \bold "Cr." }\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 31" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 31" number = "31" opus = "Suspended cymbal and Shaker. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Keep the shaker small and quick: the accented notes come from a firmer push, and the rest are barely heard. Play a syncopated, offbeat pulse, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Allegro moderato" 4 = 100 \mark \default cymr1:32^\markup { \tiny \bold "Suspended cymbal" }\mf | % 1
  cymr4 r4 r2 | % 2
  cymr4 r4 r2 | % 3
  r2 r4 cymr4 | % 4
  cymr1:32 | % 5
  cymr4 r4 r2 | % 6
  cymr4 r4 r2 | % 7
  r2 r4 cymr4 | % 8
  \break
  \mark \default mar4->^\markup { \tiny \bold "Shaker" }\mp mar8 mar8 mar8-> mar8 mar8 mar8 | % 9
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 10
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 11
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 12
  mar8->\< mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 13
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 14
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 15
  mar16->\! mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 16
  \break
  \mark \default cymc4->^\markup { \tiny \bold "Suspended cymbal" }\mf r4 r2 | % 17
  cymr4 r4 r2 | % 18
  cymr4 r4 r2 | % 19
  r2 r4 cymr4 | % 20
  cymr1:32\< | % 21
  cymr4 r4 r2 | % 22
  cymr4 r4 r2 | % 23
  r2 r4 cymr4\! | % 24
  \break
  \mark \default wbh4->^\markup { \tiny \bold "Wood block" }\f wbh8 r8 wbh8 r8 r4 | % 25
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 26
  r4 wbh8 r8 wbh8 r8 r4 | % 27
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 28
  wbh8\> r8 r8 wbh8 r4 wbh8 r8 | % 29
  r4 wbh8 r8 wbh8 r8 r4 | % 30
  wbh8^\markup { \italic "rit." } r8 r8 wbh8 r4 wbh8 r8 | % 31
  wbh4->\!\mp r4 r2 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 32" number = "32" opus = "Tambourine and Suspended cymbal. Hold the tambourine at an angle, strike it with your fingertips or the heel of your hand, and shake it for the long notes. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Play a bouncy, dancing pulse, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 12/8 \tempo "Allegretto" 4. = 38 \mark \default tamb1.:32^\markup { \tiny \bold "Tambourine" }\mf | % 1
  tamb4.-> tamb4. tamb4. tamb4. | % 2
  tamb4.-> tamb4. tamb4. tamb4. | % 3
  tamb4.-> tamb4. tamb4. tamb4. | % 4
  tamb8-> r8 r8 tamb8 r8 r8 tamb8 r8 r8 tamb8 r8 r8 | % 5
  tamb8-> r8 r8 tamb8 r8 r8 tamb8 r8 r8 tamb8 r8 r8 | % 6
  tamb8-> r8 r8 tamb8 r8 r8 tamb8 r8 r8 tamb8 r8 r8 | % 7
  tamb8-> r8 r8 tamb8 r8 r8 tamb8 r8 r8 tamb8 r8 r8 | % 8
  \break
  \mark \default cymc4.->^\markup { \tiny \bold "Suspended cymbal" }\mp r4. r4. r4. | % 9
  cymr4. r4. r4. r4. | % 10
  cymr4. r4. r4. r4. | % 11
  r4. r4. r4. cymr4. | % 12
  cymr1.:32\< | % 13
  cymr4. r4. r4. r4. | % 14
  cymr4. r4. r4. r4. | % 15
  r4. r4. r4. cymr4.\! | % 16
  \break
  \tempo "Più mosso" 4. = 41 \mark \default tamb4->^\markup { \tiny \bold "Tambourine" }\f r8 r4. r4. r4. | % 17
  tamb4.-> tamb4. tamb4. tamb4. | % 18
  tamb4.-> tamb4. tamb4. tamb4. | % 19
  tamb4.-> tamb4. tamb4. tamb4. | % 20
  tamb8->\< r8 r8 tamb8 r8 r8 tamb8 r8 r8 tamb8 r8 r8 | % 21
  tamb8-> r8 r8 tamb8 r8 r8 tamb8 r8 r8 tamb8 r8 r8 | % 22
  tamb8-> r8 r8 tamb8 r8 r8 tamb8 r8 r8 tamb8 r8 r8 | % 23
  tamb8->\! r8 r8 tamb8 r8 r8 tamb8 r8 r8 tamb8 r8 r8 | % 24
  \break
  \mark \default tamb4->\mf r8 r4. r4. r4. | % 25
  tamb4.-> tamb4. tamb4. tamb4. | % 26
  tamb4.-> tamb4. tamb4. tamb4. | % 27
  tamb4.-> tamb4. tamb4. tamb4. | % 28
  tamb8->\> r8 r8 tamb8 r8 r8 tamb8 r8 r8 tamb8 r8 r8 | % 29
  tamb8-> r8 r8 tamb8 r8 r8 tamb8 r8 r8 tamb8 r8 r8 | % 30
  tamb8->^\markup { \italic "rit." } r8 r8 tamb8 r8 r8 tamb8 r8 r8 tamb8 r8 r8 | % 31
  tamb4:32->\!\mp r8 r4. r4. r4. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 33" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 33" number = "33" opus = "Triangle and Tambourine. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Hold the tambourine at an angle, strike it with your fingertips or the heel of your hand, and shake it for the long notes. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Adagio" 4 = 64 \mark \default r4 tri4^\markup { \tiny \bold "Triangle" }\p r4 tri4 | % 1
  r4 tri4 r4 tri4 | % 2
  r4 tri4 r4 tri4 | % 3
  r4 tri4 r4 tri4 | % 4
  tri4-> r4 r2 | % 5
  r4 tri4 r4 tri4 | % 6
  tri4-> r4 r2 | % 7
  tri4-> r4 r4 tri4:32 | % 8
  \break
  \mark \default tri4->\mp tri4 r4 tri4 | % 9
  r4 tri4 r4 tri4 | % 10
  r4 tri4 r4 tri4 | % 11
  r4 tri4 r4 tri4 | % 12
  tri4->\< r4 r2 | % 13
  r4 tri4 r4 tri4 | % 14
  tri4-> r4 r2 | % 15
  tri4->\! r4 r4 tri4:32 | % 16
  \break
  \mark \default tamb4->^\markup { \tiny \bold "Tambourine" }\mf tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 | % 17
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 | % 18
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 | % 19
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 | % 20
  r4 tamb4->\< r4 tamb4-> | % 21
  r4 tamb4-> r4 tamb4-> | % 22
  r4 tamb4-> r4 tamb4-> | % 23
  tamb4\! tamb4-> r4 tamb4-> | % 24
  \break
  \mark \default tamb4->\f tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 | % 25
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 | % 26
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 | % 27
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 | % 28
  r4 tamb4->\> r4 tamb4-> | % 29
  r4 tamb4-> r4 tamb4-> | % 30
  r4 tamb4->^\markup { \italic "rit." } r4 tamb4-> | % 31
  tamb4:32->\!\mp r4 r2 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 34" number = "34" opus = "Shaker and Suspended cymbal. Keep the shaker small and quick: the accented notes come from a firmer push, and the rest are barely heard. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Play a gentle lilt on beats 2 and 3, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 3/4 \tempo "Moderato waltz" 4 = 124 \mark \default mar8->^\markup { \tiny \bold "Shaker" }\mp mar8 mar8 mar8 mar8-> mar8 | % 1
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 2
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 3
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 | % 4
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 5
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 6
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 7
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 | % 8
  \break
  \mark \default mar4->\mf mar8 mar8 mar8-> mar8 | % 9
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 10
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 11
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 | % 12
  mar8->\< mar8 mar8 mar8 mar8-> mar8 | % 13
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 14
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 15
  mar16->\! mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 | % 16
  \break
  \tempo "Più mosso" 4 = 133 \mark \default mar4->\f mar8 mar8 mar8-> mar8 | % 17
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 18
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 19
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 | % 20
  mar8->\< mar8 mar8 mar8 mar8-> mar8 | % 21
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 22
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 23
  mar16->\! mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 | % 24
  \break
  \mark \default cymc4->^\markup { \tiny \bold "Suspended cymbal" }\mf r4 r4 | % 25
  cymr4 r4 r4 | % 26
  cymr4 r4 r4 | % 27
  r2 cymr4 | % 28
  cymr2.:32\> | % 29
  cymr4 r4 r4 | % 30
  cymr4^\markup { \italic "rit." } r4 r4 | % 31
  cymc2.:32->^\markup { \tiny \bold "Cr." }\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 35" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 35" number = "35" opus = "Triangle and Suspended cymbal. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Allegretto" 4 = 86 \mark \default tri4->^\markup { \tiny \bold "Triangle" }\mp tri4 tri4 tri4 | % 1
  r4 tri4 r4 tri4 | % 2
  tri4-> tri4 tri4 tri4 | % 3
  tri4-> tri4 tri4 tri4 | % 4
  r4 tri4 r4 tri4 | % 5
  r4 tri4 r4 tri4 | % 6
  r4 tri4 r4 tri4 | % 7
  r4 tri4 r4 tri4 | % 8
  \break
  \mark \default tri4-> tri4 tri4 tri4 | % 9
  r4 tri4 r4 tri4 | % 10
  tri4-> tri4 tri4 tri4 | % 11
  tri4-> tri4 tri4 tri4 | % 12
  r4 tri4\< r4 tri4 | % 13
  r4 tri4 r4 tri4 | % 14
  r4 tri4 r4 tri4 | % 15
  r4 tri4\! r4 tri4 | % 16
  \break
  \mark \default tri4->\mf tri4 tri4 tri4 | % 17
  r4 tri4 r4 tri4 | % 18
  tri4-> tri4 tri4 tri4 | % 19
  tri4-> tri4 tri4 tri4 | % 20
  r4 tri4\< r4 tri4 | % 21
  r4 tri4 r4 tri4 | % 22
  r4 tri4 r4 tri4 | % 23
  r4 tri4\! r4 tri4 | % 24
  \break
  \mark \default cymc4->^\markup { \tiny \bold "Suspended cymbal" }\f r4 r2 | % 25
  cymr4 r4 r2 | % 26
  cymr4 r4 r2 | % 27
  r2 r4 cymr4 | % 28
  cymr1:32\> | % 29
  cymr4 r4 r2 | % 30
  cymr4^\markup { \italic "rit." } r4 r2 | % 31
  cymc1:32->^\markup { \tiny \bold "Cr." }\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 36" number = "36" opus = "Suspended cymbal and Tambourine. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Hold the tambourine at an angle, strike it with your fingertips or the heel of your hand, and shake it for the long notes. Play a steady two-step pulse, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 2/2 \tempo "Maestoso" 2 = 46 \mark \default cymr1:32^\markup { \tiny \bold "Suspended cymbal" }\f | % 1
  cymr2 r2 | % 2
  cymr2 r2 | % 3
  r2 cymr2 | % 4
  cymr1:32 | % 5
  cymr2 r2 | % 6
  cymr2 r2 | % 7
  r2 cymr2 | % 8
  \break
  \mark \default tamb4->^\markup { \tiny \bold "Tambourine" }\mp r4 tamb8 r8 r4 | % 9
  tamb8-> r8 r4 tamb8 r8 r4 | % 10
  tamb8-> r8 r4 tamb8 r8 r4 | % 11
  tamb8-> r8 r4 tamb8 r8 r4 | % 12
  tamb2->\< tamb2-> | % 13
  tamb2-> tamb2-> | % 14
  tamb2-> tamb2-> | % 15
  tamb2->\! tamb2-> | % 16
  \break
  \tempo "Più mosso" 2 = 49 \mark \default wbh4->^\markup { \tiny \bold "Wood block" }\f r4 r4 wbh8 r8 | % 17
  r4 wbh8 r8 wbh8 r8 r4 | % 18
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 19
  r4 wbh8 r8 wbh8 r8 r4 | % 20
  r4 wbh8\< r8 wbh8 r8 r4 | % 21
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 22
  r4 wbh8 r8 wbh8 r8 r4 | % 23
  wbh8\! r8 r8 wbh8 r4 wbh8 r8 | % 24
  \break
  \mark \default cymc2->^\markup { \tiny \bold "Suspended cymbal" }\ff cymr2 | % 25
  cymr2 cymr2 | % 26
  cymr2 cymr2 | % 27
  cymr2 cymr2 | % 28
  cymr2\> cymr2 | % 29
  cymr2 cymr2 | % 30
  cymr2^\markup { \italic "rit." } cymr2 | % 31
  cymc1:32->^\markup { \tiny \bold "Cr." }\!\mp | % 32
 \bar "|." } }
 } }

\bookpart { \paper { system-system-spacing = #'((basic-distance . 11.5) (minimum-distance . 8) (padding . 1.5) (stretchability . 1)) } \header { title = "No. 37" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 37" number = "37" opus = "Suspended cymbal and Triangle. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 2/2 \tempo "Adagio" 4 = 70 \mark \default cymr1:32^\markup { \tiny \bold "Suspended cymbal" }\p | % 1
  cymr2 r2 | % 2
  cymr2 r2 | % 3
  r2 cymr2 | % 4
  cymr1:32 | % 5
  cymr2 r2 | % 6
  cymr2 r2 | % 7
  r2 cymr2 | % 8
  \break
  \mark \default tri2->^\markup { \tiny \bold "Triangle" }\mp r2 | % 9
  r2 tri2 | % 10
  tri2-> r2 | % 11
  tri2-> tri2:32 | % 12
  tri2->\< tri2 | % 13
  r2 tri2 | % 14
  tri2-> tri2 | % 15
  tri2->\! tri2 | % 16
  \break
  \mark \default mar4->^\markup { \tiny \bold "Shaker" }\f r4 mar8 mar8 mar8 mar8 | % 17
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 18
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 19
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 20
  mar8->\< mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 21
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 22
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 23
  mar8->\! mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 24
  \break
  \mark \default cymc2->^\markup { \tiny \bold "Suspended cymbal" }\mf r2 | % 25
  cymr2 r2 | % 26
  cymr2 r2 | % 27
  r2 cymr2 | % 28
  cymr1:32\> | % 29
  cymr2 r2 | % 30
  cymr2^\markup { \italic "rit." } r2 | % 31
  cymc1:32->^\markup { \tiny \bold "Cr." }\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 38" number = "38" opus = "Suspended cymbal and Tambourine. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Hold the tambourine at an angle, strike it with your fingertips or the heel of your hand, and shake it for the long notes. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 3,2 5/4 \tempo "Moderato" 4 = 56 \mark \default cymr1:32^\markup { \tiny \bold "Suspended cymbal" }\p cymr4:32^\markup { \tiny \bold "Suspended cymbal" } | % 1
  cymr2. r4 r4 | % 2
  cymr2. r4 r4 | % 3
  r2 r4 cymr2 | % 4
  cymr1:32 cymr4:32 | % 5
  cymr2. r4 r4 | % 6
  cymr2. r4 r4 | % 7
  r2 r4 cymr2 | % 8
  \break
  \mark \default tamb4->^\markup { \tiny \bold "Tambourine" }\mp r4 r2 r4 | % 9
  tamb2.-> tamb2 | % 10
  tamb2.-> tamb2 | % 11
  tamb2.-> tamb2 | % 12
  tamb8->\< r8 r4 r4 tamb8 r8 r4 | % 13
  tamb8-> r8 r4 r4 tamb8 r8 r4 | % 14
  tamb8-> r8 r4 r4 tamb8 r8 r4 | % 15
  tamb8->\! r8 r4 r4 tamb8 r8 r4 | % 16
  \break
  \tempo "Più mosso" 4 = 60 \mark \default mar4->^\markup { \tiny \bold "Shaker" }\mf r4 r4 mar8 mar8 mar8 mar8 | % 17
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 18
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 19
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 20
  mar8->\< mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 21
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 22
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 23
  mar8->\! mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 24
  \break
  \mark \default tri2.->^\markup { \tiny \bold "Triangle" }\f tri2 | % 25
  r2 r4 tri2 | % 26
  tri2.-> tri2 | % 27
  tri2.-> tri2 | % 28
  r2 r4 tri2\> | % 29
  r2 r4 tri2 | % 30
  r2 r4 tri2^\markup { \italic "rit." } | % 31
  tri1:32->\!\mp tri4:32 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 39" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 39" number = "39" opus = "Suspended cymbal and Wood block. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Strike the wood block near the edge with a medium stick; play short, dry notes that never cover the melody. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Moderato" 4 = 94 \mark \default cymr1:32^\markup { \tiny \bold "Suspended cymbal" }\mp | % 1
  cymr4 r4 r2 | % 2
  cymr4 r4 r2 | % 3
  r2 r4 cymr4 | % 4
  cymr1:32 | % 5
  cymr4 r4 r2 | % 6
  cymr4 r4 r2 | % 7
  r2 r4 cymr4 | % 8
  \break
  \mark \default wbh4->^\markup { \tiny \bold "Wood block" } r8 wbh8 r4 wbh8 r8 | % 9
  r4 wbh8 r8 wbh8 r8 r4 | % 10
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 11
  r4 wbh8 r8 wbh8 r8 r4 | % 12
  r4 wbh8\< r8 wbh8 r8 r4 | % 13
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 14
  r4 wbh8 r8 wbh8 r8 r4 | % 15
  wbh8\! r8 r8 wbh8 r4 wbh8 r8 | % 16
  \break
  \mark \default mar4->^\markup { \tiny \bold "Shaker" }\mf mar8 mar8 mar8-> mar8 mar8 mar8 | % 17
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 18
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 19
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 20
  mar8->\< mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 21
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 22
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 23
  mar16->\! mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 24
  \break
  \mark \default cymc4->^\markup { \tiny \bold "Suspended cymbal" }\f r4 r2 | % 25
  cymr4 r4 r2 | % 26
  cymr4 r4 r2 | % 27
  r2 r4 cymr4 | % 28
  cymr1:32\> | % 29
  cymr4 r4 r2 | % 30
  cymr4^\markup { \italic "rit." } r4 r2 | % 31
  cymc1:32->^\markup { \tiny \bold "Cr." }\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 40" number = "40" opus = "Triangle and Tambourine. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Hold the tambourine at an angle, strike it with your fingertips or the heel of your hand, and shake it for the long notes. Play a gentle lilt on beats 2 and 3, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 3/4 \tempo "Adagio" 4 = 56 \mark \default tri4->^\markup { \tiny \bold "Triangle" }\pp r4 r4 | % 1
  r4 tri4 tri4 | % 2
  tri4-> r4 r4 | % 3
  tri4-> r4 tri4:32 | % 4
  tri4-> tri4 tri4 | % 5
  r4 tri4 tri4 | % 6
  tri4-> tri4 tri4 | % 7
  tri4-> tri4 tri4 | % 8
  \break
  \mark \default tamb4->^\markup { \tiny \bold "Tambourine" }\p tamb4-> r4 | % 9
  r4 tamb4-> r4 | % 10
  r4 tamb4-> r4 | % 11
  tamb4 tamb4-> r4 | % 12
  tamb2.:32\< | % 13
  tamb4-> tamb4 tamb4 | % 14
  tamb4-> tamb4 tamb4 | % 15
  tamb4->\! tamb4 tamb4 | % 16
  \break
  \tempo "Più mosso" 4 = 60 \mark \default tri4->^\markup { \tiny \bold "Triangle" }\mp r4 r4 | % 17
  r4 tri4 tri4 | % 18
  tri4-> r4 r4 | % 19
  tri4-> r4 tri4:32 | % 20
  tri4->\< tri4 tri4 | % 21
  r4 tri4 tri4 | % 22
  tri4-> tri4 tri4 | % 23
  tri4->\! tri4 tri4 | % 24
  \break
  \mark \default tri4->\p r4 r4 | % 25
  r4 tri4 tri4 | % 26
  tri4-> r4 r4 | % 27
  tri4-> r4 tri4:32 | % 28
  tri4->\> tri4 tri4 | % 29
  r4 tri4 tri4 | % 30
  tri4->^\markup { \italic "rit." } tri4 tri4 | % 31
  tri2.:32->\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 41" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 41" number = "41" opus = "Shaker and Triangle. Keep the shaker small and quick: the accented notes come from a firmer push, and the rest are barely heard. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Play a gentle lilt on beats 2 and 3, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 3/4 \tempo "Tempo di valse" 4 = 112 \mark \default mar8->^\markup { \tiny \bold "Shaker" }\mp mar8 mar8 mar8 mar8-> mar8 | % 1
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 2
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 3
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 | % 4
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 5
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 6
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 7
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 | % 8
  \break
  \mark \default tri4->^\markup { \tiny \bold "Triangle" }\mf tri4 tri4 | % 9
  r4 tri4 tri4 | % 10
  tri4-> tri4 tri4 | % 11
  tri4-> tri4 tri4 | % 12
  r4 tri4\< tri4 | % 13
  r4 tri4 tri4 | % 14
  r4 tri4 tri4 | % 15
  r4 tri4\! tri4 | % 16
  \break
  \mark \default tamb4->^\markup { \tiny \bold "Tambourine" }\f r4 r4 | % 17
  tamb4-> tamb4 tamb4 | % 18
  tamb4-> tamb4 tamb4 | % 19
  tamb4-> tamb4 tamb4 | % 20
  tamb8->\< tamb8 tamb8 tamb8 tamb8 tamb8 | % 21
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 | % 22
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 | % 23
  tamb8->\! tamb8 tamb8 tamb8 tamb8 tamb8 | % 24
  \break
  \mark \default cymc4->^\markup { \tiny \bold "Suspended cymbal" }\mf r4 r4 | % 25
  cymr4 r4 r4 | % 26
  cymr4 r4 r4 | % 27
  r2 cymr4 | % 28
  cymr2.:32\> | % 29
  cymr4 r4 r4 | % 30
  cymr4^\markup { \italic "rit." } r4 r4 | % 31
  cymc2.:32->^\markup { \tiny \bold "Cr." }\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 42" number = "42" opus = "Wood block and Shaker. Strike the wood block near the edge with a medium stick; play short, dry notes that never cover the melody. Keep the shaker small and quick: the accented notes come from a firmer push, and the rest are barely heard. Play a gentle lilt on beats 2 and 3, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Allegretto" 4 = 100 \mark \default wbh8^\markup { \tiny \bold "Wood block" }\mf r8 r8 wbh8 r4 wbh8 r8 | % 1
  r4 wbh8 r8 wbh8 r8 r4 | % 2
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 3
  r4 wbh8 r8 wbh8 r8 r4 | % 4
  r4 wbh8 r8 wbh8 r8 r4 | % 5
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 6
  r4 wbh8 r8 wbh8 r8 r4 | % 7
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 100 \mark \default mar4->^\markup { \tiny \bold "Shaker" }\mp mar8 mar8 mar8-> mar8 | % 9
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 10
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 11
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 | % 12
  mar8->\< mar8 mar8 mar8 mar8-> mar8 | % 13
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 14
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 15
  mar16->\! mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 108 \mark \default wbh4->^\markup { \tiny \bold "Wood block" }\mf r8 wbh8 r4 wbh8 r8 | % 17
  r4 wbh8 r8 wbh8 r8 r4 | % 18
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 19
  r4 wbh8 r8 wbh8 r8 r4 | % 20
  r4 wbh8\< r8 wbh8 r8 r4 | % 21
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 22
  r4 wbh8 r8 wbh8 r8 r4 | % 23
  wbh8\! r8 r8 wbh8 r4 wbh8 r8 | % 24
  \break
  \mark \default tri4->^\markup { \tiny \bold "Triangle" }\f tri4 r4 tri4 | % 25
  r4 tri4 r4 tri4 | % 26
  r4 tri4 r4 tri4 | % 27
  r4 tri4 r4 tri4 | % 28
  tri4->\> r4 r2 | % 29
  r4 tri4 r4 tri4 | % 30
  tri4->^\markup { \italic "rit." } r4 r2 | % 31
  tri1:32->\!\mp | % 32
 \bar "|." } }
 } }

\bookpart { \paper { system-system-spacing = #'((basic-distance . 11.5) (minimum-distance . 8) (padding . 1.5) (stretchability . 1)) } \header { title = "No. 43" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 43" number = "43" opus = "Suspended cymbal and Tambourine. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Hold the tambourine at an angle, strike it with your fingertips or the heel of your hand, and shake it for the long notes. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 3/4 \tempo "Andante" 4 = 74 \mark \default cymr2.:32^\markup { \tiny \bold "Suspended cymbal" }\p | % 1
  cymr4 r4 r4 | % 2
  cymr4 r4 r4 | % 3
  r2 cymr4 | % 4
  cymr2.:32 | % 5
  cymr4 r4 r4 | % 6
  cymr4 r4 r4 | % 7
  r2 cymr4 | % 8
  \break
  \mark \default tamb4->^\markup { \tiny \bold "Tambourine" }\mp tamb4-> r4 | % 9
  r4 tamb4-> r4 | % 10
  r4 tamb4-> r4 | % 11
  tamb4 tamb4-> r4 | % 12
  tamb2.:32\< | % 13
  tamb4-> tamb4 tamb4 | % 14
  tamb4-> tamb4 tamb4 | % 15
  tamb4->\! tamb4 tamb4 | % 16
  \break
  \mark \default mar4->^\markup { \tiny \bold "Shaker" }\mf mar8 mar8 mar8-> mar8 | % 17
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 18
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 19
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 | % 20
  mar8->\< mar8 mar8 mar8 mar8-> mar8 | % 21
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 22
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 23
  mar16->\! mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 | % 24
  \break
  \mark \default wbh4->^\markup { \tiny \bold "Wood block" }\f wbh4 r4 | % 25
  wbh4 wbh4 wbh4 | % 26
  r4 wbh4 r4 | % 27
  wbh4 wbh4 wbh4 | % 28
  wbh4\> wbh4 wbh4 | % 29
  r4 wbh4 r4 | % 30
  wbh4^\markup { \italic "rit." } wbh4 wbh4 | % 31
  wbh4->\!\mp r4 r4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 44" number = "44" opus = "Suspended cymbal and Wood block. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Strike the wood block near the edge with a medium stick; play short, dry notes that never cover the melody. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 3,2 5/4 \tempo "Moderato" 4 = 64 \mark \default cymr1:32^\markup { \tiny \bold "Suspended cymbal" }\p cymr4:32^\markup { \tiny \bold "Suspended cymbal" } | % 1
  cymr2. r4 r4 | % 2
  cymr2. r4 r4 | % 3
  r2 r4 cymr2 | % 4
  cymr1:32 cymr4:32 | % 5
  cymr2. r4 r4 | % 6
  cymr2. r4 r4 | % 7
  r2 r4 cymr2 | % 8
  \break
  \mark \default wbh4->^\markup { \tiny \bold "Wood block" }\mp r4 r2 r4 | % 9
  r4 wbh4 r2 r4 | % 10
  wbh4 wbh4 r2 r4 | % 11
  r4 wbh4 r2 r4 | % 12
  wbh4\< wbh4 r2 r4 | % 13
  r4 wbh4 r2 r4 | % 14
  wbh4 wbh4 r2 r4 | % 15
  r4 wbh4\! r2 r4 | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default wbh4->\f r4 r2 r4 | % 17
  r4 wbh4 r2 r4 | % 18
  wbh4 wbh4 r2 r4 | % 19
  r4 wbh4 r2 r4 | % 20
  wbh4\< wbh4 r2 r4 | % 21
  r4 wbh4 r2 r4 | % 22
  wbh4 wbh4 r2 r4 | % 23
  r4 wbh4\! r2 r4 | % 24
  \break
  \mark \default cymc2.->^\markup { \tiny \bold "Suspended cymbal" }\mf r4 r4 | % 25
  cymr2. r4 r4 | % 26
  cymr2. r4 r4 | % 27
  r2 r4 cymr2 | % 28
  cymr1:32\> cymr4:32 | % 29
  cymr2. r4 r4 | % 30
  cymr2.^\markup { \italic "rit." } r4 r4 | % 31
  cymc1:32->^\markup { \tiny \bold "Cr." }\!\mp cymc4:32^\markup { \tiny \bold "Cr." } | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 45" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 45" number = "45" opus = "Triangle and Wood block. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Strike the wood block near the edge with a medium stick; play short, dry notes that never cover the melody. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 2/2 \tempo "Moderato" 4 = 80 \mark \default r2 tri2^\markup { \tiny \bold "Triangle" }\mp | % 1
  r2 tri2 | % 2
  r2 tri2 | % 3
  r2 tri2 | % 4
  tri2-> r2 | % 5
  r2 tri2 | % 6
  tri2-> r2 | % 7
  tri2-> tri2:32 | % 8
  \break
  \mark \default tri2-> tri2 | % 9
  r2 tri2 | % 10
  r2 tri2 | % 11
  r2 tri2 | % 12
  tri2->\< r2 | % 13
  r2 tri2 | % 14
  tri2-> r2 | % 15
  tri2->\! tri2:32 | % 16
  \break
  \mark \default tri2->\mf tri2 | % 17
  r2 tri2 | % 18
  r2 tri2 | % 19
  r2 tri2 | % 20
  tri2->\< r2 | % 21
  r2 tri2 | % 22
  tri2-> r2 | % 23
  tri2->\! tri2:32 | % 24
  \break
  \mark \default wbh4->^\markup { \tiny \bold "Wood block" }\f r4 r4 wbh8 r8 | % 25
  r4 wbh8 r8 wbh8 r8 r4 | % 26
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 27
  r4 wbh8 r8 wbh8 r8 r4 | % 28
  r4 wbh8\> r8 wbh8 r8 r4 | % 29
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 30
  r4 wbh8^\markup { \italic "rit." } r8 wbh8 r8 r4 | % 31
  wbh4->\!\mp r4 r2 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 46" number = "46" opus = "Suspended cymbal. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Play a steady backbeat, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Rock" 4 = 118 \mark \default cymr4^\markup { \tiny \bold "Suspended cymbal" }\mf cymr4 cymr4 cymr4 | % 1
  cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 | % 2
  cymr4 cymr4 cymr4 cymr4 | % 3
  cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 | % 4
  cymr2-> cymr2 | % 5
  cymr2 cymr2 | % 6
  cymr2 cymr2 | % 7
  cymr2 cymr2 | % 8
  \break
  \mark \default cymc4->^\markup { \tiny \bold "Cr." }\mp cymr4 cymr4 cymr4 | % 9
  cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 | % 10
  cymr4 cymr4 cymr4 cymr4 | % 11
  cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 | % 12
  cymr2->\< cymr2 | % 13
  cymr2 cymr2 | % 14
  cymr2 cymr2 | % 15
  cymr2\! cymr2 | % 16
  \break
  \tempo "Più mosso" 4 = 127 \mark \default cymc4->^\markup { \tiny \bold "Cr." }\f cymr4 cymr4 cymr4 | % 17
  cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 | % 18
  cymr4 cymr4 cymr4 cymr4 | % 19
  cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 | % 20
  cymr2->\< cymr2 | % 21
  cymr2 cymr2 | % 22
  cymr2 cymr2 | % 23
  cymr2\! cymr2 | % 24
  \break
  \mark \default cymc4->^\markup { \tiny \bold "Cr." }\ff cymr4 cymr4 cymr4 | % 25
  cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 | % 26
  cymr4 cymr4 cymr4 cymr4 | % 27
  cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 | % 28
  cymr2->\> cymr2 | % 29
  cymr2 cymr2 | % 30
  cymr2^\markup { \italic "rit." } cymr2 | % 31
  cymc1:32->^\markup { \tiny \bold "Cr." }\!\mp | % 32
 \bar "|." } }
 } }

\bookpart { \paper { system-system-spacing = #'((basic-distance . 11.5) (minimum-distance . 8) (padding . 1.5) (stretchability . 1)) } \header { title = "No. 47" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 47" number = "47" opus = "Suspended cymbal and Shaker. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Keep the shaker small and quick: the accented notes come from a firmer push, and the rest are barely heard. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 12/8 \tempo "Andante" 4. = 36 \mark \default cymr1.:32^\markup { \tiny \bold "Suspended cymbal" }\pp | % 1
  cymr4. r4. r4. r4. | % 2
  cymr4. r4. r4. r4. | % 3
  r4. r4. r4. cymr4. | % 4
  cymr1.:32 | % 5
  cymr4. r4. r4. r4. | % 6
  cymr4. r4. r4. r4. | % 7
  r4. r4. r4. cymr4. | % 8
  \break
  \mark \default cymc4.->^\markup { \tiny \bold "Cr." }\p r4. r4. r4. | % 9
  cymr4. r4. r4. r4. | % 10
  cymr4. r4. r4. r4. | % 11
  r4. r4. r4. cymr4. | % 12
  cymr1.:32\< | % 13
  cymr4. r4. r4. r4. | % 14
  cymr4. r4. r4. r4. | % 15
  r4. r4. r4. cymr4.\! | % 16
  \break
  \mark \default mar4->^\markup { \tiny \bold "Shaker" }\mp r8 mar8 mar8 mar8 mar8-> mar8 mar8 mar8 mar8 mar8 | % 17
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8-> mar8 mar8 mar8 mar8 mar8 | % 18
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8-> mar8 mar8 mar8 mar8 mar8 | % 19
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8-> mar8 mar8 mar8 mar8 mar8 | % 20
  mar8->\< mar8 mar8 mar8 mar8 mar8 mar8-> mar8 mar8 mar8 mar8 mar8 | % 21
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8-> mar8 mar8 mar8 mar8 mar8 | % 22
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8-> mar8 mar8 mar8 mar8 mar8 | % 23
  mar8->\! mar8 mar8 mar8 mar8 mar8 mar8-> mar8 mar8 mar8 mar8 mar8 | % 24
  \break
  \mark \default cymc4.->^\markup { \tiny \bold "Suspended cymbal" }\p r4. r4. r4. | % 25
  cymr4. r4. r4. r4. | % 26
  cymr4. r4. r4. r4. | % 27
  r4. r4. r4. cymr4. | % 28
  cymr1.:32\> | % 29
  cymr4. r4. r4. r4. | % 30
  cymr4.^\markup { \italic "rit." } r4. r4. r4. | % 31
  cymc1.:32->^\markup { \tiny \bold "Cr." }\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 48" number = "48" opus = "Triangle and Suspended cymbal. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Adagio" 4 = 60 \mark \default r4 tri4^\markup { \tiny \bold "Triangle" }\p r4 tri4 | % 1
  r4 tri4 r4 tri4 | % 2
  r4 tri4 r4 tri4 | % 3
  r4 tri4 r4 tri4 | % 4
  tri4-> r4 r2 | % 5
  r4 tri4 r4 tri4 | % 6
  tri4-> r4 r2 | % 7
  tri4-> r4 r4 tri4:32 | % 8
  \break
  \mark \default tri4->\mp tri4 r4 tri4 | % 9
  r4 tri4 r4 tri4 | % 10
  r4 tri4 r4 tri4 | % 11
  r4 tri4 r4 tri4 | % 12
  tri4->\< r4 r2 | % 13
  r4 tri4 r4 tri4 | % 14
  tri4-> r4 r2 | % 15
  tri4->\! r4 r4 tri4:32 | % 16
  \break
  \tempo "Più mosso" 4 = 64 \mark \default tri4->\mf tri4 r4 tri4 | % 17
  r4 tri4 r4 tri4 | % 18
  r4 tri4 r4 tri4 | % 19
  r4 tri4 r4 tri4 | % 20
  tri4->\< r4 r2 | % 21
  r4 tri4 r4 tri4 | % 22
  tri4-> r4 r2 | % 23
  tri4->\! r4 r4 tri4:32 | % 24
  \break
  \mark \default cymc4->^\markup { \tiny \bold "Suspended cymbal" }\f r4 r2 | % 25
  cymr4 r4 r2 | % 26
  cymr4 r4 r2 | % 27
  r2 r4 cymr4 | % 28
  cymr1:32\> | % 29
  cymr4 r4 r2 | % 30
  cymr4^\markup { \italic "rit." } r4 r2 | % 31
  cymc1:32->^\markup { \tiny \bold "Cr." }\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 49" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 49" number = "49" opus = "Triangle and Shaker. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Keep the shaker small and quick: the accented notes come from a firmer push, and the rest are barely heard. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 2/2 \tempo "Allegro" 4 = 82 \mark \default tri2->^\markup { \tiny \bold "Triangle" }\mp r2 | % 1
  r2 tri2 | % 2
  tri2-> r2 | % 3
  tri2-> tri2:32 | % 4
  tri2-> tri2 | % 5
  r2 tri2 | % 6
  tri2-> tri2 | % 7
  tri2-> tri2 | % 8
  \break
  \mark \default tri2-> r2 | % 9
  r2 tri2 | % 10
  tri2-> r2 | % 11
  tri2-> tri2:32 | % 12
  tri2->\< tri2 | % 13
  r2 tri2 | % 14
  tri2-> tri2 | % 15
  tri2->\! tri2 | % 16
  \break
  \mark \default tri2->\mf r2 | % 17
  r2 tri2 | % 18
  tri2-> r2 | % 19
  tri2-> tri2:32 | % 20
  tri2->\< tri2 | % 21
  r2 tri2 | % 22
  tri2-> tri2 | % 23
  tri2->\! tri2 | % 24
  \break
  \mark \default mar4->^\markup { \tiny \bold "Shaker" }\f r4 mar8 mar8 mar8 mar8 | % 25
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 26
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 27
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 28
  mar8->\> mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 29
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 30
  mar8->^\markup { \italic "rit." } mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 31
  mar4->\!\mp r4 r2 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 50" number = "50" opus = "Triangle. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Play a bouncy, dancing pulse, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 6/8 \tempo "Allegretto" 4. = 74 \mark \default tri4.->^\markup { \tiny \bold "Triangle" }\mf tri4. | % 1
  r4. tri4. | % 2
  tri4.-> tri4. | % 3
  tri4.-> tri4. | % 4
  r4. tri4. | % 5
  r4. tri4. | % 6
  r4. tri4. | % 7
  r4. tri4. | % 8
  \break
  \mark \default tri4.->\mp tri4. | % 9
  r4. tri4. | % 10
  tri4.-> tri4. | % 11
  tri4.-> tri4. | % 12
  r4. tri4.\< | % 13
  r4. tri4. | % 14
  r4. tri4. | % 15
  r4. tri4.\! | % 16
  \break
  \tempo "Più mosso" 4. = 79 \mark \default tri4.->\f tri4. | % 17
  r4. tri4. | % 18
  tri4.-> tri4. | % 19
  tri4.-> tri4. | % 20
  r4. tri4.\< | % 21
  r4. tri4. | % 22
  r4. tri4. | % 23
  r4. tri4.\! | % 24
  \break
  \mark \default tri4.->\mf tri4. | % 25
  r4. tri4. | % 26
  tri4.-> tri4. | % 27
  tri4.-> tri4. | % 28
  r4. tri4.\> | % 29
  r4. tri4. | % 30
  r4. tri4.^\markup { \italic "rit." } | % 31
  tri2.:32->\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 51" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 51" number = "51" opus = "Triangle and Wood block. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Strike the wood block near the edge with a medium stick; play short, dry notes that never cover the melody. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Andante" 4 = 66 \mark \default r4 tri4^\markup { \tiny \bold "Triangle" }\p r4 tri4 | % 1
  r4 tri4 r4 tri4 | % 2
  r4 tri4 r4 tri4 | % 3
  r4 tri4 r4 tri4 | % 4
  tri4-> r4 r2 | % 5
  r4 tri4 r4 tri4 | % 6
  tri4-> r4 r2 | % 7
  tri4-> r4 r4 tri4:32 | % 8
  \break
  \mark \default wbh4->^\markup { \tiny \bold "Wood block" }\mp r8 wbh8 r4 wbh8 r8 | % 9
  r4 wbh8 r8 wbh8 r8 r4 | % 10
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 11
  r4 wbh8 r8 wbh8 r8 r4 | % 12
  r4 wbh8\< r8 wbh8 r8 r4 | % 13
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 14
  r4 wbh8 r8 wbh8 r8 r4 | % 15
  wbh8\! r8 r8 wbh8 r4 wbh8 r8 | % 16
  \break
  \mark \default tri4->^\markup { \tiny \bold "Triangle" }\f tri4 r4 tri4 | % 17
  r4 tri4 r4 tri4 | % 18
  r4 tri4 r4 tri4 | % 19
  r4 tri4 r4 tri4 | % 20
  tri4->\< r4 r2 | % 21
  r4 tri4 r4 tri4 | % 22
  tri4-> r4 r2 | % 23
  tri4->\! r4 r4 tri4:32 | % 24
  \break
  \mark \default tri4->\mf tri4 r4 tri4 | % 25
  r4 tri4 r4 tri4 | % 26
  r4 tri4 r4 tri4 | % 27
  r4 tri4 r4 tri4 | % 28
  tri4->\> r4 r2 | % 29
  r4 tri4 r4 tri4 | % 30
  tri4->^\markup { \italic "rit." } r4 r2 | % 31
  tri1:32->\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 52" number = "52" opus = "Wood block and Shaker. Strike the wood block near the edge with a medium stick; play short, dry notes that never cover the melody. Keep the shaker small and quick: the accented notes come from a firmer push, and the rest are barely heard. Play a light, even, off-beat dance, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Bossa nova" 4 = 112 \mark \default r4 wbh8^\markup { \tiny \bold "Wood block" }\mf r8 wbh8 r8 r4 | % 1
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 2
  r4 wbh8 r8 wbh8 r8 r4 | % 3
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 4
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 5
  r4 wbh8 r8 wbh8 r8 r4 | % 6
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 7
  r4 wbh8 r8 wbh8 r8 r4 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 112 \mark \default mar4->^\markup { \tiny \bold "Shaker" }\mp mar8 mar8 mar8-> mar8 | % 9
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 10
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 11
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 | % 12
  mar8->\< mar8 mar8 mar8 mar8-> mar8 | % 13
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 14
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 15
  mar16->\! mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 120 \mark \default wbh4->^\markup { \tiny \bold "Wood block" }\mf wbh8 r8 wbh8 r8 r4 | % 17
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 18
  r4 wbh8 r8 wbh8 r8 r4 | % 19
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 20
  wbh8\< r8 r8 wbh8 r4 wbh8 r8 | % 21
  r4 wbh8 r8 wbh8 r8 r4 | % 22
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 23
  r4 wbh8\! r8 wbh8 r8 r4 | % 24
  \break
  \mark \default tamb4->^\markup { \tiny \bold "Tambourine" }\f tamb4-> r4 tamb4-> | % 25
  r4 tamb4-> r4 tamb4-> | % 26
  r4 tamb4-> r4 tamb4-> | % 27
  tamb4 tamb4-> r4 tamb4-> | % 28
  tamb1:32\> | % 29
  tamb4-> tamb4 tamb4 tamb4 | % 30
  tamb4->^\markup { \italic "rit." } tamb4 tamb4 tamb4 | % 31
  tamb4:32->\!\mp r4 r2 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 53" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 53" number = "53" opus = "Triangle. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 3,2 5/4 \tempo "Moderato" 4 = 74 \mark \default tri2.->^\markup { \tiny \bold "Triangle" }\p tri2 | % 1
  r2 r4 tri2 | % 2
  tri2.-> tri2 | % 3
  tri2.-> tri2 | % 4
  r2 r4 tri2 | % 5
  r2 r4 tri2 | % 6
  r2 r4 tri2 | % 7
  r2 r4 tri2 | % 8
  \break
  \mark \default tri2.->\mp tri2 | % 9
  r2 r4 tri2 | % 10
  tri2.-> tri2 | % 11
  tri2.-> tri2 | % 12
  r2 r4 tri2\< | % 13
  r2 r4 tri2 | % 14
  r2 r4 tri2 | % 15
  r2 r4 tri2\! | % 16
  \break
  \mark \default tri2.->\mf tri2 | % 17
  r2 r4 tri2 | % 18
  tri2.-> tri2 | % 19
  tri2.-> tri2 | % 20
  r2 r4 tri2\< | % 21
  r2 r4 tri2 | % 22
  r2 r4 tri2 | % 23
  r2 r4 tri2\! | % 24
  \break
  \mark \default tri2.->\f tri2 | % 25
  r2 r4 tri2 | % 26
  tri2.-> tri2 | % 27
  tri2.-> tri2 | % 28
  r2 r4 tri2\> | % 29
  r2 r4 tri2 | % 30
  r2 r4 tri2^\markup { \italic "rit." } | % 31
  tri1:32->\!\mp tri4:32 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 54" number = "54" opus = "Triangle and Suspended cymbal. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Lento" 4 = 58 \mark \default r4 tri4^\markup { \tiny \bold "Triangle" }\pp r4 tri4 | % 1
  r4 tri4 r4 tri4 | % 2
  r4 tri4 r4 tri4 | % 3
  r4 tri4 r4 tri4 | % 4
  tri4-> r4 r2 | % 5
  r4 tri4 r4 tri4 | % 6
  tri4-> r4 r2 | % 7
  tri4-> r4 r4 tri4:32 | % 8
  \break
  \mark \default cymc4->^\markup { \tiny \bold "Suspended cymbal" }\p r4 r2 | % 9
  cymr4 r4 r2 | % 10
  cymr4 r4 r2 | % 11
  r2 r4 cymr4 | % 12
  cymr1:32\< | % 13
  cymr4 r4 r2 | % 14
  cymr4 r4 r2 | % 15
  r2 r4 cymr4\! | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default tri4->^\markup { \tiny \bold "Triangle" }\mp tri4 r4 tri4 | % 17
  r4 tri4 r4 tri4 | % 18
  r4 tri4 r4 tri4 | % 19
  r4 tri4 r4 tri4 | % 20
  tri4->\< r4 r2 | % 21
  r4 tri4 r4 tri4 | % 22
  tri4-> r4 r2 | % 23
  tri4->\! r4 r4 tri4:32 | % 24
  \break
  \mark \default cymc4->^\markup { \tiny \bold "Suspended cymbal" }\p r4 r2 | % 25
  cymr4 r4 r2 | % 26
  cymr4 r4 r2 | % 27
  r2 r4 cymr4 | % 28
  cymr1:32\> | % 29
  cymr4 r4 r2 | % 30
  cymr4^\markup { \italic "rit." } r4 r2 | % 31
  cymc1:32->^\markup { \tiny \bold "Cr." }\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 55" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 55" number = "55" opus = "Triangle and Tambourine. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Hold the tambourine at an angle, strike it with your fingertips or the heel of your hand, and shake it for the long notes. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Allegro" 4 = 96 \mark \default tri4->^\markup { \tiny \bold "Triangle" }\mp r4 r2 | % 1
  r4 tri4 r4 tri4 | % 2
  tri4-> r4 r2 | % 3
  tri4-> r4 r4 tri4:32 | % 4
  tri4-> tri4 tri4 tri4 | % 5
  r4 tri4 r4 tri4 | % 6
  tri4-> tri4 tri4 tri4 | % 7
  tri4-> tri4 tri4 tri4 | % 8
  \break
  \mark \default tri4-> r4 r2 | % 9
  r4 tri4 r4 tri4 | % 10
  tri4-> r4 r2 | % 11
  tri4-> r4 r4 tri4:32 | % 12
  tri4->\< tri4 tri4 tri4 | % 13
  r4 tri4 r4 tri4 | % 14
  tri4-> tri4 tri4 tri4 | % 15
  tri4->\! tri4 tri4 tri4 | % 16
  \break
  \mark \default tri4->\mf r4 r2 | % 17
  r4 tri4 r4 tri4 | % 18
  tri4-> r4 r2 | % 19
  tri4-> r4 r4 tri4:32 | % 20
  tri4->\< tri4 tri4 tri4 | % 21
  r4 tri4 r4 tri4 | % 22
  tri4-> tri4 tri4 tri4 | % 23
  tri4->\! tri4 tri4 tri4 | % 24
  \break
  \mark \default tamb4->^\markup { \tiny \bold "Tambourine" }\f tamb4-> r4 tamb4-> | % 25
  r4 tamb4-> r4 tamb4-> | % 26
  r4 tamb4-> r4 tamb4-> | % 27
  tamb4 tamb4-> r4 tamb4-> | % 28
  tamb1:32\> | % 29
  tamb4-> tamb4 tamb4 tamb4 | % 30
  tamb4->^\markup { \italic "rit." } tamb4 tamb4 tamb4 | % 31
  tamb4:32->\!\mp r4 r2 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 56" number = "56" opus = "Wood block. Strike the wood block near the edge with a medium stick; play short, dry notes that never cover the melody. Play a syncopated, offbeat pulse, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 3,2 5/4 \tempo "Vivace" 4 = 104 \mark \default wbh4^\markup { \tiny \bold "Wood block" }\mf wbh4 r2 r4 | % 1
  r4 wbh4 r2 r4 | % 2
  wbh4 wbh4 r2 r4 | % 3
  r4 wbh4 r2 r4 | % 4
  wbh4 wbh4 r2 r4 | % 5
  r4 wbh4 r2 r4 | % 6
  wbh4 wbh4 r2 r4 | % 7
  r4 wbh4 r2 r4 | % 8
  \break
  \mark \default wbh4->\mp r4 r2 r4 | % 9
  r4 wbh4 r2 r4 | % 10
  wbh4 wbh4 r2 r4 | % 11
  r4 wbh4 r2 r4 | % 12
  wbh4\< wbh4 r2 r4 | % 13
  r4 wbh4 r2 r4 | % 14
  wbh4 wbh4 r2 r4 | % 15
  r4 wbh4\! r2 r4 | % 16
  \break
  \tempo "Più mosso" 4 = 112 \mark \default wbh4->\mf r4 r2 r4 | % 17
  r4 wbh4 r2 r4 | % 18
  wbh4 wbh4 r2 r4 | % 19
  r4 wbh4 r2 r4 | % 20
  wbh4\< wbh4 r2 r4 | % 21
  r4 wbh4 r2 r4 | % 22
  wbh4 wbh4 r2 r4 | % 23
  r4 wbh4\! r2 r4 | % 24
  \break
  \mark \default wbh4->\f r4 r2 r4 | % 25
  r4 wbh4 r2 r4 | % 26
  wbh4 wbh4 r2 r4 | % 27
  r4 wbh4 r2 r4 | % 28
  wbh4\> wbh4 r2 r4 | % 29
  r4 wbh4 r2 r4 | % 30
  wbh4^\markup { \italic "rit." } wbh4 r2 r4 | % 31
  wbh4->\!\mp r4 r2 r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 57" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 57" number = "57" opus = "Triangle and Suspended cymbal. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Play a bouncy, dancing pulse, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 6/8 \tempo "Jig tempo" 4. = 62 \mark \default r4. tri4.^\markup { \tiny \bold "Triangle" }\mf | % 1
  r4. tri4. | % 2
  r4. tri4. | % 3
  r4. tri4. | % 4
  tri4.-> r4. | % 5
  r4. tri4. | % 6
  tri4.-> r4. | % 7
  tri4.-> tri4.:32 | % 8
  \break
  \mark \default cymc4.->^\markup { \tiny \bold "Suspended cymbal" }\mp r4. | % 9
  cymr4. r4. | % 10
  cymr4. r4. | % 11
  r4. cymr4. | % 12
  cymr2.:32\< | % 13
  cymr4. r4. | % 14
  cymr4. r4. | % 15
  r4. cymr4.\! | % 16
  \break
  \mark \default tri4.->^\markup { \tiny \bold "Triangle" }\f tri4. | % 17
  r4. tri4. | % 18
  r4. tri4. | % 19
  r4. tri4. | % 20
  tri4.->\< r4. | % 21
  r4. tri4. | % 22
  tri4.-> r4. | % 23
  tri4.->\! tri4.:32 | % 24
  \break
  \mark \default tri4.->\mf tri4. | % 25
  r4. tri4. | % 26
  r4. tri4. | % 27
  r4. tri4. | % 28
  tri4.->\> r4. | % 29
  r4. tri4. | % 30
  tri4.->^\markup { \italic "rit." } r4. | % 31
  tri2.:32->\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 58" number = "58" opus = "Triangle. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 3/4 \tempo "Andante" 4 = 62 \mark \default tri4->^\markup { \tiny \bold "Triangle" }\p r4 r4 | % 1
  r4 tri4 tri4 | % 2
  tri4-> r4 r4 | % 3
  tri4-> r4 tri4:32 | % 4
  tri4-> tri4 tri4 | % 5
  r4 tri4 tri4 | % 6
  tri4-> tri4 tri4 | % 7
  tri4-> tri4 tri4 | % 8
  \break
  \mark \default tri4->\mp r4 r4 | % 9
  r4 tri4 tri4 | % 10
  tri4-> r4 r4 | % 11
  tri4-> r4 tri4:32 | % 12
  tri4->\< tri4 tri4 | % 13
  r4 tri4 tri4 | % 14
  tri4-> tri4 tri4 | % 15
  tri4->\! tri4 tri4 | % 16
  \break
  \tempo "Più mosso" 4 = 66 \mark \default tri4->\mf r4 r4 | % 17
  r4 tri4 tri4 | % 18
  tri4-> r4 r4 | % 19
  tri4-> r4 tri4:32 | % 20
  tri4->\< tri4 tri4 | % 21
  r4 tri4 tri4 | % 22
  tri4-> tri4 tri4 | % 23
  tri4->\! tri4 tri4 | % 24
  \break
  \mark \default tri4->\f r4 r4 | % 25
  r4 tri4 tri4 | % 26
  tri4-> r4 r4 | % 27
  tri4-> r4 tri4:32 | % 28
  tri4->\> tri4 tri4 | % 29
  r4 tri4 tri4 | % 30
  tri4->^\markup { \italic "rit." } tri4 tri4 | % 31
  tri2.:32->\!\mp | % 32
 \bar "|." } }
 } }

\bookpart { \paper { system-system-spacing = #'((basic-distance . 11.5) (minimum-distance . 8) (padding . 1.5) (stretchability . 1)) } \header { title = "No. 59" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 59" number = "59" opus = "Suspended cymbal and Shaker. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Keep the shaker small and quick: the accented notes come from a firmer push, and the rest are barely heard. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Allegretto" 4 = 90 \mark \default cymr1:32^\markup { \tiny \bold "Suspended cymbal" }\mp | % 1
  cymr4 r4 r2 | % 2
  cymr4 r4 r2 | % 3
  r2 r4 cymr4 | % 4
  cymr1:32 | % 5
  cymr4 r4 r2 | % 6
  cymr4 r4 r2 | % 7
  r2 r4 cymr4 | % 8
  \break
  \mark \default mar4->^\markup { \tiny \bold "Shaker" } mar8 mar8 mar8-> mar8 mar8 mar8 | % 9
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 10
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 11
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 12
  mar8->\< mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 13
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 14
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 15
  mar16->\! mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 16
  \break
  \mark \default wbh4->^\markup { \tiny \bold "Wood block" }\mf r8 wbh8 r4 wbh8 r8 | % 17
  r4 wbh8 r8 wbh8 r8 r4 | % 18
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 19
  r4 wbh8 r8 wbh8 r8 r4 | % 20
  wbh8\< r8 r8 wbh8 r4 wbh8 r8 | % 21
  r4 wbh8 r8 wbh8 r8 r4 | % 22
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 23
  r4 wbh8\! r8 wbh8 r8 r4 | % 24
  \break
  \mark \default cymc4->^\markup { \tiny \bold "Suspended cymbal" }\f r4 r2 | % 25
  cymr4 r4 r2 | % 26
  cymr4 r4 r2 | % 27
  r2 r4 cymr4 | % 28
  cymr1:32\> | % 29
  cymr4 r4 r2 | % 30
  cymr4^\markup { \italic "rit." } r4 r2 | % 31
  cymc1:32->^\markup { \tiny \bold "Cr." }\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 60" number = "60" opus = "Shaker and Tambourine. Keep the shaker small and quick: the accented notes come from a firmer push, and the rest are barely heard. Hold the tambourine at an angle, strike it with your fingertips or the heel of your hand, and shake it for the long notes. Play an even pulse that never rushes, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Allegretto" 4 = 96 \mark \default mar8->^\markup { \tiny \bold "Shaker" }\mf mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 1
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 2
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 3
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 4
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 5
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 6
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 7
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 8
  \break
  \mark \default tamb4->^\markup { \tiny \bold "Tambourine" }\mp tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 | % 9
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 | % 10
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 | % 11
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 | % 12
  r4 tamb4->\< r4 tamb4-> | % 13
  r4 tamb4-> r4 tamb4-> | % 14
  r4 tamb4-> r4 tamb4-> | % 15
  tamb4\! tamb4-> r4 tamb4-> | % 16
  \break
  \tempo "Più mosso" 4 = 103 \mark \default mar4->^\markup { \tiny \bold "Shaker" }\mf mar8 mar8 mar8-> mar8 mar8 mar8 | % 17
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 18
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 19
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 20
  mar8->\< mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 21
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 22
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 23
  mar16->\! mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 24
  \break
  \mark \default cymc4->^\markup { \tiny \bold "Suspended cymbal" }\f r4 r2 | % 25
  cymr4 r4 r2 | % 26
  cymr4 r4 r2 | % 27
  r2 r4 cymr4 | % 28
  cymr1:32\> | % 29
  cymr4 r4 r2 | % 30
  cymr4^\markup { \italic "rit." } r4 r2 | % 31
  cymc1:32->^\markup { \tiny \bold "Cr." }\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 61" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 61" number = "61" opus = "Suspended cymbal and Shaker. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Keep the shaker small and quick: the accented notes come from a firmer push, and the rest are barely heard. Play a gentle lilt on beats 2 and 3, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 3/4 \tempo "Adagio" 4 = 58 \mark \default cymr2.:32^\markup { \tiny \bold "Suspended cymbal" }\pp | % 1
  cymr4 r4 r4 | % 2
  cymr4 r4 r4 | % 3
  r2 cymr4 | % 4
  cymr2.:32 | % 5
  cymr4 r4 r4 | % 6
  cymr4 r4 r4 | % 7
  r2 cymr4 | % 8
  \break
  \mark \default cymc4->^\markup { \tiny \bold "Cr." }\p cymr4 cymr4 | % 9
  cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 | % 10
  cymr4 cymr4 cymr4 | % 11
  cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 | % 12
  cymr2->\< cymr4 | % 13
  cymr2 cymr4 | % 14
  cymr2 cymr4 | % 15
  cymr2\! cymr4 | % 16
  \break
  \mark \default mar4->^\markup { \tiny \bold "Shaker" }\mp mar8 mar8 mar8-> mar8 | % 17
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 18
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 19
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 | % 20
  mar8->\< mar8 mar8 mar8 mar8-> mar8 | % 21
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 22
  mar8-> mar8 mar8 mar8 mar8-> mar8 | % 23
  mar16->\! mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 | % 24
  \break
  \mark \default tri4->^\markup { \tiny \bold "Triangle" }\p r4 r4 | % 25
  r4 tri4 tri4 | % 26
  tri4-> r4 r4 | % 27
  tri4-> r4 tri4:32 | % 28
  tri4->\> tri4 tri4 | % 29
  r4 tri4 tri4 | % 30
  tri4->^\markup { \italic "rit." } tri4 tri4 | % 31
  tri2.:32->\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 62" number = "62" opus = "Triangle. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Play a steady two-step pulse, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Tempo di marcia" 4 = 106 \mark \default tri4->^\markup { \tiny \bold "Triangle" }\mf tri4 tri4 tri4 | % 1
  r4 tri4 r4 tri4 | % 2
  tri4-> tri4 tri4 tri4 | % 3
  tri4-> tri4 tri4 tri4 | % 4
  r4 tri4 r4 tri4 | % 5
  r4 tri4 r4 tri4 | % 6
  r4 tri4 r4 tri4 | % 7
  r4 tri4 r4 tri4 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 106 \mark \default tri4->\f tri4 tri4 | % 9
  r4 tri4 tri4 | % 10
  tri4-> tri4 tri4 | % 11
  tri4-> tri4 tri4 | % 12
  r4 tri4\< tri4 | % 13
  r4 tri4 tri4 | % 14
  r4 tri4 tri4 | % 15
  r4 tri4\! tri4 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 114 \mark \default tri4-> tri4 tri4 tri4 | % 17
  r4 tri4 r4 tri4 | % 18
  tri4-> tri4 tri4 tri4 | % 19
  tri4-> tri4 tri4 tri4 | % 20
  r4 tri4\< r4 tri4 | % 21
  r4 tri4 r4 tri4 | % 22
  r4 tri4 r4 tri4 | % 23
  r4 tri4\! r4 tri4 | % 24
  \break
  \mark \default tri4->\ff tri4 tri4 tri4 | % 25
  r4 tri4 r4 tri4 | % 26
  tri4-> tri4 tri4 tri4 | % 27
  tri4-> tri4 tri4 tri4 | % 28
  r4 tri4\> r4 tri4 | % 29
  r4 tri4 r4 tri4 | % 30
  r4 tri4^\markup { \italic "rit." } r4 tri4 | % 31
  tri1:32->\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 63" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 63" number = "63" opus = "Suspended cymbal and Tambourine. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Hold the tambourine at an angle, strike it with your fingertips or the heel of your hand, and shake it for the long notes. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Adagio" 4 = 64 \mark \default cymr1:32^\markup { \tiny \bold "Suspended cymbal" }\p | % 1
  cymr4 r4 r2 | % 2
  cymr4 r4 r2 | % 3
  r2 r4 cymr4 | % 4
  cymr1:32 | % 5
  cymr4 r4 r2 | % 6
  cymr4 r4 r2 | % 7
  r2 r4 cymr4 | % 8
  \break
  \mark \default tamb4->^\markup { \tiny \bold "Tambourine" }\mp tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 | % 9
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 | % 10
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 | % 11
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 | % 12
  r4 tamb4->\< r4 tamb4-> | % 13
  r4 tamb4-> r4 tamb4-> | % 14
  r4 tamb4-> r4 tamb4-> | % 15
  tamb4\! tamb4-> r4 tamb4-> | % 16
  \break
  \mark \default mar4->^\markup { \tiny \bold "Shaker" }\mf mar8 mar8 mar8-> mar8 mar8 mar8 | % 17
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 18
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 19
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 20
  mar8->\< mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 21
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 22
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 23
  mar16->\! mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 24
  \break
  \mark \default mar4->\f mar8 mar8 mar8-> mar8 mar8 mar8 | % 25
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 26
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 27
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 28
  mar8->\> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 29
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 30
  mar8->^\markup { \italic "rit." } mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 31
  mar4->\!\mp r4 r2 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 64" number = "64" opus = "Triangle and Crash cymbals. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Hold the cymbals loosely, let them ring, and stop the sound on the rests; play the marked beats only. Play a bouncy, dancing pulse, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 6/8 \tempo "Allegro" 4. = 70 \mark \default tri4.->^\markup { \tiny \bold "Triangle" }\mf r4. | % 1
  r4. tri4. | % 2
  tri4.-> r4. | % 3
  tri4.-> tri4.:32 | % 4
  tri4.-> tri4. | % 5
  r4. tri4. | % 6
  tri4.-> tri4. | % 7
  tri4.-> tri4. | % 8
  \break
  \mark \default tri4.->\mp r4. | % 9
  r4. tri4. | % 10
  tri4.-> r4. | % 11
  tri4.-> tri4.:32 | % 12
  tri4.->\< tri4. | % 13
  r4. tri4. | % 14
  tri4.-> tri4. | % 15
  tri4.->\! tri4. | % 16
  \break
  \tempo "Più mosso" 4. = 75 \mark \default tri4.->\f r4. | % 17
  r4. tri4. | % 18
  tri4.-> r4. | % 19
  tri4.-> tri4.:32 | % 20
  tri4.->\< tri4. | % 21
  r4. tri4. | % 22
  tri4.-> tri4. | % 23
  tri4.->\! tri4. | % 24
  \break
  \mark \default cymc4.->^\markup { \tiny \bold "Crash cymbals" }\mf r4. | % 25
  cymc4. r4. | % 26
  cymc4. r4. | % 27
  cymc4. r4. | % 28
  cymc4.->\> r4. | % 29
  cymc4. r4. | % 30
  cymc4.^\markup { \italic "rit." } r4. | % 31
  cymc2.->\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 65" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 65" number = "65" opus = "Triangle and Shaker. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Keep the shaker small and quick: the accented notes come from a firmer push, and the rest are barely heard. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 2/2 \tempo "Allegretto" 4 = 90 \mark \default tri2->^\markup { \tiny \bold "Triangle" }\mp tri2 | % 1
  r2 tri2 | % 2
  tri2-> tri2 | % 3
  tri2-> tri2 | % 4
  r2 tri2 | % 5
  r2 tri2 | % 6
  r2 tri2 | % 7
  r2 tri2 | % 8
  \break
  \mark \default tri2-> tri2 | % 9
  r2 tri2 | % 10
  tri2-> tri2 | % 11
  tri2-> tri2 | % 12
  r2 tri2\< | % 13
  r2 tri2 | % 14
  r2 tri2 | % 15
  r2 tri2\! | % 16
  \break
  \mark \default tri2->\mf tri2 | % 17
  r2 tri2 | % 18
  tri2-> tri2 | % 19
  tri2-> tri2 | % 20
  r2 tri2\< | % 21
  r2 tri2 | % 22
  r2 tri2 | % 23
  r2 tri2\! | % 24
  \break
  \mark \default mar4->^\markup { \tiny \bold "Shaker" }\f r4 mar8 mar8 mar8 mar8 | % 25
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 26
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 27
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 28
  mar8->\> mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 29
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 30
  mar8->^\markup { \italic "rit." } mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 31
  mar4->\!\mp r4 r2 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 66" number = "66" opus = "Tambourine and Suspended cymbal. Hold the tambourine at an angle, strike it with your fingertips or the heel of your hand, and shake it for the long notes. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Play a gentle lilt on beats 2 and 3, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 3/4 \tempo "Waltz" 4 = 112 \mark \default tamb8->^\markup { \tiny \bold "Tambourine" }\mp tamb8 tamb8 tamb8 tamb8 tamb8 | % 1
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 | % 2
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 | % 3
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 | % 4
  r4 tamb4-> r4 | % 5
  r4 tamb4-> r4 | % 6
  r4 tamb4-> r4 | % 7
  tamb4 tamb4-> r4 | % 8
  \break
  \mark \default tamb4->\mf tamb8 tamb8 tamb8 tamb8 | % 9
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 | % 10
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 | % 11
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 | % 12
  r4 tamb4->\< r4 | % 13
  r4 tamb4-> r4 | % 14
  r4 tamb4-> r4 | % 15
  tamb4\! tamb4-> r4 | % 16
  \break
  \tempo "Più mosso" 4 = 120 \mark \default tamb4->\f tamb8 tamb8 tamb8 tamb8 | % 17
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 | % 18
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 | % 19
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 | % 20
  r4 tamb4->\< r4 | % 21
  r4 tamb4-> r4 | % 22
  r4 tamb4-> r4 | % 23
  tamb4\! tamb4-> r4 | % 24
  \break
  \mark \default cymc4->^\markup { \tiny \bold "Suspended cymbal" }\mf r4 r4 | % 25
  cymr4 r4 r4 | % 26
  cymr4 r4 r4 | % 27
  r2 cymr4 | % 28
  cymr2.:32\> | % 29
  cymr4 r4 r4 | % 30
  cymr4^\markup { \italic "rit." } r4 r4 | % 31
  cymc2.:32->^\markup { \tiny \bold "Cr." }\!\mp | % 32
 \bar "|." } }
 } }

\bookpart { \paper { system-system-spacing = #'((basic-distance . 11.5) (minimum-distance . 8) (padding . 1.5) (stretchability . 1)) } \header { title = "No. 67" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 67" number = "67" opus = "Tambourine and Suspended cymbal. Hold the tambourine at an angle, strike it with your fingertips or the heel of your hand, and shake it for the long notes. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Play an even pulse that never rushes, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 2/4 \tempo "Andante" 4 = 88 \mark \default tamb4->^\markup { \tiny \bold "Tambourine" }\mf tamb4-> | % 1
  tamb4-> tamb4-> | % 2
  tamb4-> tamb4-> | % 3
  tamb4-> tamb4-> | % 4
  tamb2:32 | % 5
  tamb4-> tamb4 | % 6
  tamb4-> tamb4 | % 7
  tamb4-> tamb4 | % 8
  \break
  \mark \default tamb4->\mp tamb4-> | % 9
  tamb4-> tamb4-> | % 10
  tamb4-> tamb4-> | % 11
  tamb4-> tamb4-> | % 12
  tamb2:32\< | % 13
  tamb4-> tamb4 | % 14
  tamb4-> tamb4 | % 15
  tamb4->\! tamb4 | % 16
  \break
  \mark \default tamb4->\mf tamb4-> | % 17
  tamb4-> tamb4-> | % 18
  tamb4-> tamb4-> | % 19
  tamb4-> tamb4-> | % 20
  tamb2:32\< | % 21
  tamb4-> tamb4 | % 22
  tamb4-> tamb4 | % 23
  tamb4->\! tamb4 | % 24
  \break
  \mark \default cymc4->^\markup { \tiny \bold "Suspended cymbal" }\f r4 | % 25
  cymr4 r4 | % 26
  cymr4 r4 | % 27
  r4 cymr4 | % 28
  cymr2:32\> | % 29
  cymr4 r4 | % 30
  cymr4^\markup { \italic "rit." } r4 | % 31
  cymc2:32->^\markup { \tiny \bold "Cr." }\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 68" number = "68" opus = "Suspended cymbal and Tambourine. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Hold the tambourine at an angle, strike it with your fingertips or the heel of your hand, and shake it for the long notes. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 3,2 5/4 \tempo "Moderato" 4 = 66 \mark \default cymr1:32^\markup { \tiny \bold "Suspended cymbal" }\p cymr4:32^\markup { \tiny \bold "Suspended cymbal" } | % 1
  cymr2. r4 r4 | % 2
  cymr2. r4 r4 | % 3
  r2 r4 cymr2 | % 4
  cymr1:32 cymr4:32 | % 5
  cymr2. r4 r4 | % 6
  cymr2. r4 r4 | % 7
  r2 r4 cymr2 | % 8
  \break
  \mark \default tamb4->^\markup { \tiny \bold "Tambourine" }\mp r4 r2 r4 | % 9
  tamb2.-> tamb2 | % 10
  tamb2.-> tamb2 | % 11
  tamb2.-> tamb2 | % 12
  tamb8->\< r8 r4 r4 tamb8 r8 r4 | % 13
  tamb8-> r8 r4 r4 tamb8 r8 r4 | % 14
  tamb8-> r8 r4 r4 tamb8 r8 r4 | % 15
  tamb8->\! r8 r4 r4 tamb8 r8 r4 | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default tamb4->\mf r4 r2 r4 | % 17
  tamb2.-> tamb2 | % 18
  tamb2.-> tamb2 | % 19
  tamb2.-> tamb2 | % 20
  tamb8->\< r8 r4 r4 tamb8 r8 r4 | % 21
  tamb8-> r8 r4 r4 tamb8 r8 r4 | % 22
  tamb8-> r8 r4 r4 tamb8 r8 r4 | % 23
  tamb8->\! r8 r4 r4 tamb8 r8 r4 | % 24
  \break
  \mark \default tri2.->^\markup { \tiny \bold "Triangle" }\f tri2 | % 25
  r2 r4 tri2 | % 26
  tri2.-> tri2 | % 27
  tri2.-> tri2 | % 28
  r2 r4 tri2\> | % 29
  r2 r4 tri2 | % 30
  r2 r4 tri2^\markup { \italic "rit." } | % 31
  tri1:32->\!\mp tri4:32 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 69" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 69" number = "69" opus = "Suspended cymbal and Wood block. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Strike the wood block near the edge with a medium stick; play short, dry notes that never cover the melody. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 2/2 \tempo "Moderato" 4 = 92 \mark \default cymr1:32^\markup { \tiny \bold "Suspended cymbal" }\mp | % 1
  cymr2 r2 | % 2
  cymr2 r2 | % 3
  r2 cymr2 | % 4
  cymr1:32 | % 5
  cymr2 r2 | % 6
  cymr2 r2 | % 7
  r2 cymr2 | % 8
  \break
  \mark \default wbh4->^\markup { \tiny \bold "Wood block" } r4 r4 wbh8 r8 | % 9
  r4 wbh8 r8 wbh8 r8 r4 | % 10
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 11
  r4 wbh8 r8 wbh8 r8 r4 | % 12
  r4 wbh8\< r8 wbh8 r8 r4 | % 13
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 14
  r4 wbh8 r8 wbh8 r8 r4 | % 15
  wbh8\! r8 r8 wbh8 r4 wbh8 r8 | % 16
  \break
  \mark \default wbh4->\mf r4 r4 wbh8 r8 | % 17
  r4 wbh8 r8 wbh8 r8 r4 | % 18
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 19
  r4 wbh8 r8 wbh8 r8 r4 | % 20
  r4 wbh8\< r8 wbh8 r8 r4 | % 21
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 22
  r4 wbh8 r8 wbh8 r8 r4 | % 23
  wbh8\! r8 r8 wbh8 r4 wbh8 r8 | % 24
  \break
  \mark \default cymc2->^\markup { \tiny \bold "Suspended cymbal" }\f r2 | % 25
  cymr2 r2 | % 26
  cymr2 r2 | % 27
  r2 cymr2 | % 28
  cymr1:32\> | % 29
  cymr2 r2 | % 30
  cymr2^\markup { \italic "rit." } r2 | % 31
  cymc1:32->^\markup { \tiny \bold "Cr." }\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 70" number = "70" opus = "Suspended cymbal and Wood block. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Strike the wood block near the edge with a medium stick; play short, dry notes that never cover the melody. Play a light, even, off-beat dance, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Bossa nova" 4 = 102 \mark \default cymr4^\markup { \tiny \bold "Suspended cymbal" }\mf cymr4 cymr4 cymr4 | % 1
  cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 | % 2
  cymr4 cymr4 cymr4 cymr4 | % 3
  cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 | % 4
  cymr2-> cymr2 | % 5
  cymr2 cymr2 | % 6
  cymr2 cymr2 | % 7
  cymr2 cymr2 | % 8
  \break
  \mark \default cymc4->^\markup { \tiny \bold "Cr." }\mp cymr4 cymr4 cymr4 | % 9
  cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 | % 10
  cymr4 cymr4 cymr4 cymr4 | % 11
  cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 | % 12
  cymr2->\< cymr2 | % 13
  cymr2 cymr2 | % 14
  cymr2 cymr2 | % 15
  cymr2\! cymr2 | % 16
  \break
  \tempo "Più mosso" 4 = 110 \mark \default wbh4->^\markup { \tiny \bold "Wood block" }\mf wbh8 r8 wbh8 r8 r4 | % 17
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 18
  r4 wbh8 r8 wbh8 r8 r4 | % 19
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 20
  wbh8\< r8 r8 wbh8 r4 wbh8 r8 | % 21
  r4 wbh8 r8 wbh8 r8 r4 | % 22
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 23
  r4 wbh8\! r8 wbh8 r8 r4 | % 24
  \break
  \mark \default cymc4->^\markup { \tiny \bold "Suspended cymbal" }\f cymr4 cymr4 cymr4 | % 25
  cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 | % 26
  cymr4 cymr4 cymr4 cymr4 | % 27
  cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 | % 28
  cymr2->\> cymr2 | % 29
  cymr2 cymr2 | % 30
  cymr2^\markup { \italic "rit." } cymr2 | % 31
  cymc1:32->^\markup { \tiny \bold "Cr." }\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 71" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 71" number = "71" opus = "Triangle and Crash cymbals. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Hold the cymbals loosely, let them ring, and stop the sound on the rests; play the marked beats only. Play a bouncy, dancing pulse, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 6/8 \tempo "Allegretto" 4. = 74 \mark \default tri4.->^\markup { \tiny \bold "Triangle" }\mf tri4. | % 1
  r4. tri4. | % 2
  tri4.-> tri4. | % 3
  tri4.-> tri4. | % 4
  r4. tri4. | % 5
  r4. tri4. | % 6
  r4. tri4. | % 7
  r4. tri4. | % 8
  \break
  \mark \default tri4.->\mp tri4. | % 9
  r4. tri4. | % 10
  tri4.-> tri4. | % 11
  tri4.-> tri4. | % 12
  r4. tri4.\< | % 13
  r4. tri4. | % 14
  r4. tri4. | % 15
  r4. tri4.\! | % 16
  \break
  \mark \default cymc4.->^\markup { \tiny \bold "Crash cymbals" }\f r4. | % 17
  cymc4. r4. | % 18
  cymc4. r4. | % 19
  cymc4. r4. | % 20
  cymc4.->\< r4. | % 21
  cymc4. r4. | % 22
  cymc4. r4. | % 23
  cymc4.\! r4. | % 24
  \break
  \mark \default tri4.->^\markup { \tiny \bold "Triangle" }\mf tri4. | % 25
  r4. tri4. | % 26
  tri4.-> tri4. | % 27
  tri4.-> tri4. | % 28
  r4. tri4.\> | % 29
  r4. tri4. | % 30
  r4. tri4.^\markup { \italic "rit." } | % 31
  tri2.:32->\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 72" number = "72" opus = "Ride cymbal and Tambourine. Play the swing ride pattern: a quarter on 1, then 2 and the 'and' of 2 together, a quarter on 3, then 4 and the 'and' of 4; the pairs are swung (long-short), and the crash marked Cr. replaces the ride on the downbeat. Hold the tambourine at an angle, strike it with your fingertips or the heel of your hand, and shake it for the long notes. Play a light, rolling pulse (swing the eighth notes), and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Medium swing" 4 = 120 \mark \default cymr4^\markup { \tiny \bold "Ride cymbal" }\mf cymr8 cymr8 cymr4 cymr8 cymr8 | % 1
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 2
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 3
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 4
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 5
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 6
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 7
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 120 \mark \default tamb4->^\markup { \tiny \bold "Tambourine" }\mp tamb8 tamb8 tamb8 tamb8 | % 9
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 | % 10
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 | % 11
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 | % 12
  r4 tamb4->\< r4 | % 13
  r4 tamb4-> r4 | % 14
  r4 tamb4-> r4 | % 15
  tamb4\! tamb4-> r4 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 129 \mark \default cymc4->^\markup { \tiny \bold "Ride cymbal" }\f cymr8 cymr8 cymr4 cymr8 cymr8 | % 17
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 18
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 19
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 20
  cymr4\< cymr8 cymr8 cymr4 cymr8 cymr8 | % 21
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 22
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 23
  cymr4\! cymr8 cymr8 cymr4 cymr8 cymr8 | % 24
  \break
  \mark \default cymc4->^\markup { \tiny \bold "Cr." }\mf cymr8 cymr8 cymr4 cymr8 cymr8 | % 25
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 26
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 27
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 28
  cymr4\> cymr8 cymr8 cymr4 cymr8 cymr8 | % 29
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 30
  cymr4^\markup { \italic "rit." } cymr8 cymr8 cymr4 cymr8 cymr8 | % 31
  cymc4->^\markup { \tiny \bold "Cr." }\!\mp r4 r2 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 73" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 73" number = "73" opus = "Triangle and Tambourine. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Hold the tambourine at an angle, strike it with your fingertips or the heel of your hand, and shake it for the long notes. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 3/4 \tempo "Andante" 4 = 60 \mark \default tri4->^\markup { \tiny \bold "Triangle" }\p r4 r4 | % 1
  r4 tri4 tri4 | % 2
  tri4-> r4 r4 | % 3
  tri4-> r4 tri4:32 | % 4
  tri4-> tri4 tri4 | % 5
  r4 tri4 tri4 | % 6
  tri4-> tri4 tri4 | % 7
  tri4-> tri4 tri4 | % 8
  \break
  \mark \default tamb4->^\markup { \tiny \bold "Tambourine" }\mp tamb4-> r4 | % 9
  r4 tamb4-> r4 | % 10
  r4 tamb4-> r4 | % 11
  tamb4 tamb4-> r4 | % 12
  tamb2.:32\< | % 13
  tamb4-> tamb4 tamb4 | % 14
  tamb4-> tamb4 tamb4 | % 15
  tamb4->\! tamb4 tamb4 | % 16
  \break
  \mark \default tri4->^\markup { \tiny \bold "Triangle" }\mf r4 r4 | % 17
  r4 tri4 tri4 | % 18
  tri4-> r4 r4 | % 19
  tri4-> r4 tri4:32 | % 20
  tri4->\< tri4 tri4 | % 21
  r4 tri4 tri4 | % 22
  tri4-> tri4 tri4 | % 23
  tri4->\! tri4 tri4 | % 24
  \break
  \mark \default tri4->\f r4 r4 | % 25
  r4 tri4 tri4 | % 26
  tri4-> r4 r4 | % 27
  tri4-> r4 tri4:32 | % 28
  tri4->\> tri4 tri4 | % 29
  r4 tri4 tri4 | % 30
  tri4->^\markup { \italic "rit." } tri4 tri4 | % 31
  tri2.:32->\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 74" number = "74" opus = "Wood block and Shaker. Strike the wood block near the edge with a medium stick; play short, dry notes that never cover the melody. Keep the shaker small and quick: the accented notes come from a firmer push, and the rest are barely heard. Play an even pulse that never rushes, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 3,2 5/4 \tempo "Moderato" 4 = 90 \mark \default wbh4^\markup { \tiny \bold "Wood block" }\mf wbh4 r2 r4 | % 1
  r4 wbh4 r2 r4 | % 2
  wbh4 wbh4 r2 r4 | % 3
  r4 wbh4 r2 r4 | % 4
  wbh4 wbh4 r2 r4 | % 5
  r4 wbh4 r2 r4 | % 6
  wbh4 wbh4 r2 r4 | % 7
  r4 wbh4 r2 r4 | % 8
  \break
  \mark \default mar4->^\markup { \tiny \bold "Shaker" }\mp r4 r4 mar8 mar8 mar8 mar8 | % 9
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 10
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 11
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 12
  mar8->\< mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 13
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 14
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 15
  mar8->\! mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 16
  \break
  \tempo "Più mosso" 4 = 97 \mark \default wbh4->^\markup { \tiny \bold "Wood block" }\mf r4 r2 r4 | % 17
  r4 wbh4 r2 r4 | % 18
  wbh4 wbh4 r2 r4 | % 19
  r4 wbh4 r2 r4 | % 20
  wbh4\< wbh4 r2 r4 | % 21
  r4 wbh4 r2 r4 | % 22
  wbh4 wbh4 r2 r4 | % 23
  r4 wbh4\! r2 r4 | % 24
  \break
  \mark \default cymc2.->^\markup { \tiny \bold "Suspended cymbal" }\f r4 r4 | % 25
  cymr2. r4 r4 | % 26
  cymr2. r4 r4 | % 27
  r2 r4 cymr2 | % 28
  cymr1:32\> cymr4:32 | % 29
  cymr2. r4 r4 | % 30
  cymr2.^\markup { \italic "rit." } r4 r4 | % 31
  cymc1:32->^\markup { \tiny \bold "Cr." }\!\mp cymc4:32^\markup { \tiny \bold "Cr." } | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 75" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 75" number = "75" opus = "Triangle and Wood block. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Strike the wood block near the edge with a medium stick; play short, dry notes that never cover the melody. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Moderato" 4 = 80 \mark \default r4 tri4^\markup { \tiny \bold "Triangle" }\mp r4 tri4 | % 1
  r4 tri4 r4 tri4 | % 2
  r4 tri4 r4 tri4 | % 3
  r4 tri4 r4 tri4 | % 4
  tri4-> r4 r2 | % 5
  r4 tri4 r4 tri4 | % 6
  tri4-> r4 r2 | % 7
  tri4-> r4 r4 tri4:32 | % 8
  \break
  \mark \default wbh4->^\markup { \tiny \bold "Wood block" } r8 wbh8 r4 wbh8 r8 | % 9
  r4 wbh8 r8 wbh8 r8 r4 | % 10
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 11
  r4 wbh8 r8 wbh8 r8 r4 | % 12
  r4 wbh8\< r8 wbh8 r8 r4 | % 13
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 14
  r4 wbh8 r8 wbh8 r8 r4 | % 15
  wbh8\! r8 r8 wbh8 r4 wbh8 r8 | % 16
  \break
  \mark \default wbh4->\mf r8 wbh8 r4 wbh8 r8 | % 17
  r4 wbh8 r8 wbh8 r8 r4 | % 18
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 19
  r4 wbh8 r8 wbh8 r8 r4 | % 20
  r4 wbh8\< r8 wbh8 r8 r4 | % 21
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 22
  r4 wbh8 r8 wbh8 r8 r4 | % 23
  wbh8\! r8 r8 wbh8 r4 wbh8 r8 | % 24
  \break
  \mark \default mar4->^\markup { \tiny \bold "Shaker" }\f mar8 mar8 mar8-> mar8 mar8 mar8 | % 25
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 26
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 27
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 28
  mar8->\> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 29
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 30
  mar8->^\markup { \italic "rit." } mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 31
  mar4->\!\mp r4 r2 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 76" number = "76" opus = "Triangle. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 2/2 \tempo "Adagio" 4 = 70 \mark \default tri2->^\markup { \tiny \bold "Triangle" }\p r2 | % 1
  r2 tri2 | % 2
  tri2-> r2 | % 3
  tri2-> tri2:32 | % 4
  tri2-> tri2 | % 5
  r2 tri2 | % 6
  tri2-> tri2 | % 7
  tri2-> tri2 | % 8
  \break
  \mark \default tri2->\mp r2 | % 9
  r2 tri2 | % 10
  tri2-> r2 | % 11
  tri2-> tri2:32 | % 12
  tri2->\< tri2 | % 13
  r2 tri2 | % 14
  tri2-> tri2 | % 15
  tri2->\! tri2 | % 16
  \break
  \tempo "Più mosso" 4 = 75 \mark \default tri2->\f r2 | % 17
  r2 tri2 | % 18
  tri2-> r2 | % 19
  tri2-> tri2:32 | % 20
  tri2->\< tri2 | % 21
  r2 tri2 | % 22
  tri2-> tri2 | % 23
  tri2->\! tri2 | % 24
  \break
  \mark \default tri2->\mf r2 | % 25
  r2 tri2 | % 26
  tri2-> r2 | % 27
  tri2-> tri2:32 | % 28
  tri2->\> tri2 | % 29
  r2 tri2 | % 30
  tri2->^\markup { \italic "rit." } tri2 | % 31
  tri1:32->\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 77" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 77" number = "77" opus = "Wood block and Tambourine. Strike the wood block near the edge with a medium stick; play short, dry notes that never cover the melody. Hold the tambourine at an angle, strike it with your fingertips or the heel of your hand, and shake it for the long notes. Play a light, even, off-beat dance, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Rhumba" 4 = 114 \mark \default wbh8^\markup { \tiny \bold "Wood block" }\mf r8 r8 wbh8 r4 wbh8 r8 | % 1
  r4 wbh8 r8 wbh8 r8 r4 | % 2
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 3
  r4 wbh8 r8 wbh8 r8 r4 | % 4
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 5
  r4 wbh8 r8 wbh8 r8 r4 | % 6
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 7
  r4 wbh8 r8 wbh8 r8 r4 | % 8
  \break
  \mark \default wbh4->\mp r8 wbh8 r4 wbh8 r8 | % 9
  r4 wbh8 r8 wbh8 r8 r4 | % 10
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 11
  r4 wbh8 r8 wbh8 r8 r4 | % 12
  wbh8\< r8 r8 wbh8 r4 wbh8 r8 | % 13
  r4 wbh8 r8 wbh8 r8 r4 | % 14
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 15
  r4 wbh8\! r8 wbh8 r8 r4 | % 16
  \break
  \mark \default tamb4->^\markup { \tiny \bold "Tambourine" }\mf r4 r2 | % 17
  tamb4-> tamb4 tamb4 tamb4 | % 18
  tamb4-> tamb4 tamb4 tamb4 | % 19
  tamb4-> tamb4 tamb4 tamb4 | % 20
  tamb8->\< tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 | % 21
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 | % 22
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 | % 23
  tamb8->\! tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 | % 24
  \break
  \mark \default wbh4->^\markup { \tiny \bold "Wood block" }\f r8 wbh8 r4 wbh8 r8 | % 25
  r4 wbh8 r8 wbh8 r8 r4 | % 26
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 27
  r4 wbh8 r8 wbh8 r8 r4 | % 28
  wbh8\> r8 r8 wbh8 r4 wbh8 r8 | % 29
  r4 wbh8 r8 wbh8 r8 r4 | % 30
  wbh8^\markup { \italic "rit." } r8 r8 wbh8 r4 wbh8 r8 | % 31
  wbh4->\!\mp r4 r2 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 78" number = "78" opus = "Suspended cymbal and Shaker. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Keep the shaker small and quick: the accented notes come from a firmer push, and the rest are barely heard. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Adagio" 4 = 58 \mark \default cymr1:32^\markup { \tiny \bold "Suspended cymbal" }\p | % 1
  cymr4 r4 r2 | % 2
  cymr4 r4 r2 | % 3
  r2 r4 cymr4 | % 4
  cymr1:32 | % 5
  cymr4 r4 r2 | % 6
  cymr4 r4 r2 | % 7
  r2 r4 cymr4 | % 8
  \break
  \mark \default mar4->^\markup { \tiny \bold "Shaker" }\mp mar8 mar8 mar8-> mar8 mar8 mar8 | % 9
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 10
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 11
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 12
  mar8->\< mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 13
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 14
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 15
  mar16->\! mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default wbh4->^\markup { \tiny \bold "Wood block" }\mf r8 wbh8 r4 wbh8 r8 | % 17
  r4 wbh8 r8 wbh8 r8 r4 | % 18
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 19
  r4 wbh8 r8 wbh8 r8 r4 | % 20
  r4 wbh8\< r8 wbh8 r8 r4 | % 21
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 22
  r4 wbh8 r8 wbh8 r8 r4 | % 23
  wbh8\! r8 r8 wbh8 r4 wbh8 r8 | % 24
  \break
  \mark \default cymc4->^\markup { \tiny \bold "Suspended cymbal" }\f r4 r2 | % 25
  cymr4 r4 r2 | % 26
  cymr4 r4 r2 | % 27
  r2 r4 cymr4 | % 28
  cymr1:32\> | % 29
  cymr4 r4 r2 | % 30
  cymr4^\markup { \italic "rit." } r4 r2 | % 31
  cymc1:32->^\markup { \tiny \bold "Cr." }\!\mp | % 32
 \bar "|." } }
 } }

\bookpart { \paper { system-system-spacing = #'((basic-distance . 11.5) (minimum-distance . 8) (padding . 1.5) (stretchability . 1)) } \header { title = "No. 79" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 79" number = "79" opus = "Suspended cymbal and Tambourine. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Hold the tambourine at an angle, strike it with your fingertips or the heel of your hand, and shake it for the long notes. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Allegro" 4 = 90 \mark \default cymr1:32^\markup { \tiny \bold "Suspended cymbal" }\mp | % 1
  cymr4 r4 r2 | % 2
  cymr4 r4 r2 | % 3
  r2 r4 cymr4 | % 4
  cymr1:32 | % 5
  cymr4 r4 r2 | % 6
  cymr4 r4 r2 | % 7
  r2 r4 cymr4 | % 8
  \break
  \mark \default tamb4->^\markup { \tiny \bold "Tambourine" } tamb4-> r4 tamb4-> | % 9
  r4 tamb4-> r4 tamb4-> | % 10
  r4 tamb4-> r4 tamb4-> | % 11
  tamb4 tamb4-> r4 tamb4-> | % 12
  tamb1:32\< | % 13
  tamb4-> tamb4 tamb4 tamb4 | % 14
  tamb4-> tamb4 tamb4 tamb4 | % 15
  tamb4->\! tamb4 tamb4 tamb4 | % 16
  \break
  \mark \default tri4->^\markup { \tiny \bold "Triangle" }\mf r4 r2 | % 17
  r4 tri4 r4 tri4 | % 18
  tri4-> r4 r2 | % 19
  tri4-> r4 r4 tri4:32 | % 20
  tri4->\< tri4 tri4 tri4 | % 21
  r4 tri4 r4 tri4 | % 22
  tri4-> tri4 tri4 tri4 | % 23
  tri4->\! tri4 tri4 tri4 | % 24
  \break
  \mark \default wbh4->^\markup { \tiny \bold "Wood block" }\f wbh8 r8 wbh8 r8 r4 | % 25
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 26
  r4 wbh8 r8 wbh8 r8 r4 | % 27
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 28
  wbh8\> r8 r8 wbh8 r4 wbh8 r8 | % 29
  r4 wbh8 r8 wbh8 r8 r4 | % 30
  wbh8^\markup { \italic "rit." } r8 r8 wbh8 r4 wbh8 r8 | % 31
  wbh4->\!\mp r4 r2 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 80" number = "80" opus = "Triangle and Tambourine. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Hold the tambourine at an angle, strike it with your fingertips or the heel of your hand, and shake it for the long notes. Play a steady two-step pulse, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Tempo di marcia" 4 = 108 \mark \default tri4->^\markup { \tiny \bold "Triangle" }\mf tri4 tri4 tri4 | % 1
  r4 tri4 r4 tri4 | % 2
  tri4-> tri4 tri4 tri4 | % 3
  tri4-> tri4 tri4 tri4 | % 4
  r4 tri4 r4 tri4 | % 5
  r4 tri4 r4 tri4 | % 6
  r4 tri4 r4 tri4 | % 7
  r4 tri4 r4 tri4 | % 8
  \break
  \mark \default tamb4->^\markup { \tiny \bold "Tambourine" }\f r4 r2 | % 9
  tamb4-> tamb4 tamb4 tamb4 | % 10
  tamb4-> tamb4 tamb4 tamb4 | % 11
  tamb4-> tamb4 tamb4 tamb4 | % 12
  tamb8->\< tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 | % 13
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 | % 14
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 | % 15
  tamb8->\! tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 | % 16
  \break
  \tempo "Più mosso" 4 = 116 \mark \default tri4->^\markup { \tiny \bold "Triangle" } tri4 tri4 tri4 | % 17
  r4 tri4 r4 tri4 | % 18
  tri4-> tri4 tri4 tri4 | % 19
  tri4-> tri4 tri4 tri4 | % 20
  r4 tri4\< r4 tri4 | % 21
  r4 tri4 r4 tri4 | % 22
  r4 tri4 r4 tri4 | % 23
  r4 tri4\! r4 tri4 | % 24
  \break
  \mark \default tri4->\ff tri4 tri4 tri4 | % 25
  r4 tri4 r4 tri4 | % 26
  tri4-> tri4 tri4 tri4 | % 27
  tri4-> tri4 tri4 tri4 | % 28
  r4 tri4\> r4 tri4 | % 29
  r4 tri4 r4 tri4 | % 30
  r4 tri4^\markup { \italic "rit." } r4 tri4 | % 31
  tri1:32->\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 81" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 81" number = "81" opus = "Shaker and Suspended cymbal. Keep the shaker small and quick: the accented notes come from a firmer push, and the rest are barely heard. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Play an even pulse that never rushes, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Allegretto" 4 = 86 \mark \default mar8->^\markup { \tiny \bold "Shaker" }\mf mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 1
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 2
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 3
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 4
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 5
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 6
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 7
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 8
  \break
  \mark \default cymc4->^\markup { \tiny \bold "Suspended cymbal" }\mp r4 r2 | % 9
  cymr4 r4 r2 | % 10
  cymr4 r4 r2 | % 11
  r2 r4 cymr4 | % 12
  cymr1:32\< | % 13
  cymr4 r4 r2 | % 14
  cymr4 r4 r2 | % 15
  r2 r4 cymr4\! | % 16
  \break
  \mark \default tamb4->^\markup { \tiny \bold "Tambourine" }\mf tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 | % 17
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 | % 18
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 | % 19
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 | % 20
  r4 tamb4->\< r4 tamb4-> | % 21
  r4 tamb4-> r4 tamb4-> | % 22
  r4 tamb4-> r4 tamb4-> | % 23
  tamb4\! tamb4-> r4 tamb4-> | % 24
  \break
  \mark \default cymc4->^\markup { \tiny \bold "Suspended cymbal" }\f r4 r2 | % 25
  cymr4 r4 r2 | % 26
  cymr4 r4 r2 | % 27
  r2 r4 cymr4 | % 28
  cymr1:32\> | % 29
  cymr4 r4 r2 | % 30
  cymr4^\markup { \italic "rit." } r4 r2 | % 31
  cymc1:32->^\markup { \tiny \bold "Cr." }\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 82" number = "82" opus = "Triangle and Tambourine. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Hold the tambourine at an angle, strike it with your fingertips or the heel of your hand, and shake it for the long notes. Play a gentle lilt on beats 2 and 3, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Allegro maestoso" 2 = 48 \mark \default tri4->^\markup { \tiny \bold "Triangle" }\f r4 r2 | % 1
  r4 tri4 r4 tri4 | % 2
  tri4-> r4 r2 | % 3
  tri4-> r4 r4 tri4:32 | % 4
  tri4-> tri4 tri4 tri4 | % 5
  r4 tri4 r4 tri4 | % 6
  tri4-> tri4 tri4 tri4 | % 7
  tri4-> tri4 tri4 tri4 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 48 \mark \default tri4->\mp r4 r4 | % 9
  r4 tri4 tri4 | % 10
  tri4-> r4 r4 | % 11
  tri4-> r4 tri4:32 | % 12
  tri4->\< tri4 tri4 | % 13
  r4 tri4 tri4 | % 14
  tri4-> tri4 tri4 | % 15
  tri4->\! tri4 tri4 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 2 = 51 \mark \default tri4->\f r4 r2 | % 17
  r4 tri4 r4 tri4 | % 18
  tri4-> r4 r2 | % 19
  tri4-> r4 r4 tri4:32 | % 20
  tri4->\< tri4 tri4 tri4 | % 21
  r4 tri4 r4 tri4 | % 22
  tri4-> tri4 tri4 tri4 | % 23
  tri4->\! tri4 tri4 tri4 | % 24
  \break
  \mark \default tamb4->^\markup { \tiny \bold "Tambourine" }\ff tamb4-> r4 tamb4-> | % 25
  r4 tamb4-> r4 tamb4-> | % 26
  r4 tamb4-> r4 tamb4-> | % 27
  tamb4 tamb4-> r4 tamb4-> | % 28
  tamb1:32\> | % 29
  tamb4-> tamb4 tamb4 tamb4 | % 30
  tamb4->^\markup { \italic "rit." } tamb4 tamb4 tamb4 | % 31
  tamb4:32->\!\mp r4 r2 | % 32
 \bar "|." } }
 } }

\bookpart { \paper { system-system-spacing = #'((basic-distance . 7) (minimum-distance . 4.5) (padding . 0.5) (stretchability . 0)) markup-system-spacing = #'((basic-distance . 3) (minimum-distance . 2) (padding . 0.3) (stretchability . 0)) score-markup-spacing = #'((basic-distance . 5) (minimum-distance . 3) (padding . 0.3) (stretchability . 0)) } \header { title = "No. 83" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 83" number = "83" opus = "Triangle and Shaker. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Keep the shaker small and quick: the accented notes come from a firmer push, and the rest are barely heard. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 3,2 5/4 \tempo "Moderato" 4 = 74 \mark \default tri2.->^\markup { \tiny \bold "Triangle" }\p tri2 | % 1
  r2 r4 tri2 | % 2
  tri2.-> tri2 | % 3
  tri2.-> tri2 | % 4
  r2 r4 tri2 | % 5
  r2 r4 tri2 | % 6
  r2 r4 tri2 | % 7
  r2 r4 tri2 | % 8
  \break
  \mark \default mar4->^\markup { \tiny \bold "Shaker" }\mp r4 r4 mar8 mar8 mar8 mar8 | % 9
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 10
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 11
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 12
  mar8->\< mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 13
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 14
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 15
  mar8->\! mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 16
  \break
  \mark \default mar4->\mf r4 r4 mar8 mar8 mar8 mar8 | % 17
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 18
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 19
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 20
  mar8->\< mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 21
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 22
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 23
  mar8->\! mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 24
  \break
  \mark \default tri2.->^\markup { \tiny \bold "Triangle" }\f tri2 | % 25
  r2 r4 tri2 | % 26
  tri2.-> tri2 | % 27
  tri2.-> tri2 | % 28
  r2 r4 tri2\> | % 29
  r2 r4 tri2 | % 30
  r2 r4 tri2^\markup { \italic "rit." } | % 31
  tri1:32->\!\mp tri4:32 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 84" number = "84" opus = "Suspended cymbal and Wood block. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Strike the wood block near the edge with a medium stick; play short, dry notes that never cover the melody. Play a light, even, off-beat dance, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Latin groove" 4 = 110 \mark \default cymr4^\markup { \tiny \bold "Suspended cymbal" }\mf cymr4 cymr4 cymr4 | % 1
  cymr4 cymr4 cymr4 cymr4 | % 2
  cymr4 cymr4 cymr4 cymr4 | % 3
  cymr4 cymr4 cymr4 cymr4 | % 4
  cymr4 cymr4 cymr4 cymr4 | % 5
  cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 | % 6
  cymr4 cymr4 cymr4 cymr4 | % 7
  cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 | % 8
  \break
  \mark \default wbh4->^\markup { \tiny \bold "Wood block" }\mp r8 wbh8 r4 wbh8 r8 | % 9
  r4 wbh8 r8 wbh8 r8 r4 | % 10
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 11
  r4 wbh8 r8 wbh8 r8 r4 | % 12
  r4 wbh8\< r8 wbh8 r8 r4 | % 13
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 14
  r4 wbh8 r8 wbh8 r8 r4 | % 15
  wbh8\! r8 r8 wbh8 r4 wbh8 r8 | % 16
  \break
  \tempo "Più mosso" 4 = 118 \mark \default mar4->^\markup { \tiny \bold "Shaker" }\mf mar8 mar8 mar8-> mar8 mar8 mar8 | % 17
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 18
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 19
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 20
  mar8->\< mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 21
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 22
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 23
  mar16->\! mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 24
  \break
  \mark \default cymc4->^\markup { \tiny \bold "Suspended cymbal" }\f cymr4 cymr4 cymr4 | % 25
  cymr4 cymr4 cymr4 cymr4 | % 26
  cymr4 cymr4 cymr4 cymr4 | % 27
  cymr4 cymr4 cymr4 cymr4 | % 28
  cymr4\> cymr4 cymr4 cymr4 | % 29
  cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 cymr8 | % 30
  cymr4^\markup { \italic "rit." } cymr4 cymr4 cymr4 | % 31
  cymc1:32->^\markup { \tiny \bold "Cr." }\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 85" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 85" number = "85" opus = "Triangle and Wood block. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Strike the wood block near the edge with a medium stick; play short, dry notes that never cover the melody. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 2/2 \tempo "Allegro" 4 = 100 \mark \default tri2->^\markup { \tiny \bold "Triangle" }\mp r2 | % 1
  r2 tri2 | % 2
  tri2-> r2 | % 3
  tri2-> tri2:32 | % 4
  tri2-> tri2 | % 5
  r2 tri2 | % 6
  tri2-> tri2 | % 7
  tri2-> tri2 | % 8
  \break
  \mark \default tri2-> r2 | % 9
  r2 tri2 | % 10
  tri2-> r2 | % 11
  tri2-> tri2:32 | % 12
  tri2->\< tri2 | % 13
  r2 tri2 | % 14
  tri2-> tri2 | % 15
  tri2->\! tri2 | % 16
  \break
  \mark \default wbh4->^\markup { \tiny \bold "Wood block" }\mf r4 wbh8 r8 r4 | % 17
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 18
  r4 wbh8 r8 wbh8 r8 r4 | % 19
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 20
  wbh8\< r8 r8 wbh8 r4 wbh8 r8 | % 21
  r4 wbh8 r8 wbh8 r8 r4 | % 22
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 23
  r4 wbh8\! r8 wbh8 r8 r4 | % 24
  \break
  \mark \default mar4->^\markup { \tiny \bold "Shaker" }\f r4 mar8 mar8 mar8 mar8 | % 25
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 26
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 27
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 28
  mar8->\> mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 29
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 30
  mar8->^\markup { \italic "rit." } mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 31
  mar4->\!\mp r4 r2 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 86" number = "86" opus = "Triangle and Suspended cymbal. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 12/8 \tempo "Andante" 4. = 36 \mark \default tri4.->^\markup { \tiny \bold "Triangle" }\pp tri4. tri4. tri4. | % 1
  r4. tri4. r4. tri4. | % 2
  tri4.-> tri4. tri4. tri4. | % 3
  tri4.-> tri4. tri4. tri4. | % 4
  r4. tri4. r4. tri4. | % 5
  r4. tri4. r4. tri4. | % 6
  r4. tri4. r4. tri4. | % 7
  r4. tri4. r4. tri4. | % 8
  \break
  \mark \default cymc4.->^\markup { \tiny \bold "Suspended cymbal" }\p r4. r4. r4. | % 9
  cymr4. r4. r4. r4. | % 10
  cymr4. r4. r4. r4. | % 11
  r4. r4. r4. cymr4. | % 12
  cymr1.:32\< | % 13
  cymr4. r4. r4. r4. | % 14
  cymr4. r4. r4. r4. | % 15
  r4. r4. r4. cymr4.\! | % 16
  \break
  \tempo "Più mosso" 4. = 38 \mark \default tri4.->^\markup { \tiny \bold "Triangle" }\mp tri4. tri4. tri4. | % 17
  r4. tri4. r4. tri4. | % 18
  tri4.-> tri4. tri4. tri4. | % 19
  tri4.-> tri4. tri4. tri4. | % 20
  r4. tri4.\< r4. tri4. | % 21
  r4. tri4. r4. tri4. | % 22
  r4. tri4. r4. tri4. | % 23
  r4. tri4.\! r4. tri4. | % 24
  \break
  \mark \default tri4.->\p tri4. tri4. tri4. | % 25
  r4. tri4. r4. tri4. | % 26
  tri4.-> tri4. tri4. tri4. | % 27
  tri4.-> tri4. tri4. tri4. | % 28
  r4. tri4.\> r4. tri4. | % 29
  r4. tri4. r4. tri4. | % 30
  r4. tri4.^\markup { \italic "rit." } r4. tri4. | % 31
  tri1.:32->\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 87" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 87" number = "87" opus = "Suspended cymbal. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Play a steady two-step pulse, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 2/2 \tempo "March" 4 = 106 \mark \default cymr2^\markup { \tiny \bold "Suspended cymbal" }\mf cymr2 | % 1
  cymr2 cymr2 | % 2
  cymr2 cymr2 | % 3
  cymr2 cymr2 | % 4
  cymr2 cymr2 | % 5
  cymr2 cymr2 | % 6
  cymr2 cymr2 | % 7
  cymr2 cymr2 | % 8
  \break
  \mark \default cymc2->^\markup { \tiny \bold "Cr." }\f cymr2 | % 9
  cymr2 cymr2 | % 10
  cymr2 cymr2 | % 11
  cymr2 cymr2 | % 12
  cymr2\< cymr2 | % 13
  cymr2 cymr2 | % 14
  cymr2 cymr2 | % 15
  cymr2\! cymr2 | % 16
  \break
  \mark \default cymc2->^\markup { \tiny \bold "Cr." } cymr2 | % 17
  cymr2 cymr2 | % 18
  cymr2 cymr2 | % 19
  cymr2 cymr2 | % 20
  cymr2\< cymr2 | % 21
  cymr2 cymr2 | % 22
  cymr2 cymr2 | % 23
  cymr2\! cymr2 | % 24
  \break
  \mark \default cymc2->^\markup { \tiny \bold "Cr." }\ff cymr2 | % 25
  cymr2 cymr2 | % 26
  cymr2 cymr2 | % 27
  cymr2 cymr2 | % 28
  cymr2\> cymr2 | % 29
  cymr2 cymr2 | % 30
  cymr2^\markup { \italic "rit." } cymr2 | % 31
  cymc1:32->^\markup { \tiny \bold "Cr." }\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 88" number = "88" opus = "Suspended cymbal and Wood block. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Strike the wood block near the edge with a medium stick; play short, dry notes that never cover the melody. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 3/4 \tempo "Andante" 4 = 58 \mark \default cymr2.:32^\markup { \tiny \bold "Suspended cymbal" }\p | % 1
  cymr4 r4 r4 | % 2
  cymr4 r4 r4 | % 3
  r2 cymr4 | % 4
  cymr2.:32 | % 5
  cymr4 r4 r4 | % 6
  cymr4 r4 r4 | % 7
  r2 cymr4 | % 8
  \break
  \mark \default wbh4->^\markup { \tiny \bold "Wood block" }\mp wbh4 r4 | % 9
  wbh4 wbh4 wbh4 | % 10
  r4 wbh4 r4 | % 11
  wbh4 wbh4 wbh4 | % 12
  wbh4\< wbh4 wbh4 | % 13
  r4 wbh4 r4 | % 14
  wbh4 wbh4 wbh4 | % 15
  r4 wbh4\! r4 | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default tri4->^\markup { \tiny \bold "Triangle" }\mf r4 r4 | % 17
  r4 tri4 tri4 | % 18
  tri4-> r4 r4 | % 19
  tri4-> r4 tri4:32 | % 20
  tri4->\< tri4 tri4 | % 21
  r4 tri4 tri4 | % 22
  tri4-> tri4 tri4 | % 23
  tri4->\! tri4 tri4 | % 24
  \break
  \mark \default tri4->\f r4 r4 | % 25
  r4 tri4 tri4 | % 26
  tri4-> r4 r4 | % 27
  tri4-> r4 tri4:32 | % 28
  tri4->\> tri4 tri4 | % 29
  r4 tri4 tri4 | % 30
  tri4->^\markup { \italic "rit." } tri4 tri4 | % 31
  tri2.:32->\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 89" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 89" number = "89" opus = "Triangle and Wood block. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Strike the wood block near the edge with a medium stick; play short, dry notes that never cover the melody. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 2/2 \tempo "Allegretto" 4 = 84 \mark \default tri2->^\markup { \tiny \bold "Triangle" }\mp tri2 | % 1
  r2 tri2 | % 2
  tri2-> tri2 | % 3
  tri2-> tri2 | % 4
  r2 tri2 | % 5
  r2 tri2 | % 6
  r2 tri2 | % 7
  r2 tri2 | % 8
  \break
  \mark \default wbh4->^\markup { \tiny \bold "Wood block" } r4 r4 wbh8 r8 | % 9
  r4 wbh8 r8 wbh8 r8 r4 | % 10
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 11
  r4 wbh8 r8 wbh8 r8 r4 | % 12
  wbh8\< r8 r8 wbh8 r4 wbh8 r8 | % 13
  r4 wbh8 r8 wbh8 r8 r4 | % 14
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 15
  r4 wbh8\! r8 wbh8 r8 r4 | % 16
  \break
  \mark \default tri2->^\markup { \tiny \bold "Triangle" }\mf tri2 | % 17
  r2 tri2 | % 18
  tri2-> tri2 | % 19
  tri2-> tri2 | % 20
  r2 tri2\< | % 21
  r2 tri2 | % 22
  r2 tri2 | % 23
  r2 tri2\! | % 24
  \break
  \mark \default wbh4->^\markup { \tiny \bold "Wood block" }\f r4 r4 wbh8 r8 | % 25
  r4 wbh8 r8 wbh8 r8 r4 | % 26
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 27
  r4 wbh8 r8 wbh8 r8 r4 | % 28
  wbh8\> r8 r8 wbh8 r4 wbh8 r8 | % 29
  r4 wbh8 r8 wbh8 r8 r4 | % 30
  wbh8^\markup { \italic "rit." } r8 r8 wbh8 r4 wbh8 r8 | % 31
  wbh4->\!\mp r4 r2 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 90" number = "90" opus = "Ride cymbal. Play the swing ride pattern: a quarter on 1, then 2 and the 'and' of 2 together, a quarter on 3, then 4 and the 'and' of 4; the pairs are swung (long-short), and the crash marked Cr. replaces the ride on the downbeat. Play a light, rolling pulse (swing the eighth notes), and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Medium swing" 4 = 104 \mark \default cymr4^\markup { \tiny \bold "Ride cymbal" }\mf cymr8 cymr8 cymr4 cymr8 cymr8 | % 1
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 2
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 3
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 4
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 5
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 6
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 7
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 8
  \break
  \mark \default cymc4->^\markup { \tiny \bold "Cr." }\mp cymr8 cymr8 cymr4 cymr8 cymr8 | % 9
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 10
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 11
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 12
  cymr4\< cymr8 cymr8 cymr4 cymr8 cymr8 | % 13
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 14
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 15
  cymr4\! cymr8 cymr8 cymr4 cymr8 cymr8 | % 16
  \break
  \tempo "Più mosso" 4 = 112 \mark \default cymc4->^\markup { \tiny \bold "Cr." }\f cymr8 cymr8 cymr4 cymr8 cymr8 | % 17
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 18
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 19
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 20
  cymr4\< cymr8 cymr8 cymr4 cymr8 cymr8 | % 21
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 22
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 23
  cymr4\! cymr8 cymr8 cymr4 cymr8 cymr8 | % 24
  \break
  \mark \default cymc4->^\markup { \tiny \bold "Cr." }\mf cymr8 cymr8 cymr4 cymr8 cymr8 | % 25
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 26
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 27
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 28
  cymr4\> cymr8 cymr8 cymr4 cymr8 cymr8 | % 29
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 30
  cymr4^\markup { \italic "rit." } cymr8 cymr8 cymr4 cymr8 cymr8 | % 31
  cymc4->^\markup { \tiny \bold "Cr." }\!\mp r4 r2 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 91" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 91" number = "91" opus = "Tambourine and Wood block. Hold the tambourine at an angle, strike it with your fingertips or the heel of your hand, and shake it for the long notes. Strike the wood block near the edge with a medium stick; play short, dry notes that never cover the melody. Play a light, even, off-beat dance, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Bossa nova" 4 = 108 \mark \default r4 tamb4->^\markup { \tiny \bold "Tambourine" }\mf r4 tamb4-> | % 1
  r4 tamb4-> r4 tamb4-> | % 2
  r4 tamb4-> r4 tamb4-> | % 3
  tamb4 tamb4-> r4 tamb4-> | % 4
  tamb1:32 | % 5
  tamb4-> tamb4 tamb4 tamb4 | % 6
  tamb4-> tamb4 tamb4 tamb4 | % 7
  tamb4-> tamb4 tamb4 tamb4 | % 8
  \break
  \mark \default tamb4->\mp tamb4-> r4 tamb4-> | % 9
  r4 tamb4-> r4 tamb4-> | % 10
  r4 tamb4-> r4 tamb4-> | % 11
  tamb4 tamb4-> r4 tamb4-> | % 12
  tamb1:32\< | % 13
  tamb4-> tamb4 tamb4 tamb4 | % 14
  tamb4-> tamb4 tamb4 tamb4 | % 15
  tamb4->\! tamb4 tamb4 tamb4 | % 16
  \break
  \mark \default tamb4->\mf tamb4-> r4 tamb4-> | % 17
  r4 tamb4-> r4 tamb4-> | % 18
  r4 tamb4-> r4 tamb4-> | % 19
  tamb4 tamb4-> r4 tamb4-> | % 20
  tamb1:32\< | % 21
  tamb4-> tamb4 tamb4 tamb4 | % 22
  tamb4-> tamb4 tamb4 tamb4 | % 23
  tamb4->\! tamb4 tamb4 tamb4 | % 24
  \break
  \mark \default wbh4->^\markup { \tiny \bold "Wood block" }\f wbh8 r8 wbh8 r8 r4 | % 25
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 26
  r4 wbh8 r8 wbh8 r8 r4 | % 27
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 28
  wbh8\> r8 r8 wbh8 r4 wbh8 r8 | % 29
  r4 wbh8 r8 wbh8 r8 r4 | % 30
  wbh8^\markup { \italic "rit." } r8 r8 wbh8 r4 wbh8 r8 | % 31
  wbh4->\!\mp r4 r2 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 92" number = "92" opus = "Shaker and Triangle. Keep the shaker small and quick: the accented notes come from a firmer push, and the rest are barely heard. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Play a steady backbeat, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Straight eighths" 4 = 110 \mark \default mar8->^\markup { \tiny \bold "Shaker" }\mf mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 1
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 2
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 3
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 4
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 5
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 6
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 7
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 110 \mark \default tri4->^\markup { \tiny \bold "Triangle" }\mp tri4 tri4 | % 9
  r4 tri4 tri4 | % 10
  tri4-> tri4 tri4 | % 11
  tri4-> tri4 tri4 | % 12
  r4 tri4\< tri4 | % 13
  r4 tri4 tri4 | % 14
  r4 tri4 tri4 | % 15
  r4 tri4\! tri4 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 118 \mark \default cymc4->^\markup { \tiny \bold "Suspended cymbal" }\f r4 cymr2 | % 17
  cymr2 cymr2 | % 18
  cymr2 cymr2 | % 19
  cymr2 cymr2 | % 20
  cymr4\< cymr4 cymr4 cymr4 | % 21
  cymr4 cymr4 cymr4 cymr4 | % 22
  cymr4 cymr4 cymr4 cymr4 | % 23
  cymr4\! cymr4 cymr4 cymr4 | % 24
  \break
  \mark \default mar4->^\markup { \tiny \bold "Shaker" }\ff mar8 mar8 mar8-> mar8 mar8 mar8 | % 25
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 26
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 27
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 28
  mar8->\> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 29
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 30
  mar8->^\markup { \italic "rit." } mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 31
  mar4->\!\mp r4 r2 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 93" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 93" number = "93" opus = "Suspended cymbal and Triangle. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Adagio" 4 = 72 \mark \default cymr1:32^\markup { \tiny \bold "Suspended cymbal" }\p | % 1
  cymr4 r4 r2 | % 2
  cymr4 r4 r2 | % 3
  r2 r4 cymr4 | % 4
  cymr1:32 | % 5
  cymr4 r4 r2 | % 6
  cymr4 r4 r2 | % 7
  r2 r4 cymr4 | % 8
  \break
  \mark \default tri4->^\markup { \tiny \bold "Triangle" }\mp tri4 r4 tri4 | % 9
  r4 tri4 r4 tri4 | % 10
  r4 tri4 r4 tri4 | % 11
  r4 tri4 r4 tri4 | % 12
  tri4->\< r4 r2 | % 13
  r4 tri4 r4 tri4 | % 14
  tri4-> r4 r2 | % 15
  tri4->\! r4 r4 tri4:32 | % 16
  \break
  \mark \default tamb4->^\markup { \tiny \bold "Tambourine" }\mf tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 | % 17
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 | % 18
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 | % 19
  tamb8-> tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 tamb8 | % 20
  r4 tamb4->\< r4 tamb4-> | % 21
  r4 tamb4-> r4 tamb4-> | % 22
  r4 tamb4-> r4 tamb4-> | % 23
  tamb4\! tamb4-> r4 tamb4-> | % 24
  \break
  \mark \default wbh4->^\markup { \tiny \bold "Wood block" }\f r8 wbh8 r4 wbh8 r8 | % 25
  r4 wbh8 r8 wbh8 r8 r4 | % 26
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 27
  r4 wbh8 r8 wbh8 r8 r4 | % 28
  r4 wbh8\> r8 wbh8 r8 r4 | % 29
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 30
  r4 wbh8^\markup { \italic "rit." } r8 wbh8 r8 r4 | % 31
  wbh4->\!\mp r4 r2 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 94" number = "94" opus = "Triangle and Tambourine. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Hold the tambourine at an angle, strike it with your fingertips or the heel of your hand, and shake it for the long notes. Play a steady two-step pulse, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 2/4 \tempo "Alla marcia" 4 = 102 \mark \default tri4->^\markup { \tiny \bold "Triangle" }\mf r4 | % 1
  r4 tri4 | % 2
  tri4-> r4 | % 3
  tri4-> tri4:32 | % 4
  tri4-> tri4 | % 5
  r4 tri4 | % 6
  tri4-> tri4 | % 7
  tri4-> tri4 | % 8
  \break
  \mark \default tri4->\f r4 | % 9
  r4 tri4 | % 10
  tri4-> r4 | % 11
  tri4-> tri4:32 | % 12
  tri4->\< tri4 | % 13
  r4 tri4 | % 14
  tri4-> tri4 | % 15
  tri4->\! tri4 | % 16
  \break
  \tempo "Più mosso" 4 = 110 \mark \default tamb4->^\markup { \tiny \bold "Tambourine" } tamb4-> | % 17
  tamb4-> tamb4-> | % 18
  tamb4-> tamb4-> | % 19
  tamb4-> tamb4-> | % 20
  tamb2:32\< | % 21
  tamb4-> tamb4 | % 22
  tamb4-> tamb4 | % 23
  tamb4->\! tamb4 | % 24
  \break
  \mark \default tri4->^\markup { \tiny \bold "Triangle" }\ff r4 | % 25
  r4 tri4 | % 26
  tri4-> r4 | % 27
  tri4-> tri4:32 | % 28
  tri4->\> tri4 | % 29
  r4 tri4 | % 30
  tri4->^\markup { \italic "rit." } tri4 | % 31
  tri2:32->\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 95" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 95" number = "95" opus = "Suspended cymbal and Shaker. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Keep the shaker small and quick: the accented notes come from a firmer push, and the rest are barely heard. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Allegretto" 4 = 100 \mark \default cymr1:32^\markup { \tiny \bold "Suspended cymbal" }\mp | % 1
  cymr4 r4 r2 | % 2
  cymr4 r4 r2 | % 3
  r2 r4 cymr4 | % 4
  cymr1:32 | % 5
  cymr4 r4 r2 | % 6
  cymr4 r4 r2 | % 7
  r2 r4 cymr4 | % 8
  \break
  \mark \default mar4->^\markup { \tiny \bold "Shaker" } mar8 mar8 mar8-> mar8 mar8 mar8 | % 9
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 10
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 11
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 12
  mar8->\< mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 13
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 14
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 15
  mar16->\! mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 16
  \break
  \mark \default wbh4->^\markup { \tiny \bold "Wood block" }\mf r8 wbh8 r4 wbh8 r8 | % 17
  r4 wbh8 r8 wbh8 r8 r4 | % 18
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 19
  r4 wbh8 r8 wbh8 r8 r4 | % 20
  wbh8\< r8 r8 wbh8 r4 wbh8 r8 | % 21
  r4 wbh8 r8 wbh8 r8 r4 | % 22
  wbh8 r8 r8 wbh8 r4 wbh8 r8 | % 23
  r4 wbh8\! r8 wbh8 r8 r4 | % 24
  \break
  \mark \default cymc4->^\markup { \tiny \bold "Suspended cymbal" }\f r4 r2 | % 25
  cymr4 r4 r2 | % 26
  cymr4 r4 r2 | % 27
  r2 r4 cymr4 | % 28
  cymr1:32\> | % 29
  cymr4 r4 r2 | % 30
  cymr4^\markup { \italic "rit." } r4 r2 | % 31
  cymc1:32->^\markup { \tiny \bold "Cr." }\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 96" number = "96" opus = "Triangle and Suspended cymbal. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Play a bouncy, dancing pulse, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 12/8 \tempo "Jig tempo" 4. = 46 \mark \default r4. tri4.^\markup { \tiny \bold "Triangle" }\mf r4. tri4. | % 1
  r4. tri4. r4. tri4. | % 2
  r4. tri4. r4. tri4. | % 3
  r4. tri4. r4. tri4. | % 4
  tri4.-> r4. r4. r4. | % 5
  r4. tri4. r4. tri4. | % 6
  tri4.-> r4. r4. r4. | % 7
  tri4.-> r4. r4. tri4.:32 | % 8
  \break
  \mark \default cymc4.->^\markup { \tiny \bold "Suspended cymbal" }\mp r4. r4. r4. | % 9
  cymr4. r4. r4. r4. | % 10
  cymr4. r4. r4. r4. | % 11
  r4. r4. r4. cymr4. | % 12
  cymr1.:32\< | % 13
  cymr4. r4. r4. r4. | % 14
  cymr4. r4. r4. r4. | % 15
  r4. r4. r4. cymr4.\! | % 16
  \break
  \tempo "Più mosso" 4. = 49 \mark \default tri4.->^\markup { \tiny \bold "Triangle" }\f tri4. r4. tri4. | % 17
  r4. tri4. r4. tri4. | % 18
  r4. tri4. r4. tri4. | % 19
  r4. tri4. r4. tri4. | % 20
  tri4.->\< r4. r4. r4. | % 21
  r4. tri4. r4. tri4. | % 22
  tri4.-> r4. r4. r4. | % 23
  tri4.->\! r4. r4. tri4.:32 | % 24
  \break
  \mark \default tri4.->\mf tri4. r4. tri4. | % 25
  r4. tri4. r4. tri4. | % 26
  r4. tri4. r4. tri4. | % 27
  r4. tri4. r4. tri4. | % 28
  tri4.->\> r4. r4. r4. | % 29
  r4. tri4. r4. tri4. | % 30
  tri4.->^\markup { \italic "rit." } r4. r4. r4. | % 31
  tri1.:32->\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 97" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 97" number = "97" opus = "Ride cymbal. Play the swing ride pattern: a quarter on 1, then 2 and the 'and' of 2 together, a quarter on 3, then 4 and the 'and' of 4; the pairs are swung (long-short), and the crash marked Cr. replaces the ride on the downbeat. Play a light, rolling pulse (swing the eighth notes), and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Easy swing" 4 = 112 \mark \default cymr4^\markup { \tiny \bold "Ride cymbal" }\mf cymr8 cymr8 cymr4 cymr8 cymr8 | % 1
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 2
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 3
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 4
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 5
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 6
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 7
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 8
  \break
  \mark \default cymc4->^\markup { \tiny \bold "Cr." }\mp cymr8 cymr8 cymr4 cymr8 cymr8 | % 9
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 10
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 11
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 12
  cymr4\< cymr8 cymr8 cymr4 cymr8 cymr8 | % 13
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 14
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 15
  cymr4\! cymr8 cymr8 cymr4 cymr8 cymr8 | % 16
  \break
  \mark \default cymc4->^\markup { \tiny \bold "Cr." }\f cymr8 cymr8 cymr4 cymr8 cymr8 | % 17
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 18
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 19
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 20
  cymr4\< cymr8 cymr8 cymr4 cymr8 cymr8 | % 21
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 22
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 23
  cymr4\! cymr8 cymr8 cymr4 cymr8 cymr8 | % 24
  \break
  \mark \default cymc4->^\markup { \tiny \bold "Cr." }\mf cymr8 cymr8 cymr4 cymr8 cymr8 | % 25
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 26
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 27
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 28
  cymr4\> cymr8 cymr8 cymr4 cymr8 cymr8 | % 29
  cymr4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 30
  cymr4^\markup { \italic "rit." } cymr8 cymr8 cymr4 cymr8 cymr8 | % 31
  cymc4->^\markup { \tiny \bold "Cr." }\!\mp r4 r2 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 98" number = "98" opus = "Suspended cymbal and Shaker. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Keep the shaker small and quick: the accented notes come from a firmer push, and the rest are barely heard. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 3,2 5/4 \tempo "Moderato" 4 = 66 \mark \default cymr1:32^\markup { \tiny \bold "Suspended cymbal" }\p cymr4:32^\markup { \tiny \bold "Suspended cymbal" } | % 1
  cymr2. r4 r4 | % 2
  cymr2. r4 r4 | % 3
  r2 r4 cymr2 | % 4
  cymr1:32 cymr4:32 | % 5
  cymr2. r4 r4 | % 6
  cymr2. r4 r4 | % 7
  r2 r4 cymr2 | % 8
  \break
  \mark \default mar4->^\markup { \tiny \bold "Shaker" }\mp r4 r4 mar8 mar8 mar8 mar8 | % 9
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 10
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 11
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 12
  mar8->\< mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 13
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 14
  mar8-> mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 15
  mar8->\! mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 mar8 | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default wbh4->^\markup { \tiny \bold "Wood block" }\mf r4 r2 r4 | % 17
  r4 wbh4 r2 r4 | % 18
  wbh4 wbh4 r2 r4 | % 19
  r4 wbh4 r2 r4 | % 20
  wbh4\< wbh4 r2 r4 | % 21
  r4 wbh4 r2 r4 | % 22
  wbh4 wbh4 r2 r4 | % 23
  r4 wbh4\! r2 r4 | % 24
  \break
  \mark \default wbh4->\f r4 r2 r4 | % 25
  r4 wbh4 r2 r4 | % 26
  wbh4 wbh4 r2 r4 | % 27
  r4 wbh4 r2 r4 | % 28
  wbh4\> wbh4 r2 r4 | % 29
  r4 wbh4 r2 r4 | % 30
  wbh4^\markup { \italic "rit." } wbh4 r2 r4 | % 31
  wbh4->\!\mp r4 r2 r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 99" instrument = \markup { Auxiliary Percussion — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 99" number = "99" opus = "Triangle and Suspended cymbal. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound. Play quiet, long strokes under the melody, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Moderato" 4 = 82 \mark \default r4 tri4^\markup { \tiny \bold "Triangle" }\mp r4 tri4 | % 1
  r4 tri4 r4 tri4 | % 2
  r4 tri4 r4 tri4 | % 3
  r4 tri4 r4 tri4 | % 4
  tri4-> r4 r2 | % 5
  r4 tri4 r4 tri4 | % 6
  tri4-> r4 r2 | % 7
  tri4-> r4 r4 tri4:32 | % 8
  \break
  \mark \default tri4-> tri4 r4 tri4 | % 9
  r4 tri4 r4 tri4 | % 10
  r4 tri4 r4 tri4 | % 11
  r4 tri4 r4 tri4 | % 12
  tri4->\< r4 r2 | % 13
  r4 tri4 r4 tri4 | % 14
  tri4-> r4 r2 | % 15
  tri4->\! r4 r4 tri4:32 | % 16
  \break
  \mark \default tri4->\mf tri4 r4 tri4 | % 17
  r4 tri4 r4 tri4 | % 18
  r4 tri4 r4 tri4 | % 19
  r4 tri4 r4 tri4 | % 20
  tri4->\< r4 r2 | % 21
  r4 tri4 r4 tri4 | % 22
  tri4-> r4 r2 | % 23
  tri4->\! r4 r4 tri4:32 | % 24
  \break
  \mark \default cymc4->^\markup { \tiny \bold "Suspended cymbal" }\f r4 r2 | % 25
  cymr4 r4 r2 | % 26
  cymr4 r4 r2 | % 27
  r2 r4 cymr4 | % 28
  cymr1:32\> | % 29
  cymr4 r4 r2 | % 30
  cymr4^\markup { \italic "rit." } r4 r2 | % 31
  cymc1:32->^\markup { \tiny \bold "Cr." }\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 100" number = "100" opus = "Triangle and Tambourine. Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even. Hold the tambourine at an angle, strike it with your fingertips or the heel of your hand, and shake it for the long notes. Play a steady two-step pulse, and listen so that you add colour without covering the melody." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(0) drumStyleTable = #(alist->hash-table '((crashcymbal cross #f 0) (ridecymbal cross #f 0) (triangle triangle #f 0) (tambourine xcircle #f 0) (maracas cross #f 0) (hiwoodblock default #f 0))) } \drummode { \compressMMRests { \time 4/4 \tempo "Allegro maestoso" 2 = 50 \mark \default tri4->^\markup { \tiny \bold "Triangle" }\f r4 r2 | % 1
  r4 tri4 r4 tri4 | % 2
  tri4-> r4 r2 | % 3
  tri4-> r4 r4 tri4:32 | % 4
  tri4-> tri4 tri4 tri4 | % 5
  r4 tri4 r4 tri4 | % 6
  tri4-> tri4 tri4 tri4 | % 7
  tri4-> tri4 tri4 tri4 | % 8
  \break
  \mark \default tamb4->^\markup { \tiny \bold "Tambourine" }\mp tamb4-> r4 tamb4-> | % 9
  r4 tamb4-> r4 tamb4-> | % 10
  r4 tamb4-> r4 tamb4-> | % 11
  tamb4 tamb4-> r4 tamb4-> | % 12
  tamb1:32\< | % 13
  tamb4-> tamb4 tamb4 tamb4 | % 14
  tamb4-> tamb4 tamb4 tamb4 | % 15
  tamb4->\! tamb4 tamb4 tamb4 | % 16
  \break
  \tempo "Più mosso" 2 = 54 \mark \default mar4->^\markup { \tiny \bold "Shaker" }\f mar8 mar8 mar8-> mar8 mar8 mar8 | % 17
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 18
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 19
  mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 20
  mar8->\< mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 21
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 22
  mar8-> mar8 mar8 mar8 mar8-> mar8 mar8 mar8 | % 23
  mar16->\! mar16 mar16 mar16 mar16 mar16 mar16 mar16 mar16-> mar16 mar16 mar16 mar16 mar16 mar16 mar16 | % 24
  \break
  \mark \default tri4->^\markup { \tiny \bold "Triangle" }\ff r4 r2 | % 25
  r4 tri4 r4 tri4 | % 26
  tri4-> r4 r2 | % 27
  tri4-> r4 r4 tri4:32 | % 28
  tri4->\> tri4 tri4 tri4 | % 29
  r4 tri4 r4 tri4 | % 30
  tri4->^\markup { \italic "rit." } tri4 tri4 tri4 | % 31
  tri1:32->\!\mp | % 32
 \bar "|." } }
 } }

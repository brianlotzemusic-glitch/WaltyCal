\version "2.24.3"
#(set-global-staff-size 15)

\paper { paper-width = 8.5\in paper-height = 11\in left-margin = 0.55\in right-margin = 0.55\in top-margin = 0.45\in bottom-margin = 0.5\in
  indent = 0.95\cm ragged-right = ##f ragged-bottom = ##t ragged-last-bottom = ##t page-breaking = #ly:minimal-breaking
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

\bookpart {  \header { title = "No. 1" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 1" number = "1" opus = "Snare: a light, rolling pulse (swing the eighth notes). This example features a flam: a quiet grace note played from a low stick just before the main note, which comes from a high stick; the two sounds are almost together. Bass drum: feather the beats, very light." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Easy swing" 4 = 126 \mark \default r4 sn4 r4 sn4 | % 1
  r4 sn4 r4 sn4 | % 2
  r4 sn4 r4 sn4-> | % 3
  r4 sn4 \tuplet 3/2 { sn4^\markup { \tiny "R" } sn4^\markup { \tiny "L" } sn4->^\markup { \tiny "R" } } | % 4
  r4 sn4 r4 sn4 | % 5
  r4 sn4 r4 sn4 | % 6
  r4 sn4 r4 sn4-> | % 7
  r4 sn4 r4 \tuplet 3/2 { sn8^\markup { \tiny "R" } sn8^\markup { \tiny "L" } sn8->^\markup { \tiny "R" } } | % 8
  \break
  \mark \default r4 sn4 r4 sn4 | % 9
  r4 sn4 r4 sn4 | % 10
  r4 sn4 r4 sn4-> | % 11
  r4 sn4 r4 \tuplet 3/2 { sn8^\markup { \tiny "R" } sn8^\markup { \tiny "L" } sn8->^\markup { \tiny "R" } } | % 12
  r4 sn4 r4 sn4 | % 13
  r4 sn4 r4 sn4 | % 14
  r4 sn4 r4 sn4-> | % 15
  r4 sn4 \tuplet 3/2 { sn8^\markup { \tiny "R" } sn8^\markup { \tiny "L" } sn8^\markup { \tiny "R" } } sn4->^\markup { \tiny "L" } | % 16
  \break
  \mark \default r4 sn4 r4 sn4 | % 17
  r4 sn4 r4 sn4 | % 18
  r4 sn4 r4 sn4-> | % 19
  r4 sn4 \tuplet 3/2 { sn8^\markup { \tiny "R" } sn8^\markup { \tiny "L" } sn8^\markup { \tiny "R" } } sn4->^\markup { \tiny "L" } | % 20
  r4 sn4 r4 sn4 | % 21
  r4 sn4 r4 sn4 | % 22
  r4 sn4 r4 sn4-> | % 23
  r4 sn4 \tuplet 3/2 { sn4^\markup { \tiny "R" } sn4^\markup { \tiny "L" } sn4->^\markup { \tiny "R" } } | % 24
  \break
  \mark \default r4 sn4 r4 sn4 | % 25
  r4 sn4 r4 sn4 | % 26
  r4 sn4 r4 sn4-> | % 27
  r4 sn4 \tuplet 3/2 { sn4^\markup { \tiny "R" } sn4^\markup { \tiny "L" } sn4->^\markup { \tiny "R" } } | % 28
  r4 sn4 r4 sn4 | % 29
  r4 sn4 r4 sn4 | % 30
  r4 sn4 r4 sn4-> | % 31
  \acciaccatura sn8 sn4-> r4 r2 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 bd4 bd4 bd4 bd4 | % 1
  bd4 bd4 bd4 bd4 | % 2
  bd4 bd4 bd4 bd4 | % 3
  bd4 bd4 bd4 bd4 | % 4
  bd4 bd4 bd4 bd4 | % 5
  bd4 bd4 bd4 bd4 | % 6
  bd4 bd4 bd4 bd4 | % 7
  bd4 bd4 bd4 bd4 | % 8
  
  bd4 bd4 bd4 bd4 | % 9
  bd4 bd4 bd4 bd4 | % 10
  bd4 bd4 bd4 bd4 | % 11
  bd4 bd4 bd4 bd4 | % 12
  bd4 bd4 bd4 bd4 | % 13
  bd4 bd4 bd4 bd4 | % 14
  bd4 bd4 bd4 bd4 | % 15
  bd4 bd4 bd4 bd4 | % 16
  
  bd4 bd4 bd4 bd4 | % 17
  bd4 bd4 bd4 bd4 | % 18
  bd4 bd4 bd4 bd4 | % 19
  bd4 bd4 bd4 bd4 | % 20
  bd4 bd4 bd4 bd4 | % 21
  bd4 bd4 bd4 bd4 | % 22
  bd4 bd4 bd4 bd4 | % 23
  bd4 bd4 bd4 bd4 | % 24
  
  bd4 bd4 bd4 bd4 | % 25
  bd4 bd4 bd4 bd4 | % 26
  bd4 bd4 bd4 bd4 | % 27
  bd4 bd4 bd4 bd4 | % 28
  bd4 bd4 bd4 bd4 | % 29
  bd4 bd4 bd4 bd4 | % 30
  bd4 bd4 bd4 bd4 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1\mf
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\mf
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 }
\score { \header { piece = "No. 2" number = "2" opus = "Snare: a gentle lilt on beats 2 and 3. This example features a flam: a quiet grace note played from a low stick just before the main note, which comes from a high stick; the two sounds are almost together. It also uses a 7-stroke roll and a smooth, closed (buzz) roll. Bass drum: soft and round on beat 1 of every bar." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 3/4 \tempo "Tempo di valse" 4 = 114 \mark \default r4 sn4-> sn8 sn8 | % 1
  r4 sn4 sn4 | % 2
  sn4 sn4 sn4 | % 3
  r4 \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 4
  sn4-> r4 sn8 sn8 | % 5
  r4 sn8 sn8 sn4-> | % 6
  sn8 sn8 sn4 sn4-> | % 7
  sn4-> \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 8
  \break
  \mark \default r4 sn4 sn4 | % 9
  r4 sn4-> sn8 sn8 | % 10
  r4 sn4 sn4 | % 11
  sn8 sn8 \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 12
  r4 sn4 sn4 | % 13
  sn4-> r4 sn8 sn8 | % 14
  r4 sn8 sn8 sn4-> | % 15
  r8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn4->^\markup { \tiny "R" } | % 16
  \break
  \tempo "Più mosso" 4 = 123 \mark \default r4 sn4 sn4 | % 17
  r4 sn4-> sn8 sn8 | % 18
  sn4-> r4 sn8 sn8 | % 19
  r8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn4->^\markup { \tiny "R" } | % 20
  r4 sn8 sn8 sn4-> | % 21
  sn4 sn4 sn4 | % 22
  sn8 sn8 sn4 sn4-> | % 23
  r4 sn2:32-> | % 24
  \break
  \mark \default sn4 r4 sn8 sn8 | % 25
  r4 sn4 sn4 | % 26
  sn8 sn8 sn4 sn4 | % 27
  sn4 r4 sn8 sn8 | % 28
  sn8 sn8 sn4 sn4 | % 29
  r4 sn4 sn4 | % 30
  r4 sn8 sn8 sn4 | % 31
  sn4-> r4 r4 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 3/4 bd2. | % 1
  bd2. | % 2
  bd2. | % 3
  bd2 bd4 | % 4
  bd2 bd4 | % 5
  bd2. | % 6
  bd2 bd4 | % 7
  bd2. | % 8
  
  bd2. | % 9
  bd2. | % 10
  bd2. | % 11
  bd2 bd4 | % 12
  bd2. | % 13
  bd2. | % 14
  bd2. | % 15
  bd2 bd4 | % 16
  
  bd2. | % 17
  bd2 bd4 | % 18
  bd2. | % 19
  bd2. | % 20
  bd2. | % 21
  bd4 r8 bd8 r4 | % 22
  bd2. | % 23
  bd2. | % 24
  
  bd2. | % 25
  bd2. | % 26
  bd2. | % 27
  bd2. | % 28
  bd2. | % 29
  bd2. | % 30
  bd2. | % 31
  bd2. | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s2.\mp
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.\mf
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s2.\f
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s2.\mf
  s2.
  s2.
  s2.
  s2.\>
  s2.
  s2.^\markup { \italic "rit." }
  s2.\!\mp } } >>
 } }

\bookpart {  \header { title = "No. 3" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 3" number = "3" opus = "Snare: quiet, long strokes under the melody. This example features a flam: a quiet grace note played from a low stick just before the main note, which comes from a high stick; the two sounds are almost together. It also uses flam taps and a smooth, closed (buzz) roll. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 3/4 \tempo "Adagio" 4 = 64 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  r4 \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 8
  \break
  \mark \default sn4 sn4 sn4 | % 9
  r4 sn4 sn8 sn8 | % 10
  sn4 r4 sn8 sn8 | % 11
  sn4 sn4 sn4 | % 12
  r4 sn4 sn8 sn8 | % 13
  r4 sn8 sn8 sn4 | % 14
  sn4 sn4 sn4 | % 15
  r4 \acciaccatura sn8 sn8^\markup { \tiny "lR" } sn8^\markup { \tiny "L" } \acciaccatura sn8 sn8^\markup { \tiny "rL" } sn8^\markup { \tiny "R" } | % 16
  \break
  \mark \default r4 sn4 sn4 | % 17
  sn4 r4 sn8 sn8 | % 18
  r4 sn4 sn8 sn8 | % 19
  sn4 sn4 sn4 | % 20
  sn4 sn4 sn4 | % 21
  sn4 r4 sn8 sn8 | % 22
  r4 sn4 sn4 | % 23
  sn4 sn2:32-> | % 24
  \break
  \mark \default sn4 sn4 sn4 | % 25
  r4 sn4 sn4 | % 26
  r4 sn4 sn8 sn8 | % 27
  sn4 sn4 sn4 | % 28
  r4 sn8 sn8 sn4 | % 29
  r4 sn4 sn4 | % 30
  sn4 sn4 sn4 | % 31
  sn2.:32-> | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 3/4 s1*3/4 | % 1
  s1*3/4 | % 2
  s1*3/4 | % 3
  s1*3/4 | % 4
  s1*3/4 | % 5
  s1*3/4 | % 6
  s1*3/4 | % 7
  s1*3/4 | % 8
  
  bd2. | % 9
  bd2. | % 10
  bd2. | % 11
  bd2 bd4 | % 12
  bd2. | % 13
  bd2. | % 14
  bd2. | % 15
  bd2. | % 16
  
  s1*3/4 | % 17
  bd2 bd4 | % 18
  bd2. | % 19
  bd2. | % 20
  bd4 r8 bd8 r4 | % 21
  bd2 bd4 | % 22
  bd4 r8 bd8 r4 | % 23
  bd2. | % 24
  
  bd2 bd4 | % 25
  bd2. | % 26
  bd2 bd4 | % 27
  bd2. | % 28
  bd4 bd4 r4 | % 29
  bd2. | % 30
  bd4 bd4 r4 | % 31
  bd2. | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.\mp
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s4 s2\mf
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s2.\f
  s2.
  s2.
  s2.
  s2.\>
  s2.
  s2.^\markup { \italic "rit." }
  s2.\!\mp } } >>
 }
\score { \header { piece = "No. 4" number = "4" opus = "Snare: a steady two-step pulse. This example features a smooth, closed (buzz) roll: press the sticks lightly and let the sound stay even from start to finish. It also uses a paradiddle (R L R R, L R L L) and a 9-stroke roll. Bass drum: two short, firm steps per bar with the tuba." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 2/2 \tempo "Allegro maestoso" 2 = 52 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  r2 sn2:32-> | % 8
  \break
  \mark \default sn4 r8 sn8 sn4 sn4 | % 9
  sn4 r4 sn8 sn8 sn4 | % 10
  sn4 r4 sn4 sn4 | % 11
  sn4 r8 sn8 sn4 sn4 | % 12
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 13
  sn4 r4 sn4 sn4 | % 14
  sn4 sn4 sn4 sn4 | % 15
  r8 sn8 r8 sn8 sn16->^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16->^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } | % 16
  \break
  \tempo "Più mosso" 2 = 56 \mark \default r4 sn4 r4 sn4 | % 17
  r4 sn4 sn8 sn8 sn8 sn8 | % 18
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 19
  sn4 sn4 sn4 sn4 | % 20
  r4 sn4 r4 sn4 | % 21
  sn4 r4 sn8 sn8 sn4 | % 22
  r4 sn4 sn8 sn8 sn8 sn8 | % 23
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 24
  \break
  \mark \default sn4-> sn4 sn4-> sn4 | % 25
  sn4-> r8 sn8 sn4-> sn4 | % 26
  r4 sn4-> r4 sn4-> | % 27
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 28
  sn8 sn8 sn4-> sn8 sn8 sn4-> | % 29
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 30
  sn8-> sn8 sn8 sn8 sn8-> sn8 sn8 sn8 | % 31
  \acciaccatura sn8 sn4-> r4 r2 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 2/2 s1*2/2 | % 1
  s1*2/2 | % 2
  s1*2/2 | % 3
  s1*2/2 | % 4
  s1*2/2 | % 5
  s1*2/2 | % 6
  s1*2/2 | % 7
  s1*2/2 | % 8
  
  bd2 bd2 | % 9
  bd1 | % 10
  bd2 bd2 | % 11
  bd2 bd4 bd4 | % 12
  bd2 bd2 | % 13
  bd2 bd2 | % 14
  bd2 bd2 | % 15
  bd2. bd4 | % 16
  
  s1*2/2 | % 17
  bd2 bd4 bd4 | % 18
  bd2. bd4 | % 19
  bd2 bd2 | % 20
  bd4 bd4 bd2 | % 21
  bd2. bd4 | % 22
  bd4 bd4 bd2 | % 23
  bd2 bd4 bd4 | % 24
  
  bd2 bd2 | % 25
  bd2 bd4 bd4 | % 26
  bd2 bd2 | % 27
  bd1 | % 28
  bd2 bd4 bd4 | % 29
  bd2 bd2 | % 30
  bd2 bd4 bd4 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s4 s2.\f
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\ff
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 } }

\bookpart {  \header { title = "No. 5" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 5" number = "5" opus = "Snare: quiet, long strokes under the melody. This example features flam taps: a flam, then a single tap, with hands alternating; keep the taps lighter than the flams. It also uses a paradiddle (R L R R, L R L L) and a 9-stroke roll. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 2/2 \tempo "Allegretto" 4 = 86 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  r2 \acciaccatura sn8 sn8^\markup { \tiny "lR" } sn8^\markup { \tiny "L" } \acciaccatura sn8 sn8^\markup { \tiny "rL" } sn8^\markup { \tiny "R" } | % 8
  \break
  \mark \default r4 sn4 r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  r4 sn4 sn8 sn8 sn8 sn8 | % 11
  r4 sn4 r4 sn4 | % 12
  sn4 r4 sn8 sn8 sn4 | % 13
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 14
  sn4 r4 sn4 sn4 | % 15
  sn4 r4 sn16->^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16->^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } | % 16
  \break
  \mark \default r4 sn4 r4 sn4 | % 17
  r4 sn4 sn8 sn8 sn8 sn8 | % 18
  sn4 r4 sn8 sn8 sn4 | % 19
  sn4 r8 sn8 sn4 sn4 | % 20
  sn4 r4 sn4 sn4 | % 21
  sn4 r4 sn8 sn8 sn4 | % 22
  sn4 r8 sn8 sn4 sn4 | % 23
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 24
  \break
  \mark \default r4 sn4 r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 r4 sn4 sn4 | % 27
  r4 sn4 r4 sn4 | % 28
  sn4 sn4 sn4 sn4 | % 29
  r4 sn4 sn8 sn8 sn8 sn8 | % 30
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 31
  sn4-> r4 r2 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 2/2 s1*2/2 | % 1
  s1*2/2 | % 2
  s1*2/2 | % 3
  s1*2/2 | % 4
  s1*2/2 | % 5
  s1*2/2 | % 6
  s1*2/2 | % 7
  s1*2/2 | % 8
  
  bd4 bd4 bd2 | % 9
  bd2 bd2 | % 10
  bd4 bd4 bd2 | % 11
  bd1 | % 12
  bd4 bd4 bd2 | % 13
  bd2 bd2 | % 14
  bd4 bd4 bd2 | % 15
  bd1 | % 16
  
  s1*2/2 | % 17
  bd4 bd4 bd2 | % 18
  bd2 bd2 | % 19
  bd2 bd2 | % 20
  bd2 bd4 bd4 | % 21
  bd2. bd4 | % 22
  bd2 bd4 bd4 | % 23
  bd2 bd2 | % 24
  
  bd2 bd2 | % 25
  bd1 | % 26
  bd2 bd2 | % 27
  bd2 bd4 bd4 | % 28
  bd4 bd4 bd2 | % 29
  bd2 bd2 | % 30
  bd4 bd4 bd2 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s4 s2.\mf
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 }
\score { \header { piece = "No. 6" number = "6" opus = "Snare: a light, even, off-beat dance. This example features a 9-stroke roll: four double strokes and an accented final note. It also uses a drag and a smooth, closed (buzz) roll. Bass drum: lock with the bass line, soft and short." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Latin groove" 4 = 106 \mark \default ss4 r8 ss8 r4 ss4 | % 1
  r4 ss4 ss4 r4 | % 2
  ss4 r8 ss8 r4 ss4 | % 3
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 4
  ss4 r8 ss8 r4 ss4 | % 5
  r4 ss4 ss4 r4 | % 6
  ss4 r8 ss8 r4 ss4 | % 7
  r4 ss4 sn4^\markup { \tiny "R" } \appoggiatura { sn32[ sn32] } sn4->^\markup { \tiny "rrL" } | % 8
  \break
  \mark \default ss4 r8 ss8 r4 ss4 | % 9
  r4 ss4 ss4 r4 | % 10
  ss4 r8 ss8 r4 ss4 | % 11
  r4 ss4 sn4^\markup { \tiny "R" } \appoggiatura { sn32[ sn32] } sn4->^\markup { \tiny "rrL" } | % 12
  ss4 r8 ss8 r4 ss4 | % 13
  r4 ss4 ss4 r4 | % 14
  ss4 r8 ss8 r4 ss4 | % 15
  r4 ss4 sn2:32-> | % 16
  \break
  \tempo "Più mosso" 4 = 114 \mark \default ss4 r8 ss8 r4 ss4 | % 17
  r4 ss4 ss4 r4 | % 18
  ss4 r8 ss8 r4 ss4 | % 19
  r4 ss4 sn2:32-> | % 20
  ss4 r8 ss8 r4 ss4 | % 21
  r4 ss4 ss4 r4 | % 22
  ss4 r8 ss8 r4 ss4 | % 23
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 24
  \break
  \mark \default ss4 r8 ss8 r4 ss4 | % 25
  r4 ss4 ss4 r4 | % 26
  ss4 r8 ss8 r4 ss4 | % 27
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 28
  ss4 r8 ss8 r4 ss4 | % 29
  r4 ss4 ss4 r4 | % 30
  ss4 r8 ss8 r4 ss4 | % 31
  sn1:32-> | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 bd4 r8 bd8 bd4 r8 bd8 | % 1
  bd4 r8 bd8 bd4 bd4 | % 2
  bd4 r8 bd8 bd4 r8 bd8 | % 3
  bd4 r8 bd8 bd4 bd4 | % 4
  bd4 r8 bd8 bd4 r8 bd8 | % 5
  bd4 r8 bd8 bd4 bd4 | % 6
  bd4 r8 bd8 bd4 r8 bd8 | % 7
  bd4 r8 bd8 bd4 bd4 | % 8
  
  bd4 r8 bd8 bd4 r8 bd8 | % 9
  bd4 r8 bd8 bd4 bd4 | % 10
  bd4 r8 bd8 bd4 r8 bd8 | % 11
  bd4 r8 bd8 bd4 bd4 | % 12
  bd4 r8 bd8 bd4 r8 bd8 | % 13
  bd4 r8 bd8 bd4 bd4 | % 14
  bd4 r8 bd8 bd4 r8 bd8 | % 15
  bd4 r8 bd8 bd4 bd4 | % 16
  
  bd4 r8 bd8 bd4 r8 bd8 | % 17
  bd4 r8 bd8 bd4 bd4 | % 18
  bd4 r8 bd8 bd4 r8 bd8 | % 19
  bd4 r8 bd8 bd4 bd4 | % 20
  bd4 r8 bd8 bd4 r8 bd8 | % 21
  bd4 r8 bd8 bd4 bd4 | % 22
  bd4 r8 bd8 bd4 r8 bd8 | % 23
  bd4 r8 bd8 bd4 bd4 | % 24
  
  bd4 r8 bd8 bd4 r8 bd8 | % 25
  bd4 r8 bd8 bd4 bd4 | % 26
  bd4 r8 bd8 bd4 r8 bd8 | % 27
  bd4 r8 bd8 bd4 bd4 | % 28
  bd4 r8 bd8 bd4 r8 bd8 | % 29
  bd4 r8 bd8 bd4 bd4 | % 30
  bd4 r8 bd8 bd4 r8 bd8 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1\mf
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\mf
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 } }

\bookpart {  \header { title = "No. 7" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 7" number = "7" opus = "Snare: a steady backbeat. This example features a 9-stroke roll: four double strokes and an accented final note. It also uses a 5-stroke roll and a flam. Bass drum: lock with the bass line." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Rock" 4 = 118 \mark \default r4 sn4-> r4 sn4-> | % 1
  r4 sn4-> r8 sn8 sn4-> | % 2
  r8 sn8 sn4-> sn4 sn4-> | % 3
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 4
  r4 sn4-> r4 sn4-> | % 5
  r4 sn4-> r8 sn8 sn4-> | % 6
  r8 sn8 sn4-> sn4 sn4-> | % 7
  r4 sn4-> sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 8
  \break
  \mark \default r4 sn4-> r4 sn4-> | % 9
  r4 sn4-> r8 sn8 sn4-> | % 10
  r8 sn8 sn4-> sn4 sn4-> | % 11
  r4 sn4-> sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 12
  r4 sn4-> r4 sn4-> | % 13
  r4 sn4-> r8 sn8 sn4-> | % 14
  r8 sn8 sn4-> sn4 sn4-> | % 15
  r4 sn4-> \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 16
  \break
  \mark \default r4 sn4-> r4 sn4-> | % 17
  r4 sn4-> r8 sn8 sn4-> | % 18
  r8 sn8 sn4-> sn4 sn4-> | % 19
  r4 sn4-> \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 20
  r4 sn4-> r4 sn4-> | % 21
  r4 sn4-> r8 sn8 sn4-> | % 22
  r8 sn8 sn4-> sn4 sn4-> | % 23
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 24
  \break
  \mark \default r4 sn4-> r4 sn4-> | % 25
  r4 sn4-> r8 sn8 sn4-> | % 26
  r8 sn8 sn4-> sn4 sn4-> | % 27
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 28
  r4 sn4-> r4 sn4-> | % 29
  r4 sn4-> r8 sn8 sn4-> | % 30
  r8 sn8 sn4-> sn4 sn4-> | % 31
  \acciaccatura sn8 sn4-> r4 r2 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 bd2 bd2 | % 1
  bd4 r8 bd8 bd2 | % 2
  bd8 bd8 r4 bd4 bd4 | % 3
  bd2 bd8 bd8 r4 | % 4
  bd2 bd2 | % 5
  bd4 r8 bd8 bd2 | % 6
  bd8 bd8 r4 bd4 bd4 | % 7
  bd2 bd8 bd8 r4 | % 8
  
  bd2 bd2 | % 9
  bd4 r8 bd8 bd2 | % 10
  bd8 bd8 r4 bd4 bd4 | % 11
  bd2 bd8 bd8 r4 | % 12
  bd2 bd2 | % 13
  bd4 r8 bd8 bd2 | % 14
  bd8 bd8 r4 bd4 bd4 | % 15
  bd2 bd8 bd8 r4 | % 16
  
  bd2 bd2 | % 17
  bd4 r8 bd8 bd2 | % 18
  bd8 bd8 r4 bd4 bd4 | % 19
  bd2 bd8 bd8 r4 | % 20
  bd2 bd2 | % 21
  bd4 r8 bd8 bd2 | % 22
  bd8 bd8 r4 bd4 bd4 | % 23
  bd2 bd8 bd8 r4 | % 24
  
  bd2 bd2 | % 25
  bd4 r8 bd8 bd2 | % 26
  bd8 bd8 r4 bd4 bd4 | % 27
  bd2 bd8 bd8 r4 | % 28
  bd2 bd2 | % 29
  bd4 r8 bd8 bd2 | % 30
  bd8 bd8 r4 bd4 bd4 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1\mf
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\ff
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 }
\score { \header { piece = "No. 8" number = "8" opus = "Snare: quiet, long strokes under the melody. This example features a 7-stroke roll: three double strokes and an accented final note. It also uses a flam and a 9-stroke roll. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Moderato" 4 = 66 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  r4 r8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn4->^\markup { \tiny "R" } | % 8
  \break
  \mark \default r4 sn4 r4 sn4 | % 9
  sn4 r4 sn8 sn8 sn4 | % 10
  sn4 r8 sn8 sn4 sn4 | % 11
  r4 sn4 r4 sn4 | % 12
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 13
  sn4 r4 sn4 sn4 | % 14
  sn4 r8 sn8 sn4 sn4 | % 15
  r8 sn8 r8 sn8 \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default r4 sn4 r4 sn4 | % 17
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 18
  sn4 r4 sn8 sn8 sn4 | % 19
  sn4 r8 sn8 sn4 sn4 | % 20
  r4 sn4 sn8 sn8 sn8 sn8 | % 21
  sn4 r8 sn8 sn4 sn4 | % 22
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 23
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 24
  \break
  \mark \default r4 sn4 r4 sn4 | % 25
  r4 sn4 sn8 sn8 sn8 sn8 | % 26
  sn4 r4 sn4 sn4 | % 27
  r4 sn4 r4 sn4 | % 28
  sn4 r4 sn4 sn4 | % 29
  sn4 r8 sn8 sn4 sn4 | % 30
  sn4 sn4 sn4 sn4 | % 31
  sn4-> r4 r2 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd2 bd4 bd4 | % 10
  bd2 bd2 | % 11
  bd2 bd2 | % 12
  bd2 bd4 bd4 | % 13
  bd1 | % 14
  bd2 bd4 bd4 | % 15
  bd2 bd2 | % 16
  
  s1*4/4 | % 17
  bd2 bd4 bd4 | % 18
  bd1 | % 19
  bd4 bd4 bd2 | % 20
  bd4 bd4 bd2 | % 21
  bd1 | % 22
  bd4 bd4 bd2 | % 23
  bd2 bd4 bd4 | % 24
  
  bd4 bd4 bd2 | % 25
  bd2 bd4 bd4 | % 26
  bd4 bd4 bd2 | % 27
  bd2 bd2 | % 28
  bd2 bd2 | % 29
  bd4 bd4 bd2 | % 30
  bd2 bd2 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s4 s2.\mf
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 } }

\bookpart {  \header { title = "No. 9" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 9" number = "9" opus = "Snare: quiet, long strokes under the melody. This example features a smooth, closed (buzz) roll: press the sticks lightly and let the sound stay even from start to finish. It also uses flam taps and a 9-stroke roll. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 2/2 \tempo "Moderato" 4 = 84 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  r2 sn2:32-> | % 8
  \break
  \mark \default r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 9
  sn4 r8 sn8 sn4 sn4 | % 10
  r4 sn4 r4 sn4 | % 11
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 12
  sn4 r4 sn8 sn8 sn4 | % 13
  sn4 r8 sn8 sn4 sn4 | % 14
  r4 sn4 r4 sn4 | % 15
  sn4 r4 \acciaccatura sn8 sn8^\markup { \tiny "lR" } sn8^\markup { \tiny "L" } \acciaccatura sn8 sn8^\markup { \tiny "rL" } sn8^\markup { \tiny "R" } | % 16
  \break
  \mark \default r4 sn4 r4 sn4 | % 17
  r4 sn4 r4 sn4 | % 18
  sn4 r4 sn4 sn4 | % 19
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 20
  sn4 sn4 sn4 sn4 | % 21
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 22
  r4 sn4 r4 sn4 | % 23
  sn4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 24
  \break
  \mark \default sn4 r4 sn8 sn8 sn4 | % 25
  r4 sn4 sn8 sn8 sn8 sn8 | % 26
  sn4 r8 sn8 sn4 sn4 | % 27
  sn4 r4 sn8 sn8 sn4 | % 28
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 29
  sn4 r4 sn4 sn4 | % 30
  r4 sn4 sn8 sn8 sn8 sn8 | % 31
  sn1:32-> | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 2/2 s1*2/2 | % 1
  s1*2/2 | % 2
  s1*2/2 | % 3
  s1*2/2 | % 4
  s1*2/2 | % 5
  s1*2/2 | % 6
  s1*2/2 | % 7
  s1*2/2 | % 8
  
  bd2. bd4 | % 9
  bd2 bd2 | % 10
  bd2. bd4 | % 11
  bd4 bd4 bd2 | % 12
  bd2 bd4 bd4 | % 13
  bd2 bd2 | % 14
  bd2 bd4 bd4 | % 15
  bd2 bd2 | % 16
  
  s1*2/2 | % 17
  bd4 bd4 bd2 | % 18
  bd2 bd2 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd2 bd2 | % 22
  bd2 bd2 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd1 | % 26
  bd2 bd2 | % 27
  bd2 bd4 bd4 | % 28
  bd4 bd4 bd2 | % 29
  bd1 | % 30
  bd4 bd4 bd2 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s4 s2.\mf
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 }
\score { \header { piece = "No. 10" number = "10" opus = "Snare: a syncopated, offbeat pulse. This example features a flam: a quiet grace note played from a low stick just before the main note, which comes from a high stick; the two sounds are almost together. It also uses flam taps and a smooth, closed (buzz) roll. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Allegro moderato" 4 = 106 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  r2 \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 8
  \break
  \mark \default r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 9
  sn4 r4 sn4 sn4 | % 10
  r4 sn4 r4 sn4 | % 11
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 12
  r4 sn4 sn8 sn8 sn8 sn8 | % 13
  r4 sn4 r4 sn4 | % 14
  sn4 r4 sn4 sn4 | % 15
  r4 sn4 \acciaccatura sn8 sn8^\markup { \tiny "lR" } sn8^\markup { \tiny "L" } \acciaccatura sn8 sn8^\markup { \tiny "rL" } sn8^\markup { \tiny "R" } | % 16
  \break
  \tempo "Più mosso" 4 = 114 \mark \default r4 sn4 r4 sn4 | % 17
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 18
  sn4 sn4 sn4 sn4 | % 19
  sn4 r4 sn8 sn8 sn4 | % 20
  sn4 r4 sn8 sn8 sn4 | % 21
  sn4 r4 sn4 sn4 | % 22
  sn4 sn4 sn4 sn4 | % 23
  sn4 r4 sn2:32-> | % 24
  \break
  \mark \default sn4 r4 sn4 sn4 | % 25
  sn4 r8 sn8 sn4 sn4 | % 26
  r4 sn4 sn8 sn8 sn8 sn8 | % 27
  sn4 r4 sn4 sn4 | % 28
  sn4 sn4 sn4 sn4 | % 29
  r4 sn4 sn8 sn8 sn8 sn8 | % 30
  sn4 r4 sn8 sn8 sn4 | % 31
  \acciaccatura sn8 sn4-> r4 r2 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd2 bd2 | % 10
  bd2 bd2 | % 11
  bd4 bd4 bd2 | % 12
  bd1 | % 13
  bd2. bd4 | % 14
  bd1 | % 15
  bd4 bd4 bd2 | % 16
  
  s1*4/4 | % 17
  bd4 bd4 bd2 | % 18
  bd2 bd2 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd2. bd4 | % 22
  bd2 bd2 | % 23
  bd2 bd2 | % 24
  
  bd2 bd2 | % 25
  bd2. bd4 | % 26
  bd2 bd2 | % 27
  bd2 bd2 | % 28
  bd4 bd4 bd2 | % 29
  bd1 | % 30
  bd4 bd4 bd2 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s4 s2.\mf
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 } }

\bookpart {  \header { title = "No. 11" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 11" number = "11" opus = "Snare: a steady two-step pulse. This example features a 7-stroke roll: three double strokes and an accented final note. It also uses flam taps and a 9-stroke roll. Bass drum: two short, firm steps per bar with the tuba." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 2/2 \tempo "Moderato" 2 = 48 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  r4 r8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn4->^\markup { \tiny "R" } | % 8
  \break
  \mark \default sn4 r4 sn4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 r8 sn8 sn4 sn4 | % 11
  sn4 r4 sn4 sn4 | % 12
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 13
  sn4 r4 sn4 sn4 | % 14
  sn4 r4 sn8 sn8 sn4 | % 15
  r8 sn8 r8 sn8 \acciaccatura sn8 sn8^\markup { \tiny "lR" } sn8^\markup { \tiny "L" } \acciaccatura sn8 sn8^\markup { \tiny "rL" } sn8^\markup { \tiny "R" } | % 16
  \break
  \mark \default r4 sn4 r4 sn4 | % 17
  sn4 r4 sn8 sn8 sn4 | % 18
  r4 sn4 r4 sn4 | % 19
  sn4 sn4 sn4 sn4 | % 20
  r4 sn4 sn8 sn8 sn8 sn8 | % 21
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 22
  r4 sn4 r4 sn4 | % 23
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 24
  \break
  \mark \default sn4-> sn4 sn4-> sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4-> r4 sn8 sn8 sn4-> | % 27
  sn4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 28
  sn8 sn8 sn4-> sn8 sn8 sn4-> | % 29
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 30
  r4 sn4-> r4 sn4-> | % 31
  sn4-> r4 r2 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 2/2 s1*2/2 | % 1
  s1*2/2 | % 2
  s1*2/2 | % 3
  s1*2/2 | % 4
  s1*2/2 | % 5
  s1*2/2 | % 6
  s1*2/2 | % 7
  s1*2/2 | % 8
  
  bd2 bd2 | % 9
  bd2. bd4 | % 10
  bd2 bd2 | % 11
  bd1 | % 12
  bd2 bd4 bd4 | % 13
  bd1 | % 14
  bd2 bd4 bd4 | % 15
  bd2. bd4 | % 16
  
  s1*2/2 | % 17
  bd2 bd4 bd4 | % 18
  bd1 | % 19
  bd2 bd2 | % 20
  bd2 bd4 bd4 | % 21
  bd1 | % 22
  bd2 bd4 bd4 | % 23
  bd4 bd4 bd2 | % 24
  
  bd2 bd2 | % 25
  bd2 bd4 bd4 | % 26
  bd4 bd4 bd2 | % 27
  bd2. bd4 | % 28
  bd2 bd2 | % 29
  bd2 bd4 bd4 | % 30
  bd2 bd2 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s4 s2.\f
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\ff
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 }
\score { \header { piece = "No. 12" number = "12" opus = "Snare: quiet, long strokes under the melody. This example features a 7-stroke roll: three double strokes and an accented final note. It also uses a smooth, closed (buzz) roll and a 9-stroke roll. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 2/2 \tempo "Andante" 4 = 58 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  r4 r8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn4->^\markup { \tiny "R" } | % 8
  \break
  \mark \default r4 sn4 r4 sn4 | % 9
  sn4 r4 sn8 sn8 sn4 | % 10
  sn4 sn4 sn4 sn4 | % 11
  r4 sn4 r4 sn4 | % 12
  sn4 sn4 sn4 sn4 | % 13
  sn4 r4 sn8 sn8 sn4 | % 14
  sn4 r8 sn8 sn4 sn4 | % 15
  sn4 sn4 sn2:32-> | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default r4 sn4 r4 sn4 | % 17
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 18
  sn4 r8 sn8 sn4 sn4 | % 19
  sn4 r4 sn8 sn8 sn4 | % 20
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 21
  r4 sn4 r4 sn4 | % 22
  sn4 sn4 sn4 sn4 | % 23
  r8 sn8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 24
  \break
  \mark \default sn4 r8 sn8 sn4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 r4 sn4 sn4 | % 27
  sn4 r8 sn8 sn4 sn4 | % 28
  sn4 sn4 sn4 sn4 | % 29
  sn4 r8 sn8 sn4 sn4 | % 30
  sn4 r4 sn4 sn4 | % 31
  sn1:32-> | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 2/2 s1*2/2 | % 1
  s1*2/2 | % 2
  s1*2/2 | % 3
  s1*2/2 | % 4
  s1*2/2 | % 5
  s1*2/2 | % 6
  s1*2/2 | % 7
  s1*2/2 | % 8
  
  bd4 bd4 bd2 | % 9
  bd2 bd4 bd4 | % 10
  bd4 bd4 bd2 | % 11
  bd2. bd4 | % 12
  bd1 | % 13
  bd4 bd4 bd2 | % 14
  bd1 | % 15
  bd2. bd4 | % 16
  
  s1*2/2 | % 17
  bd1 | % 18
  bd4 bd4 bd2 | % 19
  bd2. bd4 | % 20
  bd2 bd2 | % 21
  bd2. bd4 | % 22
  bd2 bd2 | % 23
  bd4 bd4 bd2 | % 24
  
  bd2 bd2 | % 25
  bd1 | % 26
  bd2 bd2 | % 27
  bd4 bd4 bd2 | % 28
  bd2. bd4 | % 29
  bd2 bd2 | % 30
  bd2. bd4 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s4 s2.\f
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\mf
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 } }

\bookpart {  \header { title = "No. 13" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 13" number = "13" opus = "Snare: quiet, long strokes under the melody. This example features a smooth, closed (buzz) roll: press the sticks lightly and let the sound stay even from start to finish. It also uses a paradiddle (R L R R, L R L L) and a 9-stroke roll. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Andante" 4 = 58 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  r2 sn2:32-> | % 8
  \break
  \mark \default sn4 sn4 sn4 sn4 | % 9
  sn4 r8 sn8 sn4 sn4 | % 10
  r4 sn4 sn8 sn8 sn8 sn8 | % 11
  sn4 sn4 sn4 sn4 | % 12
  sn4 sn4 sn4 sn4 | % 13
  sn4 r8 sn8 sn4 sn4 | % 14
  r4 sn4 r4 sn4 | % 15
  sn4 sn4 sn16->^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16->^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } | % 16
  \break
  \mark \default r4 sn4 r4 sn4 | % 17
  r4 sn4 r4 sn4 | % 18
  r4 sn4 sn8 sn8 sn8 sn8 | % 19
  sn4 r4 sn8 sn8 sn4 | % 20
  sn4 r8 sn8 sn4 sn4 | % 21
  r4 sn4 r4 sn4 | % 22
  sn4 r4 sn4 sn4 | % 23
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 24
  \break
  \mark \default sn4 r4 sn8 sn8 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 27
  sn4 r4 sn8 sn8 sn4 | % 28
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 29
  sn4 sn4 sn4 sn4 | % 30
  r4 sn4 r4 sn4 | % 31
  \acciaccatura sn8 sn4-> r4 r2 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd2 bd4 bd4 | % 10
  bd2 bd2 | % 11
  bd2. bd4 | % 12
  bd2 bd2 | % 13
  bd4 bd4 bd2 | % 14
  bd2 bd2 | % 15
  bd2. bd4 | % 16
  
  s1*4/4 | % 17
  bd1 | % 18
  bd2 bd2 | % 19
  bd2 bd4 bd4 | % 20
  bd2 bd4 bd4 | % 21
  bd2 bd2 | % 22
  bd2 bd4 bd4 | % 23
  bd2. bd4 | % 24
  
  bd2 bd2 | % 25
  bd1 | % 26
  bd2 bd2 | % 27
  bd2. bd4 | % 28
  bd2 bd4 bd4 | % 29
  bd2 bd2 | % 30
  bd2 bd4 bd4 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s4 s2.\mf
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 }
\score { \header { piece = "No. 14" number = "14" opus = "Snare: a steady backbeat. This example features a 9-stroke roll: four double strokes and an accented final note. It also uses a flam and a smooth, closed (buzz) roll. Bass drum: lock with the bass line." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Straight eighths" 4 = 124 \mark \default r4 sn4-> r4 sn4-> | % 1
  r4 sn4-> r8 sn8 sn4-> | % 2
  r8 sn8 sn4-> sn4 sn4-> | % 3
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 4
  r4 sn4-> r4 sn4-> | % 5
  r4 sn4-> r8 sn8 sn4-> | % 6
  r8 sn8 sn4-> sn4 sn4-> | % 7
  r4 sn4-> \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 8
  \break
  \mark \default r4 sn4-> r4 sn4-> | % 9
  r4 sn4-> r8 sn8 sn4-> | % 10
  r8 sn8 sn4-> sn4 sn4-> | % 11
  r4 sn4-> \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 12
  r4 sn4-> r4 sn4-> | % 13
  r4 sn4-> r8 sn8 sn4-> | % 14
  r8 sn8 sn4-> sn4 sn4-> | % 15
  r4 sn4-> sn2:32-> | % 16
  \break
  \tempo "Più mosso" 4 = 133 \mark \default r4 sn4-> r4 sn4-> | % 17
  r4 sn4-> r8 sn8 sn4-> | % 18
  r8 sn8 sn4-> sn4 sn4-> | % 19
  r4 sn4-> sn2:32-> | % 20
  r4 sn4-> r4 sn4-> | % 21
  r4 sn4-> r8 sn8 sn4-> | % 22
  r8 sn8 sn4-> sn4 sn4-> | % 23
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 24
  \break
  \mark \default r4 sn4-> r4 sn4-> | % 25
  r4 sn4-> r8 sn8 sn4-> | % 26
  r8 sn8 sn4-> sn4 sn4-> | % 27
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 28
  r4 sn4-> r4 sn4-> | % 29
  r4 sn4-> r8 sn8 sn4-> | % 30
  r8 sn8 sn4-> sn4 sn4-> | % 31
  sn4-> r4 r2 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 bd2 bd2 | % 1
  bd4 r8 bd8 bd2 | % 2
  bd8 bd8 r4 bd4 bd4 | % 3
  bd2 bd8 bd8 r4 | % 4
  bd2 bd2 | % 5
  bd4 r8 bd8 bd2 | % 6
  bd8 bd8 r4 bd4 bd4 | % 7
  bd2 bd8 bd8 r4 | % 8
  
  bd2 bd2 | % 9
  bd4 r8 bd8 bd2 | % 10
  bd8 bd8 r4 bd4 bd4 | % 11
  bd2 bd8 bd8 r4 | % 12
  bd2 bd2 | % 13
  bd4 r8 bd8 bd2 | % 14
  bd8 bd8 r4 bd4 bd4 | % 15
  bd2 bd8 bd8 r4 | % 16
  
  bd2 bd2 | % 17
  bd4 r8 bd8 bd2 | % 18
  bd8 bd8 r4 bd4 bd4 | % 19
  bd2 bd8 bd8 r4 | % 20
  bd2 bd2 | % 21
  bd4 r8 bd8 bd2 | % 22
  bd8 bd8 r4 bd4 bd4 | % 23
  bd2 bd8 bd8 r4 | % 24
  
  bd2 bd2 | % 25
  bd4 r8 bd8 bd2 | % 26
  bd8 bd8 r4 bd4 bd4 | % 27
  bd2 bd8 bd8 r4 | % 28
  bd2 bd2 | % 29
  bd4 r8 bd8 bd2 | % 30
  bd8 bd8 r4 bd4 bd4 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1\mf
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\ff
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 } }

\bookpart {  \header { title = "No. 15" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 15" number = "15" opus = "Snare: quiet, long strokes under the melody. This example features a 7-stroke roll: three double strokes and an accented final note. It also uses a flam and a 9-stroke roll. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Moderato" 4 = 86 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  r4 r8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn4->^\markup { \tiny "R" } | % 8
  \break
  \mark \default sn4 sn4 sn4 sn4 | % 9
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 10
  sn4 r4 sn4 sn4 | % 11
  sn4 sn4 sn4 sn4 | % 12
  sn4 r8 sn8 sn4 sn4 | % 13
  r4 sn4 r4 sn4 | % 14
  sn4 r4 sn4 sn4 | % 15
  sn4 r8 sn8 \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 16
  \break
  \mark \default r4 sn4 r4 sn4 | % 17
  sn4 r4 sn8 sn8 sn4 | % 18
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 19
  sn4 r4 sn4 sn4 | % 20
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 21
  sn4 r8 sn8 sn4 sn4 | % 22
  sn4 r4 sn8 sn8 sn4 | % 23
  r8 sn8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 24
  \break
  \mark \default sn4 sn4 sn4 sn4 | % 25
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 26
  sn4 r4 sn4 sn4 | % 27
  sn4 sn4 sn4 sn4 | % 28
  sn4 r4 sn4 sn4 | % 29
  sn4 r8 sn8 sn4 sn4 | % 30
  sn4 r4 sn8 sn8 sn4 | % 31
  sn1:32-> | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd2 bd2 | % 10
  bd2 bd2 | % 11
  bd2. bd4 | % 12
  bd2 bd2 | % 13
  bd2 bd4 bd4 | % 14
  bd2 bd2 | % 15
  bd2. bd4 | % 16
  
  s1*4/4 | % 17
  bd2. bd4 | % 18
  bd4 bd4 bd2 | % 19
  bd2 bd2 | % 20
  bd4 bd4 bd2 | % 21
  bd1 | % 22
  bd4 bd4 bd2 | % 23
  bd2 bd2 | % 24
  
  bd2 bd4 bd4 | % 25
  bd2 bd2 | % 26
  bd2 bd4 bd4 | % 27
  bd4 bd4 bd2 | % 28
  bd2 bd4 bd4 | % 29
  bd2 bd2 | % 30
  bd2 bd4 bd4 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s4 s2.\mf
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 }
\score { \header { piece = "No. 16" number = "16" opus = "Snare: a steady two-step pulse. This example features a flam: a quiet grace note played from a low stick just before the main note, which comes from a high stick; the two sounds are almost together. It also uses a smooth, closed (buzz) roll and a 5-stroke roll. Bass drum: two short, firm steps per bar with the tuba." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 2/4 \tempo "Alla marcia" 4 = 106 \mark \default r4 sn8 sn8 | % 1
  r4 sn4 | % 2
  sn4-> sn8 sn8 | % 3
  r4 \acciaccatura sn8 sn4->^\markup { \tiny "lR" } | % 4
  sn8 sn8 sn4-> | % 5
  r4 sn8 sn8 | % 6
  sn4 sn4 | % 7
  r4 sn4:32-> | % 8
  \break
  \mark \default sn8-> sn8 sn8-> sn8 | % 9
  r4 sn8 sn8 | % 10
  sn4-> sn8 sn8 | % 11
  r4 sn4:32-> | % 12
  r4 sn8 sn8 | % 13
  r4 sn4 | % 14
  sn8 sn8 sn4-> | % 15
  sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 16
  \break
  \tempo "Più mosso" 4 = 114 \mark \default sn8-> sn8 sn8-> sn8 | % 17
  sn4 sn4 | % 18
  sn8 sn8 sn4-> | % 19
  sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 20
  r4 sn4 | % 21
  sn4-> sn8 sn8 | % 22
  r4 sn8 sn8 | % 23
  sn4-> \acciaccatura sn8 sn4->^\markup { \tiny "lR" } | % 24
  \break
  \mark \default sn8-> sn8 sn8-> sn8 | % 25
  r4 sn4 | % 26
  sn4-> sn8 sn8 | % 27
  r4 \acciaccatura sn8 sn4->^\markup { \tiny "lR" } | % 28
  sn8 sn8 sn4-> | % 29
  sn4 sn4 | % 30
  sn4-> sn8 sn8 | % 31
  \acciaccatura sn8 sn4-> r4 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 2/4 bd4 bd4 | % 1
  bd2 | % 2
  bd4 bd4 | % 3
  bd4 r8 bd8 | % 4
  bd2 | % 5
  bd4 bd4 | % 6
  bd2 | % 7
  bd8 bd8 bd4 | % 8
  
  bd4 bd4 | % 9
  bd2 | % 10
  bd8 bd8 bd4 | % 11
  r4 bd4 | % 12
  bd2 | % 13
  bd2 | % 14
  bd2 | % 15
  bd8 bd8 bd4 | % 16
  
  bd4 bd4 | % 17
  bd2 | % 18
  r4 bd4 | % 19
  bd4 r8 bd8 | % 20
  bd2 | % 21
  bd8 bd8 bd4 | % 22
  bd2 | % 23
  r4 bd4 | % 24
  
  bd4 bd4 | % 25
  bd2 | % 26
  r4 bd4 | % 27
  bd8 bd8 bd4 | % 28
  bd4 r8 bd8 | % 29
  bd4 bd4 | % 30
  bd4 r8 bd8 | % 31
  bd2 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s2\mf
  s2
  s2
  s2
  s2
  s2
  s2
  s2
  s2\f
  s2
  s2
  s2
  s2\<
  s2
  s2
  s2\!
  s2
  s2
  s2
  s2
  s2\<
  s2
  s2
  s2\!
  s2\ff
  s2
  s2
  s2
  s2\>
  s2
  s2^\markup { \italic "rit." }
  s2\!\mp } } >>
 } }

\bookpart {  \header { title = "No. 17" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 17" number = "17" opus = "Snare: a syncopated, offbeat pulse. This example features flam taps: a flam, then a single tap, with hands alternating; keep the taps lighter than the flams. It also uses a flam and a smooth, closed (buzz) roll. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Vivace" 4 = 110 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  r2 \acciaccatura sn8 sn8^\markup { \tiny "lR" } sn8^\markup { \tiny "L" } \acciaccatura sn8 sn8^\markup { \tiny "rL" } sn8^\markup { \tiny "R" } | % 8
  \break
  \mark \default r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 r4 sn8 sn8 sn4 | % 11
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 12
  sn4 sn4 sn4 sn4 | % 13
  r4 sn4 sn8 sn8 sn8 sn8 | % 14
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 15
  sn4 sn4 \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 16
  \break
  \mark \default r4 sn4 r4 sn4 | % 17
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 18
  r4 sn4 r4 sn4 | % 19
  sn4 r8 sn8 sn4 sn4 | % 20
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 21
  sn4 sn4 sn4 sn4 | % 22
  r4 sn4 r4 sn4 | % 23
  r8 sn8 r8 sn8 sn2:32-> | % 24
  \break
  \mark \default r4 sn4 r4 sn4 | % 25
  sn4 r4 sn8 sn8 sn4 | % 26
  sn4 r4 sn4 sn4 | % 27
  r4 sn4 r4 sn4 | % 28
  r4 sn4 sn8 sn8 sn8 sn8 | % 29
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 30
  sn4 sn4 sn4 sn4 | % 31
  sn4-> r4 r2 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd1 | % 9
  bd4 bd4 bd2 | % 10
  bd1 | % 11
  bd2 bd2 | % 12
  bd2. bd4 | % 13
  bd4 bd4 bd2 | % 14
  bd2. bd4 | % 15
  bd1 | % 16
  
  s1*4/4 | % 17
  bd2 bd2 | % 18
  bd1 | % 19
  bd4 bd4 bd2 | % 20
  bd1 | % 21
  bd2 bd2 | % 22
  bd1 | % 23
  bd4 bd4 bd2 | % 24
  
  bd2 bd2 | % 25
  bd2 bd2 | % 26
  bd2 bd2 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 bd4 bd2 | % 30
  bd2 bd2 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s4 s2.\mf
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 }
\score { \header { piece = "No. 18" number = "18" opus = "Snare: quiet, long strokes under the melody. This example features flam taps: a flam, then a single tap, with hands alternating; keep the taps lighter than the flams. It also uses a drag and a flam. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 3/4 \tempo "Adagio" 4 = 72 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  r4 \acciaccatura sn8 sn8^\markup { \tiny "lR" } sn8^\markup { \tiny "L" } \acciaccatura sn8 sn8^\markup { \tiny "rL" } sn8^\markup { \tiny "R" } | % 8
  \break
  \mark \default sn8 sn8 sn4 sn4 | % 9
  r4 sn8 sn8 sn4 | % 10
  sn4 r4 sn8 sn8 | % 11
  sn8 sn8 sn4 sn4 | % 12
  sn4 r4 sn8 sn8 | % 13
  r4 sn8 sn8 sn4 | % 14
  r4 sn4 sn8 sn8 | % 15
  sn4 sn4^\markup { \tiny "R" } \appoggiatura { sn32[ sn32] } sn4->^\markup { \tiny "rrL" } | % 16
  \break
  \tempo "Più mosso" 4 = 77 \mark \default r4 sn4 sn4 | % 17
  r4 sn8 sn8 sn4 | % 18
  sn4 r4 sn8 sn8 | % 19
  sn4 sn4 sn4 | % 20
  sn8 sn8 sn4 sn4 | % 21
  sn4 sn4 sn4 | % 22
  r4 sn8 sn8 sn4 | % 23
  sn8 sn8 \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 24
  \break
  \mark \default r4 sn8 sn8 sn4 | % 25
  r4 sn4 sn8 sn8 | % 26
  sn4 r4 sn8 sn8 | % 27
  r4 sn8 sn8 sn4 | % 28
  r4 sn4 sn8 sn8 | % 29
  r4 sn8 sn8 sn4 | % 30
  sn8 sn8 sn4 sn4 | % 31
  sn2.:32-> | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 3/4 s1*3/4 | % 1
  s1*3/4 | % 2
  s1*3/4 | % 3
  s1*3/4 | % 4
  s1*3/4 | % 5
  s1*3/4 | % 6
  s1*3/4 | % 7
  s1*3/4 | % 8
  
  bd2. | % 9
  bd4 r8 bd8 r4 | % 10
  bd2. | % 11
  bd4 bd4 r4 | % 12
  bd2. | % 13
  bd2. | % 14
  bd2. | % 15
  bd2. | % 16
  
  s1*3/4 | % 17
  bd4 bd4 r4 | % 18
  bd2 bd4 | % 19
  bd4 r8 bd8 r4 | % 20
  bd2. | % 21
  bd2. | % 22
  bd2. | % 23
  bd4 bd4 r4 | % 24
  
  bd4 r8 bd8 r4 | % 25
  bd2. | % 26
  bd4 r8 bd8 r4 | % 27
  bd2 bd4 | % 28
  bd2. | % 29
  bd2 bd4 | % 30
  bd2. | % 31
  bd2. | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.\mp
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s4 s2\mf
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s2.\f
  s2.
  s2.
  s2.
  s2.\>
  s2.
  s2.^\markup { \italic "rit." }
  s2.\!\mp } } >>
 } }

\bookpart {  \header { title = "No. 19" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 19" number = "19" opus = "Snare: quiet, long strokes under the melody. This example features a 5-stroke roll: two double strokes and an accented final note, written as four sixteenths and an accent. It also uses a 7-stroke roll and a 9-stroke roll. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Allegro" 4 = 80 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  r2 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 8
  \break
  \mark \default r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 9
  r4 sn4 sn8 sn8 sn8 sn8 | % 10
  sn4 sn4 sn4 sn4 | % 11
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 12
  r4 sn4 r4 sn4 | % 13
  sn4 r8 sn8 sn4 sn4 | % 14
  sn4 sn4 sn4 sn4 | % 15
  r4 r8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn4->^\markup { \tiny "R" } | % 16
  \break
  \mark \default r4 sn4 r4 sn4 | % 17
  r4 sn4 sn8 sn8 sn8 sn8 | % 18
  sn4 r4 sn8 sn8 sn4 | % 19
  sn4 sn4 sn4 sn4 | % 20
  r4 sn4 r4 sn4 | % 21
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 22
  sn4 sn4 sn4 sn4 | % 23
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 24
  \break
  \mark \default r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 25
  sn4 r8 sn8 sn4 sn4 | % 26
  sn4 r4 sn4 sn4 | % 27
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 28
  sn4 r4 sn8 sn8 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4 r8 sn8 sn4 sn4 | % 31
  \acciaccatura sn8 sn4-> r4 r2 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd2. bd4 | % 10
  bd2 bd2 | % 11
  bd4 bd4 bd2 | % 12
  bd1 | % 13
  bd2 bd2 | % 14
  bd1 | % 15
  bd2. bd4 | % 16
  
  s1*4/4 | % 17
  bd1 | % 18
  bd2 bd4 bd4 | % 19
  bd2 bd2 | % 20
  bd2 bd4 bd4 | % 21
  bd4 bd4 bd2 | % 22
  bd2 bd4 bd4 | % 23
  bd2. bd4 | % 24
  
  bd2 bd4 bd4 | % 25
  bd2. bd4 | % 26
  bd2 bd4 bd4 | % 27
  bd4 bd4 bd2 | % 28
  bd2. bd4 | % 29
  bd2 bd4 bd4 | % 30
  bd2. bd4 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s4 s2.\mf
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 }
\score { \header { piece = "No. 20" number = "20" opus = "Snare: a gentle lilt on beats 2 and 3. This example features a flam: a quiet grace note played from a low stick just before the main note, which comes from a high stick; the two sounds are almost together. It also uses a smooth, closed (buzz) roll and a drag. Bass drum: soft and round on beat 1 of every bar." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 3/4 \tempo "Tempo di valse" 4 = 108 \mark \default sn4 sn4 sn4 | % 1
  r4 sn4-> sn8 sn8 | % 2
  sn4-> r4 sn8 sn8 | % 3
  sn4 \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 4
  r4 sn8 sn8 sn4-> | % 5
  sn8 sn8 sn4 sn4-> | % 6
  r4 sn4-> sn8 sn8 | % 7
  r4 sn2:32-> | % 8
  \break
  \mark \default r4 sn4 sn4 | % 9
  r4 sn4 sn4 | % 10
  r4 sn4-> sn8 sn8 | % 11
  r4 sn2:32-> | % 12
  sn4-> r4 sn8 sn8 | % 13
  r4 sn4-> sn8 sn8 | % 14
  r4 sn4 sn4 | % 15
  sn4-> sn4^\markup { \tiny "R" } \appoggiatura { sn32[ sn32] } sn4->^\markup { \tiny "rrL" } | % 16
  \break
  \tempo "Più mosso" 4 = 116 \mark \default r4 sn4 sn4 | % 17
  r4 sn4 sn4 | % 18
  sn8 sn8 sn4 sn4-> | % 19
  sn4 sn4^\markup { \tiny "R" } \appoggiatura { sn32[ sn32] } sn4->^\markup { \tiny "rrL" } | % 20
  r4 sn8 sn8 sn4-> | % 21
  sn4-> r4 sn8 sn8 | % 22
  sn8 sn8 sn4 sn4-> | % 23
  r4 \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 24
  \break
  \mark \default sn4 r4 sn8 sn8 | % 25
  r4 sn4 sn8 sn8 | % 26
  r4 sn4 sn4 | % 27
  sn4 r4 sn8 sn8 | % 28
  sn8 sn8 sn4 sn4 | % 29
  sn4 r4 sn8 sn8 | % 30
  r4 sn8 sn8 sn4 | % 31
  sn4-> r4 r4 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 3/4 bd4 bd4 r4 | % 1
  bd4 r8 bd8 r4 | % 2
  bd4 bd4 r4 | % 3
  bd2. | % 4
  bd2 bd4 | % 5
  bd2. | % 6
  bd2 bd4 | % 7
  bd4 r8 bd8 r4 | % 8
  
  bd2. | % 9
  bd4 r8 bd8 r4 | % 10
  bd2. | % 11
  bd2. | % 12
  bd2. | % 13
  bd2. | % 14
  bd2. | % 15
  bd4 bd4 r4 | % 16
  
  bd2. | % 17
  bd2. | % 18
  bd4 bd4 r4 | % 19
  bd2. | % 20
  bd2 bd4 | % 21
  bd2. | % 22
  bd2 bd4 | % 23
  bd2. | % 24
  
  bd2. | % 25
  bd2 bd4 | % 26
  bd2. | % 27
  bd4 r8 bd8 r4 | % 28
  bd4 bd4 r4 | % 29
  bd4 r8 bd8 r4 | % 30
  bd4 bd4 r4 | % 31
  bd2. | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s2.\mp
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.\mf
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s2.\f
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s2.\mf
  s2.
  s2.
  s2.
  s2.\>
  s2.
  s2.^\markup { \italic "rit." }
  s2.\!\mp } } >>
 } }

\bookpart {  \header { title = "No. 21" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 21" number = "21" opus = "Snare: a steady backbeat. This example features a 9-stroke roll: four double strokes and an accented final note. It also uses a smooth, closed (buzz) roll and a 5-stroke roll. Bass drum: lock with the bass line." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Driving rock" 4 = 112 \mark \default r4 sn4-> r4 sn4-> | % 1
  r4 sn4-> r8 sn8 sn4-> | % 2
  r8 sn8 sn4-> sn4 sn4-> | % 3
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 4
  r4 sn4-> r4 sn4-> | % 5
  r4 sn4-> r8 sn8 sn4-> | % 6
  r8 sn8 sn4-> sn4 sn4-> | % 7
  r4 sn4-> sn2:32-> | % 8
  \break
  \mark \default r4 sn4-> r4 sn4-> | % 9
  r4 sn4-> r8 sn8 sn4-> | % 10
  r8 sn8 sn4-> sn4 sn4-> | % 11
  r4 sn4-> sn2:32-> | % 12
  r4 sn4-> r4 sn4-> | % 13
  r4 sn4-> r8 sn8 sn4-> | % 14
  r8 sn8 sn4-> sn4 sn4-> | % 15
  r4 sn4-> sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 16
  \break
  \mark \default r4 sn4-> r4 sn4-> | % 17
  r4 sn4-> r8 sn8 sn4-> | % 18
  r8 sn8 sn4-> sn4 sn4-> | % 19
  r4 sn4-> sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 20
  r4 sn4-> r4 sn4-> | % 21
  r4 sn4-> r8 sn8 sn4-> | % 22
  r8 sn8 sn4-> sn4 sn4-> | % 23
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 24
  \break
  \mark \default r4 sn4-> r4 sn4-> | % 25
  r4 sn4-> r8 sn8 sn4-> | % 26
  r8 sn8 sn4-> sn4 sn4-> | % 27
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 28
  r4 sn4-> r4 sn4-> | % 29
  r4 sn4-> r8 sn8 sn4-> | % 30
  r8 sn8 sn4-> sn4 sn4-> | % 31
  sn1:32-> | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 bd2 bd2 | % 1
  bd4 r8 bd8 bd2 | % 2
  bd8 bd8 r4 bd4 bd4 | % 3
  bd2 bd8 bd8 r4 | % 4
  bd2 bd2 | % 5
  bd4 r8 bd8 bd2 | % 6
  bd8 bd8 r4 bd4 bd4 | % 7
  bd2 bd8 bd8 r4 | % 8
  
  bd2 bd2 | % 9
  bd4 r8 bd8 bd2 | % 10
  bd8 bd8 r4 bd4 bd4 | % 11
  bd2 bd8 bd8 r4 | % 12
  bd2 bd2 | % 13
  bd4 r8 bd8 bd2 | % 14
  bd8 bd8 r4 bd4 bd4 | % 15
  bd2 bd8 bd8 r4 | % 16
  
  bd2 bd2 | % 17
  bd4 r8 bd8 bd2 | % 18
  bd8 bd8 r4 bd4 bd4 | % 19
  bd2 bd8 bd8 r4 | % 20
  bd2 bd2 | % 21
  bd4 r8 bd8 bd2 | % 22
  bd8 bd8 r4 bd4 bd4 | % 23
  bd2 bd8 bd8 r4 | % 24
  
  bd2 bd2 | % 25
  bd4 r8 bd8 bd2 | % 26
  bd8 bd8 r4 bd4 bd4 | % 27
  bd2 bd8 bd8 r4 | % 28
  bd2 bd2 | % 29
  bd4 r8 bd8 bd2 | % 30
  bd8 bd8 r4 bd4 bd4 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1\mf
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\ff
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 }
\score { \header { piece = "No. 22" number = "22" opus = "Snare: a gentle lilt on beats 2 and 3. This example features a smooth, closed (buzz) roll: press the sticks lightly and let the sound stay even from start to finish. It also uses a 5-stroke roll and a flam. Bass drum: soft and round on beat 1 of every bar." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 3/4 \tempo "Adagio" 4 = 54 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  r4 sn2:32-> | % 8
  \break
  \mark \default r4 sn4 sn4 | % 9
  r4 sn8 sn8 sn4-> | % 10
  sn4 sn4 sn4 | % 11
  r4 sn2:32-> | % 12
  r4 sn8 sn8 sn4-> | % 13
  sn4 sn4 sn4 | % 14
  sn4-> r4 sn8 sn8 | % 15
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 16
  \break
  \tempo "Più mosso" 4 = 58 \mark \default r4 sn4 sn4 | % 17
  sn4 r4 sn8 sn8 | % 18
  sn8 sn8 sn4 sn4 | % 19
  sn4 sn4 sn4 | % 20
  sn4 sn4 sn4 | % 21
  r4 sn4 sn4 | % 22
  r4 sn4 sn8 sn8 | % 23
  sn4 \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 24
  \break
  \mark \default r4 sn4 sn4 | % 25
  sn4 sn4 sn4 | % 26
  r4 sn8 sn8 sn4 | % 27
  r4 sn4 sn4 | % 28
  r4 sn4 sn8 sn8 | % 29
  sn8 sn8 sn4 sn4 | % 30
  r4 sn8 sn8 sn4 | % 31
  \acciaccatura sn8 sn4-> r4 r4 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 3/4 s1*3/4 | % 1
  s1*3/4 | % 2
  s1*3/4 | % 3
  s1*3/4 | % 4
  s1*3/4 | % 5
  s1*3/4 | % 6
  s1*3/4 | % 7
  s1*3/4 | % 8
  
  bd2. | % 9
  bd2. | % 10
  bd2. | % 11
  bd2 bd4 | % 12
  bd2. | % 13
  bd2. | % 14
  bd2. | % 15
  bd2. | % 16
  
  s1*3/4 | % 17
  bd4 bd4 r4 | % 18
  bd4 r8 bd8 r4 | % 19
  bd2. | % 20
  bd2 bd4 | % 21
  bd2. | % 22
  bd2 bd4 | % 23
  bd4 r8 bd8 r4 | % 24
  
  bd2. | % 25
  bd2. | % 26
  bd2. | % 27
  bd4 r8 bd8 r4 | % 28
  bd2. | % 29
  bd4 r8 bd8 r4 | % 30
  bd2. | % 31
  bd2. | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.\p
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s4 s2\mp
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s2.\p
  s2.
  s2.
  s2.
  s2.\>
  s2.
  s2.^\markup { \italic "rit." }
  s2.\!\mp } } >>
 } }

\bookpart {  \header { title = "No. 23" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 23" number = "23" opus = "Snare: quiet, long strokes under the melody. This example features a flam: a quiet grace note played from a low stick just before the main note, which comes from a high stick; the two sounds are almost together. It also uses a 7-stroke roll and a smooth, closed (buzz) roll. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 3/4 \tempo "Moderato" 4 = 66 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  r4 \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 8
  \break
  \mark \default sn8 sn8 sn4 sn4 | % 9
  r4 sn4 sn4 | % 10
  sn4 sn4 sn4 | % 11
  sn8 sn8 sn4 sn4 | % 12
  sn4 sn4 sn4 | % 13
  sn8 sn8 sn4 sn4 | % 14
  sn4 r4 sn8 sn8 | % 15
  r8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn4->^\markup { \tiny "R" } | % 16
  \break
  \mark \default r4 sn4 sn4 | % 17
  r4 sn4 sn4 | % 18
  sn4 sn4 sn4 | % 19
  r4 sn4 sn8 sn8 | % 20
  r4 sn4 sn4 | % 21
  sn8 sn8 sn4 sn4 | % 22
  sn4 r4 sn8 sn8 | % 23
  r4 sn2:32-> | % 24
  \break
  \mark \default sn8 sn8 sn4 sn4 | % 25
  r4 sn4 sn8 sn8 | % 26
  r4 sn8 sn8 sn4 | % 27
  sn8 sn8 sn4 sn4 | % 28
  sn4 r4 sn8 sn8 | % 29
  r4 sn4 sn4 | % 30
  sn4 sn4 sn4 | % 31
  sn4-> r4 r4 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 3/4 s1*3/4 | % 1
  s1*3/4 | % 2
  s1*3/4 | % 3
  s1*3/4 | % 4
  s1*3/4 | % 5
  s1*3/4 | % 6
  s1*3/4 | % 7
  s1*3/4 | % 8
  
  bd4 r8 bd8 r4 | % 9
  bd2. | % 10
  bd4 r8 bd8 r4 | % 11
  bd2. | % 12
  bd4 r8 bd8 r4 | % 13
  bd2 bd4 | % 14
  bd4 r8 bd8 r4 | % 15
  bd2. | % 16
  
  s1*3/4 | % 17
  bd2. | % 18
  bd4 r8 bd8 r4 | % 19
  bd2. | % 20
  bd4 r8 bd8 r4 | % 21
  bd2. | % 22
  bd4 r8 bd8 r4 | % 23
  bd2 bd4 | % 24
  
  bd4 r8 bd8 r4 | % 25
  bd2 bd4 | % 26
  bd4 r8 bd8 r4 | % 27
  bd2. | % 28
  bd4 bd4 r4 | % 29
  bd2. | % 30
  bd4 bd4 r4 | % 31
  bd2. | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.\mp
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s4 s2\mf
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s2.\f
  s2.
  s2.
  s2.
  s2.\>
  s2.
  s2.^\markup { \italic "rit." }
  s2.\!\mp } } >>
 }
\score { \header { piece = "No. 24" number = "24" opus = "Snare: a syncopated, offbeat pulse. This example features flam taps: a flam, then a single tap, with hands alternating; keep the taps lighter than the flams. It also uses a 7-stroke roll and a 9-stroke roll. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Allegretto" 4 = 96 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  r2 \acciaccatura sn8 sn8^\markup { \tiny "lR" } sn8^\markup { \tiny "L" } \acciaccatura sn8 sn8^\markup { \tiny "rL" } sn8^\markup { \tiny "R" } | % 8
  \break
  \mark \default sn4 r4 sn4 sn4 | % 9
  sn4 r4 sn8 sn8 sn4 | % 10
  r4 sn4 sn8 sn8 sn8 sn8 | % 11
  sn4 r4 sn4 sn4 | % 12
  sn4 r4 sn8 sn8 sn4 | % 13
  r4 sn4 r4 sn4 | % 14
  r4 sn4 sn8 sn8 sn8 sn8 | % 15
  sn4 r8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn4->^\markup { \tiny "R" } | % 16
  \break
  \tempo "Più mosso" 4 = 103 \mark \default r4 sn4 r4 sn4 | % 17
  sn4 r4 sn8 sn8 sn4 | % 18
  r4 sn4 r4 sn4 | % 19
  sn4 r8 sn8 sn4 sn4 | % 20
  r4 sn4 r4 sn4 | % 21
  sn4 r4 sn4 sn4 | % 22
  sn4 r4 sn8 sn8 sn4 | % 23
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 24
  \break
  \mark \default r4 sn4 r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 27
  r4 sn4 r4 sn4 | % 28
  sn4 r8 sn8 sn4 sn4 | % 29
  sn4 r4 sn4 sn4 | % 30
  sn4 sn4 sn4 sn4 | % 31
  sn1:32-> | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd2 bd4 bd4 | % 10
  bd2 bd2 | % 11
  bd1 | % 12
  bd2 bd4 bd4 | % 13
  bd1 | % 14
  bd2 bd4 bd4 | % 15
  bd2 bd2 | % 16
  
  s1*4/4 | % 17
  bd2 bd4 bd4 | % 18
  bd2. bd4 | % 19
  bd1 | % 20
  bd2 bd4 bd4 | % 21
  bd2 bd2 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd1 | % 25
  bd2 bd4 bd4 | % 26
  bd1 | % 27
  bd2 bd2 | % 28
  bd2 bd4 bd4 | % 29
  bd2. bd4 | % 30
  bd2 bd4 bd4 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s4 s2.\mf
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 } }

\bookpart {  \header { title = "No. 25" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 25" number = "25" opus = "Snare: quiet, long strokes under the melody. This example features flam taps: a flam, then a single tap, with hands alternating; keep the taps lighter than the flams. It also uses a drag and a smooth, closed (buzz) roll. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 2/2 \tempo "Allegro" 4 = 82 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  r2 \acciaccatura sn8 sn8^\markup { \tiny "lR" } sn8^\markup { \tiny "L" } \acciaccatura sn8 sn8^\markup { \tiny "rL" } sn8^\markup { \tiny "R" } | % 8
  \break
  \mark \default r4 sn4 sn8 sn8 sn8 sn8 | % 9
  sn4 r8 sn8 sn4 sn4 | % 10
  r4 sn4 r4 sn4 | % 11
  r4 sn4 sn8 sn8 sn8 sn8 | % 12
  sn4 r4 sn8 sn8 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 r4 sn4 sn4 | % 15
  sn4 r4 sn4^\markup { \tiny "R" } \appoggiatura { sn32[ sn32] } sn4->^\markup { \tiny "rrL" } | % 16
  \break
  \mark \default r4 sn4 r4 sn4 | % 17
  r4 sn4 r4 sn4 | % 18
  r4 sn4 sn8 sn8 sn8 sn8 | % 19
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 20
  r4 sn4 sn8 sn8 sn8 sn8 | % 21
  sn4 r8 sn8 sn4 sn4 | % 22
  sn4 r4 sn4 sn4 | % 23
  r4 sn4 sn2:32-> | % 24
  \break
  \mark \default sn4 r4 sn8 sn8 sn4 | % 25
  r4 sn4 sn8 sn8 sn8 sn8 | % 26
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 27
  sn4 r4 sn8 sn8 sn4 | % 28
  sn4 r4 sn8 sn8 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 31
  \acciaccatura sn8 sn4-> r4 r2 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 2/2 s1*2/2 | % 1
  s1*2/2 | % 2
  s1*2/2 | % 3
  s1*2/2 | % 4
  s1*2/2 | % 5
  s1*2/2 | % 6
  s1*2/2 | % 7
  s1*2/2 | % 8
  
  bd2 bd4 bd4 | % 9
  bd4 bd4 bd2 | % 10
  bd2 bd4 bd4 | % 11
  bd2. bd4 | % 12
  bd2 bd2 | % 13
  bd1 | % 14
  bd2 bd2 | % 15
  bd4 bd4 bd2 | % 16
  
  s1*2/2 | % 17
  bd2 bd2 | % 18
  bd1 | % 19
  bd2. bd4 | % 20
  bd1 | % 21
  bd2 bd2 | % 22
  bd1 | % 23
  bd2. bd4 | % 24
  
  bd4 bd4 bd2 | % 25
  bd2. bd4 | % 26
  bd4 bd4 bd2 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd1 | % 30
  bd2 bd2 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s4 s2.\mf
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 }
\score { \header { piece = "No. 26" number = "26" opus = "Snare: a light, rolling pulse (swing the eighth notes). Keep the strokes even, the accents clear and the entrances clean. Bass drum: feather the beats, very light." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo \markup { \bold "Swing!" \concat { "(" \note {8} #UP \note {8} #UP " = " \note {4} #UP \raise #1 \tiny "3" \note {8} #UP ")" } } 4 = 110 \mark \default r4 sn4 r4 sn4 | % 1
  r4 sn4 r4 sn4 | % 2
  r4 sn4 r4 sn4-> | % 3
  r4 sn4 r4 \tuplet 3/2 { sn8^\markup { \tiny "R" } sn8^\markup { \tiny "L" } sn8->^\markup { \tiny "R" } } | % 4
  r4 sn4 r4 sn4 | % 5
  r4 sn4 r4 sn4 | % 6
  r4 sn4 r4 sn4-> | % 7
  r4 sn4 \tuplet 3/2 { sn8^\markup { \tiny "R" } sn8^\markup { \tiny "L" } sn8^\markup { \tiny "R" } } sn4->^\markup { \tiny "L" } | % 8
  \break
  \mark \default r4 sn4 r4 sn4 | % 9
  r4 sn4 r4 sn4 | % 10
  r4 sn4 r4 sn4-> | % 11
  r4 sn4 \tuplet 3/2 { sn8^\markup { \tiny "R" } sn8^\markup { \tiny "L" } sn8^\markup { \tiny "R" } } sn4->^\markup { \tiny "L" } | % 12
  r4 sn4 r4 sn4 | % 13
  r4 sn4 r4 sn4 | % 14
  r4 sn4 r4 sn4-> | % 15
  r4 sn4 \tuplet 3/2 { sn4^\markup { \tiny "R" } sn4^\markup { \tiny "L" } sn4->^\markup { \tiny "R" } } | % 16
  \break
  \tempo "Più mosso" 4 = 118 \mark \default r4 sn4 r4 sn4 | % 17
  r4 sn4 r4 sn4 | % 18
  r4 sn4 r4 sn4-> | % 19
  r4 sn4 \tuplet 3/2 { sn4^\markup { \tiny "R" } sn4^\markup { \tiny "L" } sn4->^\markup { \tiny "R" } } | % 20
  r4 sn4 r4 sn4 | % 21
  r4 sn4 r4 sn4 | % 22
  r4 sn4 r4 sn4-> | % 23
  r4 sn4 r4 \tuplet 3/2 { sn8^\markup { \tiny "R" } sn8^\markup { \tiny "L" } sn8->^\markup { \tiny "R" } } | % 24
  \break
  \mark \default r4 sn4 r4 sn4 | % 25
  r4 sn4 r4 sn4 | % 26
  r4 sn4 r4 sn4-> | % 27
  r4 sn4 r4 \tuplet 3/2 { sn8^\markup { \tiny "R" } sn8^\markup { \tiny "L" } sn8->^\markup { \tiny "R" } } | % 28
  r4 sn4 r4 sn4 | % 29
  r4 sn4 r4 sn4 | % 30
  r4 sn4 r4 sn4-> | % 31
  sn4-> r4 r2 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 bd4 bd4 bd4 bd4 | % 1
  bd4 bd4 bd4 bd4 | % 2
  bd4 bd4 bd4 bd4 | % 3
  bd4 bd4 bd4 bd4 | % 4
  bd4 bd4 bd4 bd4 | % 5
  bd4 bd4 bd4 bd4 | % 6
  bd4 bd4 bd4 bd4 | % 7
  bd4 bd4 bd4 bd4 | % 8
  
  bd4 bd4 bd4 bd4 | % 9
  bd4 bd4 bd4 bd4 | % 10
  bd4 bd4 bd4 bd4 | % 11
  bd4 bd4 bd4 bd4 | % 12
  bd4 bd4 bd4 bd4 | % 13
  bd4 bd4 bd4 bd4 | % 14
  bd4 bd4 bd4 bd4 | % 15
  bd4 bd4 bd4 bd4 | % 16
  
  bd4 bd4 bd4 bd4 | % 17
  bd4 bd4 bd4 bd4 | % 18
  bd4 bd4 bd4 bd4 | % 19
  bd4 bd4 bd4 bd4 | % 20
  bd4 bd4 bd4 bd4 | % 21
  bd4 bd4 bd4 bd4 | % 22
  bd4 bd4 bd4 bd4 | % 23
  bd4 bd4 bd4 bd4 | % 24
  
  bd4 bd4 bd4 bd4 | % 25
  bd4 bd4 bd4 bd4 | % 26
  bd4 bd4 bd4 bd4 | % 27
  bd4 bd4 bd4 bd4 | % 28
  bd4 bd4 bd4 bd4 | % 29
  bd4 bd4 bd4 bd4 | % 30
  bd4 bd4 bd4 bd4 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1\mf
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\mf
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 } }

\bookpart {  \header { title = "No. 27" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 27" number = "27" opus = "Snare: a gentle lilt on beats 2 and 3. This example features a flam: a quiet grace note played from a low stick just before the main note, which comes from a high stick; the two sounds are almost together. It also uses a drag and a 7-stroke roll. Bass drum: soft and round on beat 1 of every bar." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 3/4 \tempo "Waltz" 4 = 110 \mark \default r4 sn4-> sn8 sn8 | % 1
  sn4-> r4 sn8 sn8 | % 2
  r4 sn8 sn8 sn4-> | % 3
  r4 \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 4
  r4 sn4-> sn8 sn8 | % 5
  r4 sn8 sn8 sn4-> | % 6
  sn8 sn8 sn4 sn4-> | % 7
  r4 sn4^\markup { \tiny "R" } \appoggiatura { sn32[ sn32] } sn4->^\markup { \tiny "rrL" } | % 8
  \break
  \mark \default r4 sn4 sn4 | % 9
  sn4 sn4 sn4 | % 10
  r4 sn4-> sn8 sn8 | % 11
  sn8 sn8 sn4^\markup { \tiny "R" } \appoggiatura { sn32[ sn32] } sn4->^\markup { \tiny "rrL" } | % 12
  r4 sn4 sn4 | % 13
  sn8 sn8 sn4 sn4-> | % 14
  r4 sn8 sn8 sn4-> | % 15
  r8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn4->^\markup { \tiny "R" } | % 16
  \break
  \mark \default r4 sn4 sn4 | % 17
  r4 sn8 sn8 sn4-> | % 18
  sn4-> r4 sn8 sn8 | % 19
  r8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn4->^\markup { \tiny "R" } | % 20
  r4 sn4-> sn8 sn8 | % 21
  sn4-> r4 sn8 sn8 | % 22
  r4 sn4 sn4 | % 23
  r4 sn2:32-> | % 24
  \break
  \mark \default r4 sn4 sn8 sn8 | % 25
  r4 sn4 sn4 | % 26
  sn8 sn8 sn4 sn4 | % 27
  r4 sn4 sn8 sn8 | % 28
  r4 sn4 sn8 sn8 | % 29
  r4 sn4 sn4 | % 30
  sn4 sn4 sn4 | % 31
  sn2.:32-> | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 3/4 bd2. | % 1
  bd4 bd4 r4 | % 2
  bd2. | % 3
  bd2 bd4 | % 4
  bd4 bd4 r4 | % 5
  bd2 bd4 | % 6
  bd4 bd4 r4 | % 7
  bd2. | % 8
  
  bd2. | % 9
  bd4 bd4 r4 | % 10
  bd2. | % 11
  bd2 bd4 | % 12
  bd4 bd4 r4 | % 13
  bd2. | % 14
  bd4 bd4 r4 | % 15
  bd4 r8 bd8 r4 | % 16
  
  bd2. | % 17
  bd4 r8 bd8 r4 | % 18
  bd2. | % 19
  bd4 bd4 r4 | % 20
  bd2. | % 21
  bd4 r8 bd8 r4 | % 22
  bd2. | % 23
  bd2 bd4 | % 24
  
  bd2 bd4 | % 25
  bd2. | % 26
  bd2 bd4 | % 27
  bd2. | % 28
  bd2. | % 29
  bd4 bd4 r4 | % 30
  bd2. | % 31
  bd2. | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s2.\mp
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.\mf
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s2.\f
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s2.\mf
  s2.
  s2.
  s2.
  s2.\>
  s2.
  s2.^\markup { \italic "rit." }
  s2.\!\mp } } >>
 }
\score { \header { piece = "No. 28" number = "28" opus = "Snare: quiet, long strokes under the melody. This example features a 7-stroke roll: three double strokes and an accented final note. It also uses a flam and a 9-stroke roll. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Andante" 4 = 64 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  r4 r8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn4->^\markup { \tiny "R" } | % 8
  \break
  \mark \default sn4 r4 sn8 sn8 sn4 | % 9
  r4 sn4 sn8 sn8 sn8 sn8 | % 10
  sn4 r8 sn8 sn4 sn4 | % 11
  sn4 r4 sn8 sn8 sn4 | % 12
  r4 sn4 sn8 sn8 sn8 sn8 | % 13
  sn4 r8 sn8 sn4 sn4 | % 14
  r4 sn4 r4 sn4 | % 15
  r4 sn4 \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default r4 sn4 r4 sn4 | % 17
  sn4 r8 sn8 sn4 sn4 | % 18
  r4 sn4 sn8 sn8 sn8 sn8 | % 19
  r4 sn4 r4 sn4 | % 20
  sn4 r4 sn8 sn8 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  r4 sn4 r4 sn4 | % 23
  sn4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 24
  \break
  \mark \default r4 sn4 sn8 sn8 sn8 sn8 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 r4 sn8 sn8 sn4 | % 27
  r4 sn4 sn8 sn8 sn8 sn8 | % 28
  r4 sn4 r4 sn4 | % 29
  r4 sn4 sn8 sn8 sn8 sn8 | % 30
  sn4 r8 sn8 sn4 sn4 | % 31
  \acciaccatura sn8 sn4-> r4 r2 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd1 | % 9
  bd4 bd4 bd2 | % 10
  bd1 | % 11
  bd2 bd2 | % 12
  bd1 | % 13
  bd2. bd4 | % 14
  bd1 | % 15
  bd2 bd2 | % 16
  
  s1*4/4 | % 17
  bd4 bd4 bd2 | % 18
  bd2 bd2 | % 19
  bd1 | % 20
  bd2 bd4 bd4 | % 21
  bd4 bd4 bd2 | % 22
  bd2 bd4 bd4 | % 23
  bd2 bd2 | % 24
  
  bd4 bd4 bd2 | % 25
  bd2 bd2 | % 26
  bd4 bd4 bd2 | % 27
  bd2 bd2 | % 28
  bd2 bd4 bd4 | % 29
  bd4 bd4 bd2 | % 30
  bd2 bd4 bd4 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s4 s2.\mf
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 } }

\bookpart {  \header { title = "No. 29" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 29" number = "29" opus = "Snare: quiet, long strokes under the melody. This example features a flam: a quiet grace note played from a low stick just before the main note, which comes from a high stick; the two sounds are almost together. It also uses a smooth, closed (buzz) roll and a 9-stroke roll. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 2/2 \tempo "Allegretto" 4 = 98 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  r2 \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 8
  \break
  \mark \default r4 sn4 r4 sn4 | % 9
  sn4 r4 sn8 sn8 sn4 | % 10
  sn4 r8 sn8 sn4 sn4 | % 11
  r4 sn4 r4 sn4 | % 12
  r4 sn4 sn8 sn8 sn8 sn8 | % 13
  r4 sn4 r4 sn4 | % 14
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 15
  r4 sn4 sn2:32-> | % 16
  \break
  \mark \default r4 sn4 r4 sn4 | % 17
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 18
  sn4 r4 sn4 sn4 | % 19
  r4 sn4 r4 sn4 | % 20
  r4 sn4 r4 sn4 | % 21
  sn4 r4 sn4 sn4 | % 22
  sn4 r8 sn8 sn4 sn4 | % 23
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 24
  \break
  \mark \default sn4 r4 sn8 sn8 sn4 | % 25
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 26
  sn4 r8 sn8 sn4 sn4 | % 27
  sn4 r4 sn8 sn8 sn4 | % 28
  sn4 r8 sn8 sn4 sn4 | % 29
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 30
  sn4 r4 sn4 sn4 | % 31
  sn4-> r4 r2 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 2/2 s1*2/2 | % 1
  s1*2/2 | % 2
  s1*2/2 | % 3
  s1*2/2 | % 4
  s1*2/2 | % 5
  s1*2/2 | % 6
  s1*2/2 | % 7
  s1*2/2 | % 8
  
  bd2 bd4 bd4 | % 9
  bd2 bd2 | % 10
  bd2 bd4 bd4 | % 11
  bd2. bd4 | % 12
  bd2 bd2 | % 13
  bd2 bd4 bd4 | % 14
  bd2 bd2 | % 15
  bd4 bd4 bd2 | % 16
  
  s1*2/2 | % 17
  bd4 bd4 bd2 | % 18
  bd2. bd4 | % 19
  bd2 bd4 bd4 | % 20
  bd4 bd4 bd2 | % 21
  bd2 bd2 | % 22
  bd4 bd4 bd2 | % 23
  bd2 bd4 bd4 | % 24
  
  bd2. bd4 | % 25
  bd2 bd2 | % 26
  bd2. bd4 | % 27
  bd2 bd4 bd4 | % 28
  bd2 bd2 | % 29
  bd4 bd4 bd2 | % 30
  bd2 bd2 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s4 s2.\mf
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 }
\score { \header { piece = "No. 30" number = "30" opus = "Snare: quiet, long strokes under the melody. This example features a drag: two quick grace notes before the main note; keep the two small notes soft and close, then play the main note strongly. It also uses flam taps and a 9-stroke roll. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Andante" 4 = 74 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  r2 sn4^\markup { \tiny "R" } \appoggiatura { sn32[ sn32] } sn4->^\markup { \tiny "rrL" } | % 8
  \break
  \mark \default sn4 r4 sn8 sn8 sn4 | % 9
  r4 sn4 r4 sn4 | % 10
  sn4 sn4 sn4 sn4 | % 11
  sn4 r4 sn8 sn8 sn4 | % 12
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 13
  sn4 r8 sn8 sn4 sn4 | % 14
  sn4 r4 sn4 sn4 | % 15
  r8 sn8 r8 sn8 \acciaccatura sn8 sn8^\markup { \tiny "lR" } sn8^\markup { \tiny "L" } \acciaccatura sn8 sn8^\markup { \tiny "rL" } sn8^\markup { \tiny "R" } | % 16
  \break
  \tempo "Più mosso" 4 = 79 \mark \default r4 sn4 r4 sn4 | % 17
  sn4 r4 sn8 sn8 sn4 | % 18
  sn4 r8 sn8 sn4 sn4 | % 19
  r4 sn4 r4 sn4 | % 20
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 r8 sn8 sn4 sn4 | % 23
  r8 sn8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 24
  \break
  \mark \default sn4 r4 sn4 sn4 | % 25
  sn4 r8 sn8 sn4 sn4 | % 26
  sn4 sn4 sn4 sn4 | % 27
  sn4 r4 sn4 sn4 | % 28
  r4 sn4 r4 sn4 | % 29
  sn4 r4 sn4 sn4 | % 30
  r4 sn4 sn8 sn8 sn8 sn8 | % 31
  sn1:32-> | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd4 bd4 bd2 | % 9
  bd1 | % 10
  bd4 bd4 bd2 | % 11
  bd2 bd2 | % 12
  bd2. bd4 | % 13
  bd4 bd4 bd2 | % 14
  bd2. bd4 | % 15
  bd2 bd2 | % 16
  
  s1*4/4 | % 17
  bd2 bd4 bd4 | % 18
  bd4 bd4 bd2 | % 19
  bd2 bd2 | % 20
  bd2 bd2 | % 21
  bd2. bd4 | % 22
  bd2 bd2 | % 23
  bd4 bd4 bd2 | % 24
  
  bd2 bd4 bd4 | % 25
  bd2. bd4 | % 26
  bd2 bd4 bd4 | % 27
  bd2 bd2 | % 28
  bd1 | % 29
  bd2 bd2 | % 30
  bd1 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s4 s2.\f
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\mf
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 } }

\bookpart { \paper { system-system-spacing = #'((basic-distance . 11.5) (minimum-distance . 8) (padding . 1.5) (stretchability . 1)) } \header { title = "No. 31" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 31" number = "31" opus = "Snare: a syncopated, offbeat pulse. This example features a 7-stroke roll: three double strokes and an accented final note. It also uses flam taps and a smooth, closed (buzz) roll. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Allegro moderato" 4 = 100 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  r4 r8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn4->^\markup { \tiny "R" } | % 8
  \break
  \mark \default sn4 r4 sn4 sn4 | % 9
  sn4 r8 sn8 sn4 sn4 | % 10
  r4 sn4 r4 sn4 | % 11
  sn4 r4 sn4 sn4 | % 12
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 13
  sn4 r4 sn8 sn8 sn4 | % 14
  r4 sn4 sn8 sn8 sn8 sn8 | % 15
  r8 sn8 r8 sn8 \acciaccatura sn8 sn8^\markup { \tiny "lR" } sn8^\markup { \tiny "L" } \acciaccatura sn8 sn8^\markup { \tiny "rL" } sn8^\markup { \tiny "R" } | % 16
  \break
  \mark \default r4 sn4 r4 sn4 | % 17
  r4 sn4 r4 sn4 | % 18
  r4 sn4 sn8 sn8 sn8 sn8 | % 19
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 20
  sn4 r4 sn4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 r8 sn8 sn4 sn4 | % 23
  sn4 r4 sn2:32-> | % 24
  \break
  \mark \default sn4 r4 sn8 sn8 sn4 | % 25
  sn4 r8 sn8 sn4 sn4 | % 26
  r4 sn4 r4 sn4 | % 27
  sn4 r4 sn8 sn8 sn4 | % 28
  r4 sn4 sn8 sn8 sn8 sn8 | % 29
  sn4 r4 sn4 sn4 | % 30
  sn4 r4 sn8 sn8 sn4 | % 31
  \acciaccatura sn8 sn4-> r4 r2 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd4 bd4 bd2 | % 9
  bd2 bd2 | % 10
  bd4 bd4 bd2 | % 11
  bd2 bd2 | % 12
  bd2 bd2 | % 13
  bd2 bd4 bd4 | % 14
  bd2 bd2 | % 15
  bd2. bd4 | % 16
  
  s1*4/4 | % 17
  bd4 bd4 bd2 | % 18
  bd2. bd4 | % 19
  bd2 bd2 | % 20
  bd2. bd4 | % 21
  bd2 bd2 | % 22
  bd2. bd4 | % 23
  bd2 bd4 bd4 | % 24
  
  bd2 bd2 | % 25
  bd1 | % 26
  bd2 bd2 | % 27
  bd2 bd4 bd4 | % 28
  bd1 | % 29
  bd4 bd4 bd2 | % 30
  bd1 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s4 s2.\mf
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 }
\score { \header { piece = "No. 32" number = "32" opus = "Snare: a bouncy, dancing pulse. Keep the strokes even, the accents clear and the entrances clean. Bass drum: the first beat of each group." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 12/8 \tempo "Allegretto" 4. = 38 \mark \default sn8-> sn8 sn8 sn8-> sn8 sn8 r4. r4. | % 1
  sn4.-> sn8 sn8 sn8 r4. r4. | % 2
  sn8-> sn8 sn8 sn4.-> r4. r4. | % 3
  sn4.-> sn16 sn16 sn16 sn16 sn16 sn16 r4. r4. | % 4
  sn8-> sn8 sn8 sn8-> sn8 sn8 r4. r4. | % 5
  sn4.-> sn8 sn8 sn8 r4. r4. | % 6
  sn8-> sn8 sn8 sn4.-> r4. r4. | % 7
  sn4.-> sn16 sn16 sn16 sn16 sn16 sn16 r4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 8
  \break
  \mark \default r4. sn4. r4. r4. | % 9
  sn4. sn4. r4. r4. | % 10
  sn4. sn8 sn8 sn8 r4. r4. | % 11
  r4. sn8 sn8 sn8-> r4. r4. | % 12
  r4. sn4. r4. r4. | % 13
  sn4. sn4. r4. r4. | % 14
  sn4. sn8 sn8 sn8 r4. r4. | % 15
  r4. sn8 sn8 sn8-> r4. r4. | % 16
  \break
  \tempo "Più mosso" 4. = 41 \mark \default sn8-> sn8 sn8 sn8-> sn8 sn8 r4. r4. | % 17
  sn4.-> sn8 sn8 sn8 r4. r4. | % 18
  sn8-> sn8 sn8 sn4.-> r4. r4. | % 19
  sn4.-> sn16 sn16 sn16 sn16 sn16 sn16 r4. r4. | % 20
  sn8-> sn8 sn8 sn8-> sn8 sn8 r4. r4. | % 21
  sn4.-> sn8 sn8 sn8 r4. r4. | % 22
  sn8-> sn8 sn8 sn4.-> r4. r4. | % 23
  sn4.-> sn16 sn16 sn16 sn16 sn16 sn16 r4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 24
  \break
  \mark \default sn8-> sn8 sn8 sn8-> sn8 sn8 r4. r4. | % 25
  sn4.-> sn8 sn8 sn8 r4. r4. | % 26
  sn8-> sn8 sn8 sn4.-> r4. r4. | % 27
  sn4.-> sn16 sn16 sn16 sn16 sn16 sn16 r4. r4. | % 28
  sn8-> sn8 sn8 sn8-> sn8 sn8 r4. r4. | % 29
  sn4.-> sn8 sn8 sn8 r4. r4. | % 30
  sn8-> sn8 sn8 sn4.-> r4. r4. | % 31
  sn4.-> r4. r4. r4. | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 12/8 bd4. bd4. r4. r4. | % 1
  bd4. bd4 bd8 r4. r4. | % 2
  bd4. bd4. r4. r4. | % 3
  bd4. bd8 bd8 r8 r4. r4. | % 4
  bd4. bd4. r4. r4. | % 5
  bd4. bd4 bd8 r4. r4. | % 6
  bd4. bd4. r4. r4. | % 7
  bd4. bd8 bd8 r8 r4. r4. | % 8
  
  bd4. r4. r4. r4. | % 9
  bd4. bd4. r4. r4. | % 10
  bd4. r4. r4. r4. | % 11
  bd4. bd8 bd8 r8 r4. r4. | % 12
  bd4. r4. r4. r4. | % 13
  bd4. bd4. r4. r4. | % 14
  bd4. r4. r4. r4. | % 15
  bd4. bd8 bd8 r8 r4. r4. | % 16
  
  bd4. bd4. r4. r4. | % 17
  bd4. bd4 bd8 r4. r4. | % 18
  bd4. bd4. r4. r4. | % 19
  bd4. bd8 bd8 r8 r4. r4. | % 20
  bd4. bd4. r4. r4. | % 21
  bd4. bd4 bd8 r4. r4. | % 22
  bd4. bd4. r4. r4. | % 23
  bd4. bd8 bd8 r8 r4. r4. | % 24
  
  bd4. bd4. r4. r4. | % 25
  bd4. bd4 bd8 r4. r4. | % 26
  bd4. bd4. r4. r4. | % 27
  bd4. bd8 bd8 r8 r4. r4. | % 28
  bd4. bd4. r4. r4. | % 29
  bd4. bd4 bd8 r4. r4. | % 30
  bd4. bd4. r4. r4. | % 31
  bd4. r4. r4. r4. | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1\mf s2
  s1 s2
  s1 s2
  s1 s2
  s1 s2
  s1 s2
  s1 s2
  s1 s2
  s1\mp s2
  s1 s2
  s1 s2
  s1 s2
  s1\< s2
  s1 s2
  s1 s2
  s1\! s2
  s1\f s2
  s1 s2
  s1 s2
  s1 s2
  s1\< s2
  s1 s2
  s1 s2
  s1\! s2
  s1\mf s2
  s1 s2
  s1 s2
  s1 s2
  s1\> s2
  s1 s2
  s1^\markup { \italic "rit." } s2
  s1\!\mp s2 } } >>
 } }

\bookpart {  \header { title = "No. 33" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 33" number = "33" opus = "Snare: quiet, long strokes under the melody. This example features flam taps: a flam, then a single tap, with hands alternating; keep the taps lighter than the flams. It also uses a drag and a smooth, closed (buzz) roll. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Adagio" 4 = 64 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  r2 \acciaccatura sn8 sn8^\markup { \tiny "lR" } sn8^\markup { \tiny "L" } \acciaccatura sn8 sn8^\markup { \tiny "rL" } sn8^\markup { \tiny "R" } | % 8
  \break
  \mark \default r4 sn4 r4 sn4 | % 9
  sn4 r4 sn8 sn8 sn4 | % 10
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 11
  r4 sn4 r4 sn4 | % 12
  r4 sn4 sn8 sn8 sn8 sn8 | % 13
  sn4 r4 sn4 sn4 | % 14
  sn4 r4 sn8 sn8 sn4 | % 15
  r4 sn4 sn4^\markup { \tiny "R" } \appoggiatura { sn32[ sn32] } sn4->^\markup { \tiny "rrL" } | % 16
  \break
  \mark \default r4 sn4 r4 sn4 | % 17
  r4 sn4 sn8 sn8 sn8 sn8 | % 18
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 19
  r4 sn4 r4 sn4 | % 20
  r4 sn4 r4 sn4 | % 21
  sn4 r8 sn8 sn4 sn4 | % 22
  sn4 r4 sn4 sn4 | % 23
  r4 sn4 sn2:32-> | % 24
  \break
  \mark \default sn4 r4 sn4 sn4 | % 25
  sn4 r8 sn8 sn4 sn4 | % 26
  sn4 sn4 sn4 sn4 | % 27
  sn4 r4 sn4 sn4 | % 28
  r4 sn4 sn8 sn8 sn8 sn8 | % 29
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 30
  r4 sn4 r4 sn4 | % 31
  sn1:32-> | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd2. bd4 | % 10
  bd2 bd2 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd2. bd4 | % 14
  bd2 bd2 | % 15
  bd2 bd4 bd4 | % 16
  
  s1*4/4 | % 17
  bd2 bd2 | % 18
  bd2. bd4 | % 19
  bd4 bd4 bd2 | % 20
  bd2 bd2 | % 21
  bd2 bd2 | % 22
  bd2 bd2 | % 23
  bd2 bd4 bd4 | % 24
  
  bd1 | % 25
  bd2. bd4 | % 26
  bd1 | % 27
  bd2 bd2 | % 28
  bd1 | % 29
  bd2. bd4 | % 30
  bd1 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s4 s2.\mf
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 }
\score { \header { piece = "No. 34" number = "34" opus = "Snare: a gentle lilt on beats 2 and 3. This example features a flam: a quiet grace note played from a low stick just before the main note, which comes from a high stick; the two sounds are almost together. It also uses a smooth, closed (buzz) roll and a paradiddle (R L R R, L R L L). Bass drum: soft and round on beat 1 of every bar." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 3/4 \tempo "Moderato waltz" 4 = 124 \mark \default r4 sn4 sn4 | % 1
  sn8 sn8 sn4 sn4-> | % 2
  r4 sn4-> sn8 sn8 | % 3
  r4 \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 4
  r4 sn4 sn4 | % 5
  r4 sn8 sn8 sn4-> | % 6
  sn8 sn8 sn4 sn4-> | % 7
  r4 sn2:32-> | % 8
  \break
  \mark \default r4 sn4 sn4 | % 9
  sn8 sn8 sn4 sn4-> | % 10
  r4 sn8 sn8 sn4-> | % 11
  r4 sn2:32-> | % 12
  r4 sn4 sn4 | % 13
  r4 sn8 sn8 sn4-> | % 14
  sn4 sn4 sn4 | % 15
  r4 sn16->^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16->^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } | % 16
  \break
  \tempo "Più mosso" 4 = 133 \mark \default r4 sn4 sn4 | % 17
  sn4 sn4 sn4 | % 18
  sn8 sn8 sn4 sn4-> | % 19
  sn4-> sn16->^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16->^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } | % 20
  r4 sn8 sn8 sn4-> | % 21
  sn4-> r4 sn8 sn8 | % 22
  sn4 sn4 sn4 | % 23
  r4 \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 24
  \break
  \mark \default sn4 r4 sn8 sn8 | % 25
  sn4 sn4 sn4 | % 26
  r4 sn4 sn4 | % 27
  sn4 r4 sn8 sn8 | % 28
  r4 sn8 sn8 sn4 | % 29
  r4 sn4 sn4 | % 30
  sn4 sn4 sn4 | % 31
  \acciaccatura sn8 sn4-> r4 r4 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 3/4 bd4 bd4 r4 | % 1
  bd4 r8 bd8 r4 | % 2
  bd4 bd4 r4 | % 3
  bd2. | % 4
  bd4 bd4 r4 | % 5
  bd2. | % 6
  bd4 bd4 r4 | % 7
  bd2. | % 8
  
  bd2. | % 9
  bd2. | % 10
  bd2. | % 11
  bd2 bd4 | % 12
  bd4 bd4 r4 | % 13
  bd2. | % 14
  bd4 bd4 r4 | % 15
  bd4 r8 bd8 r4 | % 16
  
  bd2. | % 17
  bd4 bd4 r4 | % 18
  bd2. | % 19
  bd2 bd4 | % 20
  bd2. | % 21
  bd4 r8 bd8 r4 | % 22
  bd2. | % 23
  bd2. | % 24
  
  bd2. | % 25
  bd4 bd4 r4 | % 26
  bd2. | % 27
  bd2 bd4 | % 28
  bd2. | % 29
  bd4 bd4 r4 | % 30
  bd2. | % 31
  bd2. | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s2.\mp
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.\mf
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s2.\f
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s2.\mf
  s2.
  s2.
  s2.
  s2.\>
  s2.
  s2.^\markup { \italic "rit." }
  s2.\!\mp } } >>
 } }

\bookpart {  \header { title = "No. 35" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 35" number = "35" opus = "Snare: quiet, long strokes under the melody. This example features a flam: a quiet grace note played from a low stick just before the main note, which comes from a high stick; the two sounds are almost together. It also uses a drag and a 9-stroke roll. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Allegretto" 4 = 86 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  r2 \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 8
  \break
  \mark \default sn4 r4 sn8 sn8 sn4 | % 9
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 10
  sn4 r4 sn4 sn4 | % 11
  sn4 r4 sn8 sn8 sn4 | % 12
  sn4 r8 sn8 sn4 sn4 | % 13
  sn4 r4 sn8 sn8 sn4 | % 14
  r4 sn4 sn8 sn8 sn8 sn8 | % 15
  sn4 r8 sn8 sn4^\markup { \tiny "R" } \appoggiatura { sn32[ sn32] } sn4->^\markup { \tiny "rrL" } | % 16
  \break
  \mark \default r4 sn4 r4 sn4 | % 17
  r4 sn4 sn8 sn8 sn8 sn8 | % 18
  sn4 sn4 sn4 sn4 | % 19
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 20
  r4 sn4 r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  r4 sn4 sn8 sn8 sn8 sn8 | % 23
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 24
  \break
  \mark \default r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 25
  sn4 r8 sn8 sn4 sn4 | % 26
  sn4 r4 sn4 sn4 | % 27
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 28
  r4 sn4 sn8 sn8 sn8 sn8 | % 29
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 30
  sn4 sn4 sn4 sn4 | % 31
  sn4-> r4 r2 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd4 bd4 | % 9
  bd2 bd2 | % 10
  bd2 bd4 bd4 | % 11
  bd4 bd4 bd2 | % 12
  bd1 | % 13
  bd2 bd4 bd4 | % 14
  bd1 | % 15
  bd2 bd2 | % 16
  
  s1*4/4 | % 17
  bd2 bd2 | % 18
  bd2. bd4 | % 19
  bd1 | % 20
  bd4 bd4 bd2 | % 21
  bd2 bd2 | % 22
  bd4 bd4 bd2 | % 23
  bd2 bd2 | % 24
  
  bd2 bd2 | % 25
  bd1 | % 26
  bd2 bd2 | % 27
  bd2 bd2 | % 28
  bd2 bd4 bd4 | % 29
  bd4 bd4 bd2 | % 30
  bd2 bd4 bd4 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s4 s2.\mf
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 }
\score { \header { piece = "No. 36" number = "36" opus = "Snare: a steady two-step pulse. This example features a 5-stroke roll: two double strokes and an accented final note, written as four sixteenths and an accent. It also uses a drag and a smooth, closed (buzz) roll. Bass drum: two short, firm steps per bar with the tuba." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 2/2 \tempo "Maestoso" 2 = 46 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  r2 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 8
  \break
  \mark \default sn4 r8 sn8 sn4 sn4 | % 9
  sn4 r4 sn8 sn8 sn4 | % 10
  sn4 r4 sn4 sn4 | % 11
  sn4 r8 sn8 sn4 sn4 | % 12
  r4 sn4 r4 sn4 | % 13
  sn4 r4 sn8 sn8 sn4 | % 14
  sn4 r8 sn8 sn4 sn4 | % 15
  r4 sn4 sn4^\markup { \tiny "R" } \appoggiatura { sn32[ sn32] } sn4->^\markup { \tiny "rrL" } | % 16
  \break
  \tempo "Più mosso" 2 = 49 \mark \default r4 sn4 r4 sn4 | % 17
  sn4 r4 sn4 sn4 | % 18
  sn4 r8 sn8 sn4 sn4 | % 19
  sn4 r4 sn8 sn8 sn4 | % 20
  r4 sn4 r4 sn4 | % 21
  sn4 r4 sn4 sn4 | % 22
  sn4 r4 sn8 sn8 sn4 | % 23
  r4 sn4 sn2:32-> | % 24
  \break
  \mark \default sn4-> sn4 sn4-> sn4 | % 25
  sn8 sn8 sn4-> sn8 sn8 sn4-> | % 26
  sn4-> r8 sn8 sn4-> sn4 | % 27
  sn8 sn8 sn4-> sn2:32-> | % 28
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 29
  sn4-> r8 sn8 sn4-> sn4 | % 30
  sn8-> sn8 sn8 sn8 sn8-> sn8 sn8 sn8 | % 31
  sn1:32-> | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 2/2 s1*2/2 | % 1
  s1*2/2 | % 2
  s1*2/2 | % 3
  s1*2/2 | % 4
  s1*2/2 | % 5
  s1*2/2 | % 6
  s1*2/2 | % 7
  s1*2/2 | % 8
  
  bd4 bd4 bd2 | % 9
  bd2 bd2 | % 10
  bd4 bd4 bd2 | % 11
  bd2. bd4 | % 12
  bd1 | % 13
  bd2 bd2 | % 14
  bd1 | % 15
  bd2 bd2 | % 16
  
  s1*2/2 | % 17
  bd2 bd4 bd4 | % 18
  bd1 | % 19
  bd4 bd4 bd2 | % 20
  bd2 bd4 bd4 | % 21
  bd4 bd4 bd2 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd1 | % 26
  bd2. bd4 | % 27
  bd2 bd2 | % 28
  bd2 bd2 | % 29
  bd1 | % 30
  bd2 bd2 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s4 s2.\f
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\ff
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 } }

\bookpart {  \header { title = "No. 37" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 37" number = "37" opus = "Snare: quiet, long strokes under the melody. This example features a smooth, closed (buzz) roll: press the sticks lightly and let the sound stay even from start to finish. It also uses a flam and a 9-stroke roll. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 2/2 \tempo "Adagio" 4 = 70 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  r2 sn2:32-> | % 8
  \break
  \mark \default sn4 r4 sn8 sn8 sn4 | % 9
  r4 sn4 sn8 sn8 sn8 sn8 | % 10
  r4 sn4 r4 sn4 | % 11
  sn4 r4 sn8 sn8 sn4 | % 12
  sn4 sn4 sn4 sn4 | % 13
  sn4 r4 sn8 sn8 sn4 | % 14
  r4 sn4 sn8 sn8 sn8 sn8 | % 15
  sn4 sn4 \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 16
  \break
  \mark \default r4 sn4 r4 sn4 | % 17
  sn4 r4 sn4 sn4 | % 18
  sn4 r8 sn8 sn4 sn4 | % 19
  sn4 r4 sn8 sn8 sn4 | % 20
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 21
  r4 sn4 sn8 sn8 sn8 sn8 | % 22
  r4 sn4 r4 sn4 | % 23
  r8 sn8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 24
  \break
  \mark \default sn4 r4 sn8 sn8 sn4 | % 25
  r4 sn4 r4 sn4 | % 26
  sn4 r4 sn4 sn4 | % 27
  sn4 r4 sn8 sn8 sn4 | % 28
  sn4 r4 sn4 sn4 | % 29
  sn4 r4 sn8 sn8 sn4 | % 30
  r4 sn4 r4 sn4 | % 31
  \acciaccatura sn8 sn4-> r4 r2 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 2/2 s1*2/2 | % 1
  s1*2/2 | % 2
  s1*2/2 | % 3
  s1*2/2 | % 4
  s1*2/2 | % 5
  s1*2/2 | % 6
  s1*2/2 | % 7
  s1*2/2 | % 8
  
  bd2. bd4 | % 9
  bd1 | % 10
  bd2. bd4 | % 11
  bd2 bd2 | % 12
  bd2 bd4 bd4 | % 13
  bd2 bd2 | % 14
  bd2 bd4 bd4 | % 15
  bd4 bd4 bd2 | % 16
  
  s1*2/2 | % 17
  bd2 bd2 | % 18
  bd2 bd2 | % 19
  bd1 | % 20
  bd2 bd4 bd4 | % 21
  bd2 bd2 | % 22
  bd2 bd4 bd4 | % 23
  bd2 bd2 | % 24
  
  bd4 bd4 bd2 | % 25
  bd2. bd4 | % 26
  bd4 bd4 bd2 | % 27
  bd2 bd2 | % 28
  bd2 bd2 | % 29
  bd2 bd4 bd4 | % 30
  bd2 bd2 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s4 s2.\f
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\mf
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 }
\score { \header { piece = "No. 38" number = "38" opus = "Snare: quiet, long strokes under the melody. Keep the strokes even, the accents clear and the entrances clean. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 3,2 5/4 \tempo "Moderato" 4 = 56 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default r4 sn4 r2 r4 | % 9
  sn4 sn4 r2 r4 | % 10
  sn4 r4 r2 r4 | % 11
  r4 sn8 sn8-> r2 r4 | % 12
  r4 sn4 r2 r4 | % 13
  sn4 sn4 r2 r4 | % 14
  sn4 r4 r2 r4 | % 15
  r4 sn8 sn8-> r2 r4 | % 16
  \break
  \tempo "Più mosso" 4 = 60 \mark \default r4 sn4 r2 r4 | % 17
  sn4 sn4 r2 r4 | % 18
  sn4 r4 r2 r4 | % 19
  r4 sn8 sn8-> r2 r4 | % 20
  r4 sn4 r2 r4 | % 21
  sn4 sn4 r2 r4 | % 22
  sn4 r4 r2 r4 | % 23
  r4 sn8 sn8-> r2 r4 | % 24
  \break
  \mark \default r4 sn4 r2 r4 | % 25
  sn4 sn4 r2 r4 | % 26
  sn4 r4 r2 r4 | % 27
  r4 sn8 sn8-> r2 r4 | % 28
  r4 sn4 r2 r4 | % 29
  sn4 sn4 r2 r4 | % 30
  sn4 r4 r2 r4 | % 31
  sn4-> r4 r2 r4 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 3,2 5/4 s1*5/4 | % 1
  s1*5/4 | % 2
  s1*5/4 | % 3
  s1*5/4 | % 4
  s1*5/4 | % 5
  s1*5/4 | % 6
  s1*5/4 | % 7
  s1*5/4 | % 8
  
  bd2 r2 r4 | % 9
  bd2 r2 r4 | % 10
  bd4 bd4 r2 r4 | % 11
  bd2 r2 r4 | % 12
  bd2 r2 r4 | % 13
  bd2 r2 r4 | % 14
  bd4 bd4 r2 r4 | % 15
  bd2 r2 r4 | % 16
  
  s1*5/4 | % 17
  bd2 r2 r4 | % 18
  bd4 bd4 r2 r4 | % 19
  bd2 r2 r4 | % 20
  bd2 r2 r4 | % 21
  bd2 r2 r4 | % 22
  bd4 bd4 r2 r4 | % 23
  bd2 r2 r4 | % 24
  
  bd2 r2 r4 | % 25
  bd2 r2 r4 | % 26
  bd4 bd4 r2 r4 | % 27
  bd2 r2 r4 | % 28
  bd2 r2 r4 | % 29
  bd2 r2 r4 | % 30
  bd4 bd4 r2 r4 | % 31
  bd2 r2 r4 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1 s4
  s1 s4
  s1 s4
  s1 s4
  s1 s4
  s1 s4
  s1 s4
  s1 s4
  s1\mp s4
  s1 s4
  s1 s4
  s1 s4
  s1\< s4
  s1 s4
  s1 s4
  s1\! s4
  s4 s1\mf
  s1 s4
  s1 s4
  s1 s4
  s1\< s4
  s1 s4
  s1 s4
  s1\! s4
  s1\f s4
  s1 s4
  s1 s4
  s1 s4
  s1\> s4
  s1 s4
  s1^\markup { \italic "rit." } s4
  s1\!\mp s4 } } >>
 } }

\bookpart {  \header { title = "No. 39" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 39" number = "39" opus = "Snare: quiet, long strokes under the melody. This example features flam taps: a flam, then a single tap, with hands alternating; keep the taps lighter than the flams. It also uses a drag and a 9-stroke roll. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Moderato" 4 = 94 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  r2 \acciaccatura sn8 sn8^\markup { \tiny "lR" } sn8^\markup { \tiny "L" } \acciaccatura sn8 sn8^\markup { \tiny "rL" } sn8^\markup { \tiny "R" } | % 8
  \break
  \mark \default sn4 r4 sn8 sn8 sn4 | % 9
  r4 sn4 sn8 sn8 sn8 sn8 | % 10
  r4 sn4 r4 sn4 | % 11
  sn4 r4 sn8 sn8 sn4 | % 12
  r4 sn4 r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 r4 sn8 sn8 sn4 | % 15
  r4 sn4 sn4^\markup { \tiny "R" } \appoggiatura { sn32[ sn32] } sn4->^\markup { \tiny "rrL" } | % 16
  \break
  \mark \default r4 sn4 r4 sn4 | % 17
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 18
  sn4 r4 sn4 sn4 | % 19
  r4 sn4 sn8 sn8 sn8 sn8 | % 20
  r4 sn4 r4 sn4 | % 21
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 22
  sn4 sn4 sn4 sn4 | % 23
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 24
  \break
  \mark \default sn4 r4 sn8 sn8 sn4 | % 25
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 26
  r4 sn4 sn8 sn8 sn8 sn8 | % 27
  sn4 r4 sn8 sn8 sn4 | % 28
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 29
  sn4 r8 sn8 sn4 sn4 | % 30
  sn4 r4 sn8 sn8 sn4 | % 31
  sn1:32-> | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd2 bd2 | % 10
  bd2 bd2 | % 11
  bd1 | % 12
  bd2. bd4 | % 13
  bd2 bd2 | % 14
  bd2. bd4 | % 15
  bd1 | % 16
  
  s1*4/4 | % 17
  bd2. bd4 | % 18
  bd4 bd4 bd2 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd1 | % 22
  bd2 bd2 | % 23
  bd4 bd4 bd2 | % 24
  
  bd2 bd2 | % 25
  bd4 bd4 bd2 | % 26
  bd2 bd2 | % 27
  bd2 bd4 bd4 | % 28
  bd2 bd2 | % 29
  bd1 | % 30
  bd2 bd2 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s4 s2.\mf
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 }
\score { \header { piece = "No. 40" number = "40" opus = "Snare: a gentle lilt on beats 2 and 3. This example features a flam: a quiet grace note played from a low stick just before the main note, which comes from a high stick; the two sounds are almost together. It also uses a 5-stroke roll. Bass drum: soft and round on beat 1 of every bar." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 3/4 \tempo "Adagio" 4 = 56 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  r4 \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 8
  \break
  \mark \default r4 sn4 sn4 | % 9
  r4 sn8 sn8 sn4-> | % 10
  sn8 sn8 sn4 sn4-> | % 11
  r4 \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 12
  r4 sn4-> sn8 sn8 | % 13
  sn4 sn4 sn4 | % 14
  sn8 sn8 sn4 sn4-> | % 15
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 16
  \break
  \tempo "Più mosso" 4 = 60 \mark \default r4 sn4 sn4 | % 17
  r4 sn8 sn8 sn4 | % 18
  sn4 sn4 sn4 | % 19
  sn4 r4 sn8 sn8 | % 20
  sn4 r4 sn8 sn8 | % 21
  sn4 sn4 sn4 | % 22
  r4 sn8 sn8 sn4 | % 23
  sn4 \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 24
  \break
  \mark \default r4 sn4 sn4 | % 25
  sn8 sn8 sn4 sn4 | % 26
  r4 sn8 sn8 sn4 | % 27
  r4 sn4 sn4 | % 28
  sn4 sn4 sn4 | % 29
  sn8 sn8 sn4 sn4 | % 30
  r4 sn8 sn8 sn4 | % 31
  \acciaccatura sn8 sn4-> r4 r4 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 3/4 s1*3/4 | % 1
  s1*3/4 | % 2
  s1*3/4 | % 3
  s1*3/4 | % 4
  s1*3/4 | % 5
  s1*3/4 | % 6
  s1*3/4 | % 7
  s1*3/4 | % 8
  
  bd2. | % 9
  bd2. | % 10
  bd4 bd4 r4 | % 11
  bd4 r8 bd8 r4 | % 12
  bd2 bd4 | % 13
  bd2. | % 14
  bd2 bd4 | % 15
  bd4 r8 bd8 r4 | % 16
  
  s1*3/4 | % 17
  bd2. | % 18
  bd4 bd4 r4 | % 19
  bd4 r8 bd8 r4 | % 20
  bd2. | % 21
  bd2. | % 22
  bd2. | % 23
  bd4 r8 bd8 r4 | % 24
  
  bd2. | % 25
  bd4 r8 bd8 r4 | % 26
  bd2. | % 27
  bd2. | % 28
  bd2. | % 29
  bd2. | % 30
  bd2. | % 31
  bd2. | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.\p
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s4 s2\mp
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s2.\p
  s2.
  s2.
  s2.
  s2.\>
  s2.
  s2.^\markup { \italic "rit." }
  s2.\!\mp } } >>
 } }

\bookpart {  \header { title = "No. 41" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 41" number = "41" opus = "Snare: a gentle lilt on beats 2 and 3. This example features a flam: a quiet grace note played from a low stick just before the main note, which comes from a high stick; the two sounds are almost together. It also uses a smooth, closed (buzz) roll and a 5-stroke roll. Bass drum: soft and round on beat 1 of every bar." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 3/4 \tempo "Tempo di valse" 4 = 112 \mark \default r4 sn8 sn8 sn4-> | % 1
  r4 sn4-> sn8 sn8 | % 2
  r4 sn4 sn4 | % 3
  r4 \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 4
  sn4 sn4 sn4 | % 5
  r4 sn4 sn4 | % 6
  r4 sn4-> sn8 sn8 | % 7
  sn4 sn2:32-> | % 8
  \break
  \mark \default r4 sn4 sn4 | % 9
  sn4 sn4 sn4 | % 10
  sn8 sn8 sn4 sn4-> | % 11
  r4 sn2:32-> | % 12
  sn8 sn8 sn4 sn4-> | % 13
  r4 sn8 sn8 sn4-> | % 14
  sn4-> r4 sn8 sn8 | % 15
  sn8 sn8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 16
  \break
  \mark \default r4 sn4 sn4 | % 17
  sn4 sn4 sn4 | % 18
  sn4-> r4 sn8 sn8 | % 19
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 20
  r4 sn8 sn8 sn4-> | % 21
  r4 sn4-> sn8 sn8 | % 22
  r4 sn4 sn4 | % 23
  r4 \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 24
  \break
  \mark \default sn4 r4 sn8 sn8 | % 25
  sn4 sn4 sn4 | % 26
  r4 sn4 sn8 sn8 | % 27
  sn4 r4 sn8 sn8 | % 28
  r4 sn8 sn8 sn4 | % 29
  sn4 r4 sn8 sn8 | % 30
  r4 sn4 sn4 | % 31
  sn4-> r4 r4 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 3/4 bd4 bd4 r4 | % 1
  bd2. | % 2
  bd4 bd4 r4 | % 3
  bd2 bd4 | % 4
  bd2. | % 5
  bd4 bd4 r4 | % 6
  bd2. | % 7
  bd2. | % 8
  
  bd2. | % 9
  bd2. | % 10
  bd4 bd4 r4 | % 11
  bd4 r8 bd8 r4 | % 12
  bd2 bd4 | % 13
  bd4 r8 bd8 r4 | % 14
  bd2 bd4 | % 15
  bd2. | % 16
  
  bd2. | % 17
  bd4 bd4 r4 | % 18
  bd2. | % 19
  bd4 r8 bd8 r4 | % 20
  bd4 bd4 r4 | % 21
  bd2. | % 22
  bd4 bd4 r4 | % 23
  bd2 bd4 | % 24
  
  bd4 r8 bd8 r4 | % 25
  bd4 bd4 r4 | % 26
  bd4 r8 bd8 r4 | % 27
  bd2. | % 28
  bd2. | % 29
  bd2 bd4 | % 30
  bd2. | % 31
  bd2. | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s2.\mp
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.\mf
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s2.\f
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s2.\mf
  s2.
  s2.
  s2.
  s2.\>
  s2.
  s2.^\markup { \italic "rit." }
  s2.\!\mp } } >>
 }
\score { \header { piece = "No. 42" number = "42" opus = "Snare: a gentle lilt on beats 2 and 3. This example features a smooth, closed (buzz) roll: press the sticks lightly and let the sound stay even from start to finish. It also uses a 7-stroke roll and a 9-stroke roll. Bass drum: soft and round on beat 1 of every bar." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Allegretto" 4 = 100 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  r2 sn2:32-> | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 100 \mark \default r4 sn4 sn4 | % 9
  r4 sn8 sn8 sn4-> | % 10
  sn8 sn8 sn4 sn4-> | % 11
  sn4-> sn2:32-> | % 12
  sn4 sn4 sn4 | % 13
  r4 sn8 sn8 sn4-> | % 14
  r4 sn4-> sn8 sn8 | % 15
  r8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn4->^\markup { \tiny "R" } | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 108 \mark \default r4 sn4 r4 sn4 | % 17
  r4 sn4 r4 sn4 | % 18
  sn4 r4 sn4 sn4 | % 19
  sn4 sn4 sn4 sn4 | % 20
  sn4 r4 sn8 sn8 sn4 | % 21
  r4 sn4 sn8 sn8 sn8 sn8 | % 22
  sn4 r8 sn8 sn4 sn4 | % 23
  sn4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 24
  \break
  \mark \default r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 25
  sn4 r8 sn8 sn4 sn4 | % 26
  sn4 r4 sn4 sn4 | % 27
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 28
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 29
  r4 sn4 sn8 sn8 sn8 sn8 | % 30
  sn4 r4 sn4 sn4 | % 31
  sn1:32-> | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  \time 3/4 bd2. | % 9
  bd4 bd4 r4 | % 10
  bd2. | % 11
  bd2. | % 12
  bd2. | % 13
  bd4 bd4 r4 | % 14
  bd2. | % 15
  bd2. | % 16
  
  \time 4/4 s1*4/4 | % 17
  bd2. bd4 | % 18
  bd2 bd2 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd2 bd2 | % 22
  bd2 bd2 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd1 | % 26
  bd2 bd2 | % 27
  bd2 bd2 | % 28
  bd2 bd4 bd4 | % 29
  bd2 bd2 | % 30
  bd2 bd4 bd4 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s2.\mp
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s4 s2.\mf
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 } }

\bookpart {  \header { title = "No. 43" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 43" number = "43" opus = "Snare: quiet, long strokes under the melody. This example features a paradiddle (R L R R, L R L L): the accent falls on the first note of each group, and the hands alternate through it. It also uses flam taps and a smooth, closed (buzz) roll. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 3/4 \tempo "Andante" 4 = 74 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  r4 sn16->^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16->^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } | % 8
  \break
  \mark \default r4 sn8 sn8 sn4 | % 9
  sn4 sn4 sn4 | % 10
  r4 sn4 sn8 sn8 | % 11
  r4 sn8 sn8 sn4 | % 12
  sn4 r4 sn8 sn8 | % 13
  r4 sn4 sn8 sn8 | % 14
  r4 sn8 sn8 sn4 | % 15
  sn4 \acciaccatura sn8 sn8^\markup { \tiny "lR" } sn8^\markup { \tiny "L" } \acciaccatura sn8 sn8^\markup { \tiny "rL" } sn8^\markup { \tiny "R" } | % 16
  \break
  \mark \default r4 sn4 sn4 | % 17
  sn4 sn4 sn4 | % 18
  r4 sn4 sn8 sn8 | % 19
  sn4 r4 sn8 sn8 | % 20
  sn4 r4 sn8 sn8 | % 21
  r4 sn4 sn8 sn8 | % 22
  sn4 sn4 sn4 | % 23
  sn4 sn2:32-> | % 24
  \break
  \mark \default r4 sn4 sn8 sn8 | % 25
  sn4 sn4 sn4 | % 26
  r4 sn4 sn4 | % 27
  r4 sn4 sn8 sn8 | % 28
  sn8 sn8 sn4 sn4 | % 29
  sn4 sn4 sn4 | % 30
  r4 sn8 sn8 sn4 | % 31
  \acciaccatura sn8 sn4-> r4 r4 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 3/4 s1*3/4 | % 1
  s1*3/4 | % 2
  s1*3/4 | % 3
  s1*3/4 | % 4
  s1*3/4 | % 5
  s1*3/4 | % 6
  s1*3/4 | % 7
  s1*3/4 | % 8
  
  bd2 bd4 | % 9
  bd2. | % 10
  bd2 bd4 | % 11
  bd4 bd4 r4 | % 12
  bd2 bd4 | % 13
  bd2. | % 14
  bd2 bd4 | % 15
  bd2. | % 16
  
  s1*3/4 | % 17
  bd2. | % 18
  bd2. | % 19
  bd2. | % 20
  bd2. | % 21
  bd2. | % 22
  bd2. | % 23
  bd2. | % 24
  
  bd2. | % 25
  bd4 r8 bd8 r4 | % 26
  bd2. | % 27
  bd2 bd4 | % 28
  bd2. | % 29
  bd4 bd4 r4 | % 30
  bd2. | % 31
  bd2. | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.\mp
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s4 s2\mf
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s2.\f
  s2.
  s2.
  s2.
  s2.\>
  s2.
  s2.^\markup { \italic "rit." }
  s2.\!\mp } } >>
 }
\score { \header { piece = "No. 44" number = "44" opus = "Snare: quiet, long strokes under the melody. Keep the strokes even, the accents clear and the entrances clean. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 3,2 5/4 \tempo "Moderato" 4 = 64 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default r4 sn4 r2 r4 | % 9
  sn4 sn4 r2 r4 | % 10
  sn4 r4 r2 r4 | % 11
  r4 sn8 sn8-> r2 r4 | % 12
  r4 sn4 r2 r4 | % 13
  sn4 sn4 r2 r4 | % 14
  sn4 r4 r2 r4 | % 15
  r4 sn8 sn8-> r2 r4 | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default r4 sn4 r2 r4 | % 17
  sn4 sn4 r2 r4 | % 18
  sn4 r4 r2 r4 | % 19
  r4 sn8 sn8-> r2 r4 | % 20
  r4 sn4 r2 r4 | % 21
  sn4 sn4 r2 r4 | % 22
  sn4 r4 r2 r4 | % 23
  r4 sn8 sn8-> r2 r4 | % 24
  \break
  \mark \default r4 sn4 r2 r4 | % 25
  sn4 sn4 r2 r4 | % 26
  sn4 r4 r2 r4 | % 27
  r4 sn8 sn8-> r2 r4 | % 28
  r4 sn4 r2 r4 | % 29
  sn4 sn4 r2 r4 | % 30
  sn4 r4 r2 r4 | % 31
  sn4-> r4 r2 r4 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 3,2 5/4 s1*5/4 | % 1
  s1*5/4 | % 2
  s1*5/4 | % 3
  s1*5/4 | % 4
  s1*5/4 | % 5
  s1*5/4 | % 6
  s1*5/4 | % 7
  s1*5/4 | % 8
  
  bd2 r2 r4 | % 9
  bd2 r2 r4 | % 10
  bd4 bd4 r2 r4 | % 11
  bd2 r2 r4 | % 12
  bd2 r2 r4 | % 13
  bd2 r2 r4 | % 14
  bd4 bd4 r2 r4 | % 15
  bd2 r2 r4 | % 16
  
  s1*5/4 | % 17
  bd2 r2 r4 | % 18
  bd4 bd4 r2 r4 | % 19
  bd2 r2 r4 | % 20
  bd2 r2 r4 | % 21
  bd2 r2 r4 | % 22
  bd4 bd4 r2 r4 | % 23
  bd2 r2 r4 | % 24
  
  bd2 r2 r4 | % 25
  bd2 r2 r4 | % 26
  bd4 bd4 r2 r4 | % 27
  bd2 r2 r4 | % 28
  bd2 r2 r4 | % 29
  bd2 r2 r4 | % 30
  bd4 bd4 r2 r4 | % 31
  bd2 r2 r4 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1 s4
  s1 s4
  s1 s4
  s1 s4
  s1 s4
  s1 s4
  s1 s4
  s1 s4
  s1\mp s4
  s1 s4
  s1 s4
  s1 s4
  s1\< s4
  s1 s4
  s1 s4
  s1\! s4
  s4 s1\f
  s1 s4
  s1 s4
  s1 s4
  s1\< s4
  s1 s4
  s1 s4
  s1\! s4
  s1\mf s4
  s1 s4
  s1 s4
  s1 s4
  s1\> s4
  s1 s4
  s1^\markup { \italic "rit." } s4
  s1\!\mp s4 } } >>
 } }

\bookpart {  \header { title = "No. 45" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 45" number = "45" opus = "Snare: quiet, long strokes under the melody. This example features a 7-stroke roll: three double strokes and an accented final note. It also uses a smooth, closed (buzz) roll and a 9-stroke roll. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 2/2 \tempo "Moderato" 4 = 80 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  r4 r8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn4->^\markup { \tiny "R" } | % 8
  \break
  \mark \default sn4 r4 sn8 sn8 sn4 | % 9
  r4 sn4 r4 sn4 | % 10
  r4 sn4 sn8 sn8 sn8 sn8 | % 11
  sn4 r4 sn8 sn8 sn4 | % 12
  sn4 r8 sn8 sn4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 15
  sn4 r8 sn8 sn2:32-> | % 16
  \break
  \mark \default r4 sn4 r4 sn4 | % 17
  sn4 r4 sn4 sn4 | % 18
  sn4 r4 sn8 sn8 sn4 | % 19
  r4 sn4 r4 sn4 | % 20
  sn4 r8 sn8 sn4 sn4 | % 21
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 22
  sn4 r4 sn4 sn4 | % 23
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 24
  \break
  \mark \default r4 sn4 r4 sn4 | % 25
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 26
  r4 sn4 sn8 sn8 sn8 sn8 | % 27
  r4 sn4 r4 sn4 | % 28
  sn4 r8 sn8 sn4 sn4 | % 29
  r4 sn4 r4 sn4 | % 30
  r4 sn4 sn8 sn8 sn8 sn8 | % 31
  sn1:32-> | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 2/2 s1*2/2 | % 1
  s1*2/2 | % 2
  s1*2/2 | % 3
  s1*2/2 | % 4
  s1*2/2 | % 5
  s1*2/2 | % 6
  s1*2/2 | % 7
  s1*2/2 | % 8
  
  bd4 bd4 bd2 | % 9
  bd2 bd2 | % 10
  bd4 bd4 bd2 | % 11
  bd2 bd4 bd4 | % 12
  bd4 bd4 bd2 | % 13
  bd2 bd2 | % 14
  bd4 bd4 bd2 | % 15
  bd1 | % 16
  
  s1*2/2 | % 17
  bd2. bd4 | % 18
  bd4 bd4 bd2 | % 19
  bd1 | % 20
  bd4 bd4 bd2 | % 21
  bd2 bd2 | % 22
  bd4 bd4 bd2 | % 23
  bd2. bd4 | % 24
  
  bd2 bd2 | % 25
  bd4 bd4 bd2 | % 26
  bd2 bd2 | % 27
  bd1 | % 28
  bd1 | % 29
  bd4 bd4 bd2 | % 30
  bd1 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s4 s2.\mf
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 }
\score { \header { piece = "No. 46" number = "46" opus = "Snare: a steady backbeat. This example features a 9-stroke roll: four double strokes and an accented final note. It also uses a 7-stroke roll and a 5-stroke roll. Bass drum: lock with the bass line." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Rock" 4 = 118 \mark \default r4 sn4-> r4 sn4-> | % 1
  r4 sn4-> r8 sn8 sn4-> | % 2
  r8 sn8 sn4-> sn4 sn4-> | % 3
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 4
  r4 sn4-> r4 sn4-> | % 5
  r4 sn4-> r8 sn8 sn4-> | % 6
  r8 sn8 sn4-> sn4 sn4-> | % 7
  r4 r8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn4->^\markup { \tiny "R" } | % 8
  \break
  \mark \default r4 sn4-> r4 sn4-> | % 9
  r4 sn4-> r8 sn8 sn4-> | % 10
  r8 sn8 sn4-> sn4 sn4-> | % 11
  r4 r8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn4->^\markup { \tiny "R" } | % 12
  r4 sn4-> r4 sn4-> | % 13
  r4 sn4-> r8 sn8 sn4-> | % 14
  r8 sn8 sn4-> sn4 sn4-> | % 15
  r4 sn4-> sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 16
  \break
  \tempo "Più mosso" 4 = 127 \mark \default r4 sn4-> r4 sn4-> | % 17
  r4 sn4-> r8 sn8 sn4-> | % 18
  r8 sn8 sn4-> sn4 sn4-> | % 19
  r4 sn4-> sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 20
  r4 sn4-> r4 sn4-> | % 21
  r4 sn4-> r8 sn8 sn4-> | % 22
  r8 sn8 sn4-> sn4 sn4-> | % 23
  r4 sn4-> sn2:32-> | % 24
  \break
  \mark \default r4 sn4-> r4 sn4-> | % 25
  r4 sn4-> r8 sn8 sn4-> | % 26
  r8 sn8 sn4-> sn4 sn4-> | % 27
  r4 sn4-> sn2:32-> | % 28
  r4 sn4-> r4 sn4-> | % 29
  r4 sn4-> r8 sn8 sn4-> | % 30
  r8 sn8 sn4-> sn4 sn4-> | % 31
  \acciaccatura sn8 sn4-> r4 r2 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 bd2 bd2 | % 1
  bd4 r8 bd8 bd2 | % 2
  bd8 bd8 r4 bd4 bd4 | % 3
  bd2 bd8 bd8 r4 | % 4
  bd2 bd2 | % 5
  bd4 r8 bd8 bd2 | % 6
  bd8 bd8 r4 bd4 bd4 | % 7
  bd2 bd8 bd8 r4 | % 8
  
  bd2 bd2 | % 9
  bd4 r8 bd8 bd2 | % 10
  bd8 bd8 r4 bd4 bd4 | % 11
  bd2 bd8 bd8 r4 | % 12
  bd2 bd2 | % 13
  bd4 r8 bd8 bd2 | % 14
  bd8 bd8 r4 bd4 bd4 | % 15
  bd2 bd8 bd8 r4 | % 16
  
  bd2 bd2 | % 17
  bd4 r8 bd8 bd2 | % 18
  bd8 bd8 r4 bd4 bd4 | % 19
  bd2 bd8 bd8 r4 | % 20
  bd2 bd2 | % 21
  bd4 r8 bd8 bd2 | % 22
  bd8 bd8 r4 bd4 bd4 | % 23
  bd2 bd8 bd8 r4 | % 24
  
  bd2 bd2 | % 25
  bd4 r8 bd8 bd2 | % 26
  bd8 bd8 r4 bd4 bd4 | % 27
  bd2 bd8 bd8 r4 | % 28
  bd2 bd2 | % 29
  bd4 r8 bd8 bd2 | % 30
  bd8 bd8 r4 bd4 bd4 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1\mf
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\ff
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 } }

\bookpart {  \header { title = "No. 47" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 47" number = "47" opus = "Snare: quiet, long strokes under the melody. Keep the strokes even, the accents clear and the entrances clean. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 12/8 \tempo "Andante" 4. = 36 \mark \default R1*12/8 | % 1
  R1*12/8 | % 2
  R1*12/8 | % 3
  R1*12/8 | % 4
  R1*12/8 | % 5
  R1*12/8 | % 6
  R1*12/8 | % 7
  R1*12/8 | % 8
  \break
  \mark \default r4. sn4. r4. r4. | % 9
  sn4. sn4. r4. r4. | % 10
  sn4. sn8 sn8 sn8 r4. r4. | % 11
  r4. sn8 sn8 sn8-> r4. r4. | % 12
  r4. sn4. r4. r4. | % 13
  sn4. sn4. r4. r4. | % 14
  sn4. sn8 sn8 sn8 r4. r4. | % 15
  r4. sn8 sn8 sn8-> r4. r4. | % 16
  \break
  \mark \default r4. sn4. r4. r4. | % 17
  sn4. sn4. r4. r4. | % 18
  sn4. sn8 sn8 sn8 r4. r4. | % 19
  r4. sn8 sn8 sn8-> r4. r4. | % 20
  r4. sn4. r4. r4. | % 21
  sn4. sn4. r4. r4. | % 22
  sn4. sn8 sn8 sn8 r4. r4. | % 23
  r4. sn8 sn8 sn8-> r4. r4. | % 24
  \break
  \mark \default r4. sn4. r4. r4. | % 25
  sn4. sn4. r4. r4. | % 26
  sn4. sn8 sn8 sn8 r4. r4. | % 27
  r4. sn8 sn8 sn8-> r4. r4. | % 28
  r4. sn4. r4. r4. | % 29
  sn4. sn4. r4. r4. | % 30
  sn4. sn8 sn8 sn8 r4. r4. | % 31
  sn4.-> r4. r4. r4. | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 12/8 s1*12/8 | % 1
  s1*12/8 | % 2
  s1*12/8 | % 3
  s1*12/8 | % 4
  s1*12/8 | % 5
  s1*12/8 | % 6
  s1*12/8 | % 7
  s1*12/8 | % 8
  
  bd4. r4. r4. r4. | % 9
  bd4. bd4. r4. r4. | % 10
  bd4. r4. r4. r4. | % 11
  bd4. bd8 bd8 r8 r4. r4. | % 12
  bd4. r4. r4. r4. | % 13
  bd4. bd4. r4. r4. | % 14
  bd4. r4. r4. r4. | % 15
  bd4. bd8 bd8 r8 r4. r4. | % 16
  
  s1*12/8 | % 17
  bd4. bd4. r4. r4. | % 18
  bd4. r4. r4. r4. | % 19
  bd4. bd8 bd8 r8 r4. r4. | % 20
  bd4. r4. r4. r4. | % 21
  bd4. bd4. r4. r4. | % 22
  bd4. r4. r4. r4. | % 23
  bd4. bd8 bd8 r8 r4. r4. | % 24
  
  bd4. r4. r4. r4. | % 25
  bd4. bd4. r4. r4. | % 26
  bd4. r4. r4. r4. | % 27
  bd4. bd8 bd8 r8 r4. r4. | % 28
  bd4. r4. r4. r4. | % 29
  bd4. bd4. r4. r4. | % 30
  bd4. r4. r4. r4. | % 31
  bd4. r4. r4. r4. | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1 s2
  s1 s2
  s1 s2
  s1 s2
  s1 s2
  s1 s2
  s1 s2
  s1 s2
  s1\p s2
  s1 s2
  s1 s2
  s1 s2
  s1\< s2
  s1 s2
  s1 s2
  s1\! s2
  s4. s1\mp s8
  s1 s2
  s1 s2
  s1 s2
  s1\< s2
  s1 s2
  s1 s2
  s1\! s2
  s1\p s2
  s1 s2
  s1 s2
  s1 s2
  s1\> s2
  s1 s2
  s1^\markup { \italic "rit." } s2
  s1\!\mp s2 } } >>
 }
\score { \header { piece = "No. 48" number = "48" opus = "Snare: quiet, long strokes under the melody. This example features flam taps: a flam, then a single tap, with hands alternating; keep the taps lighter than the flams. It also uses a flam and a smooth, closed (buzz) roll. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Adagio" 4 = 60 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  r2 \acciaccatura sn8 sn8^\markup { \tiny "lR" } sn8^\markup { \tiny "L" } \acciaccatura sn8 sn8^\markup { \tiny "rL" } sn8^\markup { \tiny "R" } | % 8
  \break
  \mark \default r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 9
  sn4 r4 sn8 sn8 sn4 | % 10
  r4 sn4 sn8 sn8 sn8 sn8 | % 11
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 12
  sn4 r4 sn4 sn4 | % 13
  r4 sn4 sn8 sn8 sn8 sn8 | % 14
  r4 sn4 r4 sn4 | % 15
  sn4 r4 \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 16
  \break
  \tempo "Più mosso" 4 = 64 \mark \default r4 sn4 r4 sn4 | % 17
  r4 sn4 sn8 sn8 sn8 sn8 | % 18
  sn4 r4 sn8 sn8 sn4 | % 19
  sn4 sn4 sn4 sn4 | % 20
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 21
  r4 sn4 sn8 sn8 sn8 sn8 | % 22
  sn4 sn4 sn4 sn4 | % 23
  r8 sn8 r8 sn8 sn2:32-> | % 24
  \break
  \mark \default sn4 r8 sn8 sn4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  r4 sn4 sn8 sn8 sn8 sn8 | % 27
  sn4 r8 sn8 sn4 sn4 | % 28
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 29
  r4 sn4 sn8 sn8 sn8 sn8 | % 30
  sn4 r4 sn4 sn4 | % 31
  sn1:32-> | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd2. bd4 | % 10
  bd2 bd2 | % 11
  bd2 bd2 | % 12
  bd1 | % 13
  bd2 bd4 bd4 | % 14
  bd1 | % 15
  bd2 bd2 | % 16
  
  s1*4/4 | % 17
  bd2 bd4 bd4 | % 18
  bd1 | % 19
  bd2. bd4 | % 20
  bd4 bd4 bd2 | % 21
  bd2 bd2 | % 22
  bd4 bd4 bd2 | % 23
  bd1 | % 24
  
  bd2 bd4 bd4 | % 25
  bd2 bd2 | % 26
  bd2 bd4 bd4 | % 27
  bd2 bd2 | % 28
  bd4 bd4 bd2 | % 29
  bd2 bd4 bd4 | % 30
  bd4 bd4 bd2 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s4 s2.\mf
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 } }

\bookpart {  \header { title = "No. 49" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 49" number = "49" opus = "Snare: quiet, long strokes under the melody. This example features a paradiddle (R L R R, L R L L): the accent falls on the first note of each group, and the hands alternate through it. It also uses a smooth, closed (buzz) roll and a 9-stroke roll. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 2/2 \tempo "Allegro" 4 = 82 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  r2 sn16->^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16->^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } | % 8
  \break
  \mark \default sn4 r4 sn8 sn8 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 r4 sn4 sn4 | % 11
  sn4 r4 sn8 sn8 sn4 | % 12
  sn4 r4 sn8 sn8 sn4 | % 13
  sn4 r8 sn8 sn4 sn4 | % 14
  sn4 r4 sn4 sn4 | % 15
  sn4 r4 sn2:32-> | % 16
  \break
  \mark \default r4 sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 r4 sn8 sn8 sn4 | % 19
  sn4 r4 sn4 sn4 | % 20
  sn4 r8 sn8 sn4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 r4 sn8 sn8 sn4 | % 23
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 24
  \break
  \mark \default r4 sn4 r4 sn4 | % 25
  sn4 r4 sn8 sn8 sn4 | % 26
  sn4 r8 sn8 sn4 sn4 | % 27
  r4 sn4 r4 sn4 | % 28
  sn4 r8 sn8 sn4 sn4 | % 29
  sn4 r4 sn4 sn4 | % 30
  sn4 r4 sn8 sn8 sn4 | % 31
  \acciaccatura sn8 sn4-> r4 r2 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 2/2 s1*2/2 | % 1
  s1*2/2 | % 2
  s1*2/2 | % 3
  s1*2/2 | % 4
  s1*2/2 | % 5
  s1*2/2 | % 6
  s1*2/2 | % 7
  s1*2/2 | % 8
  
  bd4 bd4 bd2 | % 9
  bd2 bd2 | % 10
  bd4 bd4 bd2 | % 11
  bd2. bd4 | % 12
  bd1 | % 13
  bd2 bd4 bd4 | % 14
  bd1 | % 15
  bd4 bd4 bd2 | % 16
  
  s1*2/2 | % 17
  bd2 bd2 | % 18
  bd2 bd2 | % 19
  bd1 | % 20
  bd2 bd4 bd4 | % 21
  bd1 | % 22
  bd2 bd4 bd4 | % 23
  bd2. bd4 | % 24
  
  bd4 bd4 bd2 | % 25
  bd2 bd2 | % 26
  bd4 bd4 bd2 | % 27
  bd2 bd2 | % 28
  bd2 bd4 bd4 | % 29
  bd2. bd4 | % 30
  bd2 bd4 bd4 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s4 s2.\mf
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 }
\score { \header { piece = "No. 50" number = "50" opus = "Snare: a bouncy, dancing pulse. This example features a 9-stroke roll: four double strokes and an accented final note. It also uses a 5-stroke roll and a drag. Bass drum: the first beat of each group." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 6/8 \tempo "Allegretto" 4. = 74 \mark \default sn8-> sn8 sn8 sn8-> sn8 sn8 | % 1
  sn4.-> sn8 sn8 sn8 | % 2
  sn8-> sn8 sn8 sn4.-> | % 3
  r8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn8->^\markup { \tiny "L" } | % 4
  sn8-> sn8 sn8 sn8-> sn8 sn8 | % 5
  sn4.-> sn8 sn8 sn8 | % 6
  sn8-> sn8 sn8 sn4.-> | % 7
  r4 sn16 sn16 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn8->^\markup { \tiny "L" } | % 8
  \break
  \mark \default r4. sn4. | % 9
  sn4. sn4. | % 10
  sn4. sn8 sn8 sn8 | % 11
  r4. sn8 sn8 sn8-> | % 12
  r4. sn4. | % 13
  sn4. sn4. | % 14
  sn4. sn8 sn8 sn8 | % 15
  r4. sn8^\markup { \tiny "R" } sn8^\markup { \tiny "L" } \appoggiatura { sn32[ sn32] } sn8->^\markup { \tiny "llR" } | % 16
  \break
  \tempo "Più mosso" 4. = 79 \mark \default sn8-> sn8 sn8 sn8-> sn8 sn8 | % 17
  sn4.-> sn8 sn8 sn8 | % 18
  sn8-> sn8 sn8 sn4.-> | % 19
  sn4.-> sn8^\markup { \tiny "R" } sn8^\markup { \tiny "L" } \appoggiatura { sn32[ sn32] } sn8->^\markup { \tiny "llR" } | % 20
  sn8-> sn8 sn8 sn8-> sn8 sn8 | % 21
  sn4.-> sn8 sn8 sn8 | % 22
  sn8-> sn8 sn8 sn4.-> | % 23
  r4 sn16 sn16 sn4.:32-> | % 24
  \break
  \mark \default sn8-> sn8 sn8 sn8-> sn8 sn8 | % 25
  sn4.-> sn8 sn8 sn8 | % 26
  sn8-> sn8 sn8 sn4.-> | % 27
  sn4.-> sn4.:32-> | % 28
  sn8-> sn8 sn8 sn8-> sn8 sn8 | % 29
  sn4.-> sn8 sn8 sn8 | % 30
  sn8-> sn8 sn8 sn4.-> | % 31
  sn4.-> r4. | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 6/8 bd4. bd4. | % 1
  bd4. bd4 bd8 | % 2
  bd4. bd4. | % 3
  bd4. bd8 bd8 r8 | % 4
  bd4. bd4. | % 5
  bd4. bd4 bd8 | % 6
  bd4. bd4. | % 7
  bd4. bd8 bd8 r8 | % 8
  
  bd2. | % 9
  bd4. bd4. | % 10
  bd2. | % 11
  bd4. bd8 bd8 r8 | % 12
  bd2. | % 13
  bd4. bd4. | % 14
  bd2. | % 15
  bd4. bd8 bd8 r8 | % 16
  
  bd4. bd4. | % 17
  bd4. bd4 bd8 | % 18
  bd4. bd4. | % 19
  bd4. bd8 bd8 r8 | % 20
  bd4. bd4. | % 21
  bd4. bd4 bd8 | % 22
  bd4. bd4. | % 23
  bd4. bd8 bd8 r8 | % 24
  
  bd4. bd4. | % 25
  bd4. bd4 bd8 | % 26
  bd4. bd4. | % 27
  bd4. bd8 bd8 r8 | % 28
  bd4. bd4. | % 29
  bd4. bd4 bd8 | % 30
  bd4. bd4. | % 31
  bd2. | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s2.\mf
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.\mp
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s2.\f
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s2.\mf
  s2.
  s2.
  s2.
  s2.\>
  s2.
  s2.^\markup { \italic "rit." }
  s2.\!\mp } } >>
 } }

\bookpart {  \header { title = "No. 51" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 51" number = "51" opus = "Snare: quiet, long strokes under the melody. This example features a flam: a quiet grace note played from a low stick just before the main note, which comes from a high stick; the two sounds are almost together. It also uses a 5-stroke roll and a 9-stroke roll. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Andante" 4 = 66 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  r2 \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 8
  \break
  \mark \default sn4 r4 sn8 sn8 sn4 | % 9
  r4 sn4 r4 sn4 | % 10
  sn4 sn4 sn4 sn4 | % 11
  sn4 r4 sn8 sn8 sn4 | % 12
  r4 sn4 r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 r4 sn8 sn8 sn4 | % 15
  r4 sn4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 16
  \break
  \mark \default r4 sn4 r4 sn4 | % 17
  sn4 r4 sn8 sn8 sn4 | % 18
  r4 sn4 r4 sn4 | % 19
  sn4 sn4 sn4 sn4 | % 20
  r4 sn4 r4 sn4 | % 21
  sn4 r4 sn8 sn8 sn4 | % 22
  sn4 r8 sn8 sn4 sn4 | % 23
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 24
  \break
  \mark \default sn4 r4 sn4 sn4 | % 25
  r4 sn4 sn8 sn8 sn8 sn8 | % 26
  sn4 r8 sn8 sn4 sn4 | % 27
  sn4 r4 sn4 sn4 | % 28
  sn4 r4 sn8 sn8 sn4 | % 29
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 30
  r4 sn4 r4 sn4 | % 31
  sn1:32-> | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2. bd4 | % 9
  bd2 bd2 | % 10
  bd2. bd4 | % 11
  bd2 bd4 bd4 | % 12
  bd1 | % 13
  bd2 bd4 bd4 | % 14
  bd1 | % 15
  bd2 bd2 | % 16
  
  s1*4/4 | % 17
  bd2 bd2 | % 18
  bd1 | % 19
  bd2 bd2 | % 20
  bd1 | % 21
  bd2 bd2 | % 22
  bd1 | % 23
  bd4 bd4 bd2 | % 24
  
  bd1 | % 25
  bd2 bd2 | % 26
  bd1 | % 27
  bd2 bd2 | % 28
  bd2 bd2 | % 29
  bd4 bd4 bd2 | % 30
  bd2 bd2 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s4 s2.\f
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\mf
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 }
\score { \header { piece = "No. 52" number = "52" opus = "Snare: a light, even, off-beat dance. This example features a 9-stroke roll: four double strokes and an accented final note. It also uses a 5-stroke roll and a 7-stroke roll. Bass drum: lock with the bass line, soft and short." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Bossa nova" 4 = 112 \mark \default ss4 r8 ss8 r4 ss4 | % 1
  r4 ss4 ss4 r4 | % 2
  ss4 r8 ss8 r4 ss4 | % 3
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 4
  ss4 r8 ss8 r4 ss4 | % 5
  r4 ss4 ss4 r4 | % 6
  ss4 r8 ss8 r4 ss4 | % 7
  r4 ss4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 112 \mark \default r4 sn4 sn4 | % 9
  r4 sn8 sn8 sn4-> | % 10
  sn4 sn4 sn4 | % 11
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 12
  r4 sn4 sn4 | % 13
  sn8 sn8 sn4 sn4-> | % 14
  sn4 sn4 sn4 | % 15
  r8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn4->^\markup { \tiny "R" } | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 120 \mark \default ss4 r8 ss8 r4 ss4 | % 17
  r4 ss4 ss4 r4 | % 18
  ss4 r8 ss8 r4 ss4 | % 19
  r4 ss8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn4->^\markup { \tiny "R" } | % 20
  ss4 r8 ss8 r4 ss4 | % 21
  r4 ss4 ss4 r4 | % 22
  ss4 r8 ss8 r4 ss4 | % 23
  r4 ss4 sn2:32-> | % 24
  \break
  \mark \default ss4 r8 ss8 r4 ss4 | % 25
  r4 ss4 ss4 r4 | % 26
  ss4 r8 ss8 r4 ss4 | % 27
  r4 ss4 sn2:32-> | % 28
  ss4 r8 ss8 r4 ss4 | % 29
  r4 ss4 ss4 r4 | % 30
  ss4 r8 ss8 r4 ss4 | % 31
  \acciaccatura sn8 sn4-> r4 r2 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 bd4 r8 bd8 bd4 r8 bd8 | % 1
  bd4 r8 bd8 bd4 bd4 | % 2
  bd4 r8 bd8 bd4 r8 bd8 | % 3
  bd4 r8 bd8 bd4 bd4 | % 4
  bd4 r8 bd8 bd4 r8 bd8 | % 5
  bd4 r8 bd8 bd4 bd4 | % 6
  bd4 r8 bd8 bd4 r8 bd8 | % 7
  bd4 r8 bd8 bd4 bd4 | % 8
  
  \time 3/4 bd2. | % 9
  bd4 bd4 r4 | % 10
  bd2 bd4 | % 11
  bd2. | % 12
  bd4 r8 bd8 r4 | % 13
  bd2. | % 14
  bd4 r8 bd8 r4 | % 15
  bd2 bd4 | % 16
  
  \time 4/4 bd4 r8 bd8 bd4 r8 bd8 | % 17
  bd4 r8 bd8 bd4 bd4 | % 18
  bd4 r8 bd8 bd4 r8 bd8 | % 19
  bd4 r8 bd8 bd4 bd4 | % 20
  bd4 r8 bd8 bd4 r8 bd8 | % 21
  bd4 r8 bd8 bd4 bd4 | % 22
  bd4 r8 bd8 bd4 r8 bd8 | % 23
  bd4 r8 bd8 bd4 bd4 | % 24
  
  bd4 r8 bd8 bd4 r8 bd8 | % 25
  bd4 r8 bd8 bd4 bd4 | % 26
  bd4 r8 bd8 bd4 r8 bd8 | % 27
  bd4 r8 bd8 bd4 bd4 | % 28
  bd4 r8 bd8 bd4 r8 bd8 | % 29
  bd4 r8 bd8 bd4 bd4 | % 30
  bd4 r8 bd8 bd4 r8 bd8 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1\mf
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s2.\mp
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s1\mf
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 } }

\bookpart {  \header { title = "No. 53" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 53" number = "53" opus = "Snare: quiet, long strokes under the melody. Keep the strokes even, the accents clear and the entrances clean. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 3,2 5/4 \tempo "Moderato" 4 = 74 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default r4 sn4 r2 r4 | % 9
  sn4 sn4 r2 r4 | % 10
  sn4 r4 r2 r4 | % 11
  r4 sn8 sn8-> r2 r4 | % 12
  r4 sn4 r2 r4 | % 13
  sn4 sn4 r2 r4 | % 14
  sn4 r4 r2 r4 | % 15
  r4 sn8 sn8-> r2 r4 | % 16
  \break
  \mark \default r4 sn4 r2 r4 | % 17
  sn4 sn4 r2 r4 | % 18
  sn4 r4 r2 r4 | % 19
  r4 sn8 sn8-> r2 r4 | % 20
  r4 sn4 r2 r4 | % 21
  sn4 sn4 r2 r4 | % 22
  sn4 r4 r2 r4 | % 23
  r4 sn8 sn8-> r2 r4 | % 24
  \break
  \mark \default r4 sn4 r2 r4 | % 25
  sn4 sn4 r2 r4 | % 26
  sn4 r4 r2 r4 | % 27
  r4 sn8 sn8-> r2 r4 | % 28
  r4 sn4 r2 r4 | % 29
  sn4 sn4 r2 r4 | % 30
  sn4 r4 r2 r4 | % 31
  sn4-> r4 r2 r4 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 3,2 5/4 s1*5/4 | % 1
  s1*5/4 | % 2
  s1*5/4 | % 3
  s1*5/4 | % 4
  s1*5/4 | % 5
  s1*5/4 | % 6
  s1*5/4 | % 7
  s1*5/4 | % 8
  
  bd2 r2 r4 | % 9
  bd2 r2 r4 | % 10
  bd4 bd4 r2 r4 | % 11
  bd2 r2 r4 | % 12
  bd2 r2 r4 | % 13
  bd2 r2 r4 | % 14
  bd4 bd4 r2 r4 | % 15
  bd2 r2 r4 | % 16
  
  s1*5/4 | % 17
  bd2 r2 r4 | % 18
  bd4 bd4 r2 r4 | % 19
  bd2 r2 r4 | % 20
  bd2 r2 r4 | % 21
  bd2 r2 r4 | % 22
  bd4 bd4 r2 r4 | % 23
  bd2 r2 r4 | % 24
  
  bd2 r2 r4 | % 25
  bd2 r2 r4 | % 26
  bd4 bd4 r2 r4 | % 27
  bd2 r2 r4 | % 28
  bd2 r2 r4 | % 29
  bd2 r2 r4 | % 30
  bd4 bd4 r2 r4 | % 31
  bd2 r2 r4 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1 s4
  s1 s4
  s1 s4
  s1 s4
  s1 s4
  s1 s4
  s1 s4
  s1 s4
  s1\mp s4
  s1 s4
  s1 s4
  s1 s4
  s1\< s4
  s1 s4
  s1 s4
  s1\! s4
  s4 s1\mf
  s1 s4
  s1 s4
  s1 s4
  s1\< s4
  s1 s4
  s1 s4
  s1\! s4
  s1\f s4
  s1 s4
  s1 s4
  s1 s4
  s1\> s4
  s1 s4
  s1^\markup { \italic "rit." } s4
  s1\!\mp s4 } } >>
 }
\score { \header { piece = "No. 54" number = "54" opus = "Snare: quiet, long strokes under the melody. This example features a 5-stroke roll: two double strokes and an accented final note, written as four sixteenths and an accent. It also uses a smooth, closed (buzz) roll and a 9-stroke roll. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Lento" 4 = 58 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  r2 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 8
  \break
  \mark \default sn4 r8 sn8 sn4 sn4 | % 9
  r4 sn4 r4 sn4 | % 10
  sn4 r4 sn8 sn8 sn4 | % 11
  sn4 r8 sn8 sn4 sn4 | % 12
  sn4 r8 sn8 sn4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 r4 sn4 sn4 | % 15
  sn4 r8 sn8 sn2:32-> | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default r4 sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 r8 sn8 sn4 sn4 | % 19
  r4 sn4 sn8 sn8 sn8 sn8 | % 20
  sn4 r4 sn8 sn8 sn4 | % 21
  sn4 r4 sn4 sn4 | % 22
  r4 sn4 sn8 sn8 sn8 sn8 | % 23
  sn4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 24
  \break
  \mark \default r4 sn4 r4 sn4 | % 25
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 26
  sn4 r4 sn8 sn8 sn4 | % 27
  r4 sn4 r4 sn4 | % 28
  r4 sn4 r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  r4 sn4 sn8 sn8 sn8 sn8 | % 31
  sn1:32-> | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 bd4 bd2 | % 10
  bd2 bd2 | % 11
  bd2 bd2 | % 12
  bd2. bd4 | % 13
  bd2 bd4 bd4 | % 14
  bd2. bd4 | % 15
  bd1 | % 16
  
  s1*4/4 | % 17
  bd2. bd4 | % 18
  bd4 bd4 bd2 | % 19
  bd1 | % 20
  bd4 bd4 bd2 | % 21
  bd2 bd4 bd4 | % 22
  bd4 bd4 bd2 | % 23
  bd2. bd4 | % 24
  
  bd4 bd4 bd2 | % 25
  bd2 bd2 | % 26
  bd4 bd4 bd2 | % 27
  bd2. bd4 | % 28
  bd1 | % 29
  bd2 bd2 | % 30
  bd1 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\p
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s4 s2.\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\p
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 } }

\bookpart {  \header { title = "No. 55" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 55" number = "55" opus = "Snare: quiet, long strokes under the melody. This example features flam taps: a flam, then a single tap, with hands alternating; keep the taps lighter than the flams. It also uses a 7-stroke roll and a 9-stroke roll. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Allegro" 4 = 96 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  r2 \acciaccatura sn8 sn8^\markup { \tiny "lR" } sn8^\markup { \tiny "L" } \acciaccatura sn8 sn8^\markup { \tiny "rL" } sn8^\markup { \tiny "R" } | % 8
  \break
  \mark \default r4 sn4 sn8 sn8 sn8 sn8 | % 9
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 10
  sn4 r4 sn8 sn8 sn4 | % 11
  r4 sn4 sn8 sn8 sn8 sn8 | % 12
  r4 sn4 sn8 sn8 sn8 sn8 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 r8 sn8 sn4 sn4 | % 15
  r4 r8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn4->^\markup { \tiny "R" } | % 16
  \break
  \mark \default r4 sn4 r4 sn4 | % 17
  r4 sn4 r4 sn4 | % 18
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 19
  sn4 r4 sn8 sn8 sn4 | % 20
  sn4 r8 sn8 sn4 sn4 | % 21
  sn4 r4 sn8 sn8 sn4 | % 22
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 23
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 24
  \break
  \mark \default sn4 sn4 sn4 sn4 | % 25
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 26
  sn4 r8 sn8 sn4 sn4 | % 27
  sn4 sn4 sn4 sn4 | % 28
  r4 sn4 sn8 sn8 sn8 sn8 | % 29
  sn4 r4 sn8 sn8 sn4 | % 30
  r4 sn4 r4 sn4 | % 31
  \acciaccatura sn8 sn4-> r4 r2 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd2. bd4 | % 10
  bd2 bd2 | % 11
  bd2 bd2 | % 12
  bd2 bd2 | % 13
  bd2 bd2 | % 14
  bd2 bd2 | % 15
  bd1 | % 16
  
  s1*4/4 | % 17
  bd2 bd4 bd4 | % 18
  bd4 bd4 bd2 | % 19
  bd2 bd2 | % 20
  bd4 bd4 bd2 | % 21
  bd2 bd4 bd4 | % 22
  bd4 bd4 bd2 | % 23
  bd1 | % 24
  
  bd2 bd4 bd4 | % 25
  bd1 | % 26
  bd2 bd4 bd4 | % 27
  bd4 bd4 bd2 | % 28
  bd2 bd2 | % 29
  bd2 bd4 bd4 | % 30
  bd2 bd2 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s4 s2.\mf
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 }
\score { \header { piece = "No. 56" number = "56" opus = "Snare: a syncopated, offbeat pulse. Keep the strokes even, the accents clear and the entrances clean. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 3,2 5/4 \tempo "Vivace" 4 = 104 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default r4 sn4 r2 r4 | % 9
  sn4 sn4 r2 r4 | % 10
  sn4 r4 r2 r4 | % 11
  r4 sn8 sn8-> r2 r4 | % 12
  r4 sn4 r2 r4 | % 13
  sn4 sn4 r2 r4 | % 14
  sn4 r4 r2 r4 | % 15
  r4 sn8 sn8-> r2 r4 | % 16
  \break
  \tempo "Più mosso" 4 = 112 \mark \default r4 sn4 r2 r4 | % 17
  sn4 sn4 r2 r4 | % 18
  sn4 r4 r2 r4 | % 19
  r4 sn8 sn8-> r2 r4 | % 20
  r4 sn4 r2 r4 | % 21
  sn4 sn4 r2 r4 | % 22
  sn4 r4 r2 r4 | % 23
  r4 sn8 sn8-> r2 r4 | % 24
  \break
  \mark \default r4 sn4 r2 r4 | % 25
  sn4 sn4 r2 r4 | % 26
  sn4 r4 r2 r4 | % 27
  r4 sn8 sn8-> r2 r4 | % 28
  r4 sn4 r2 r4 | % 29
  sn4 sn4 r2 r4 | % 30
  sn4 r4 r2 r4 | % 31
  sn4-> r4 r2 r4 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 3,2 5/4 s1*5/4 | % 1
  s1*5/4 | % 2
  s1*5/4 | % 3
  s1*5/4 | % 4
  s1*5/4 | % 5
  s1*5/4 | % 6
  s1*5/4 | % 7
  s1*5/4 | % 8
  
  bd2 r2 r4 | % 9
  bd2 r2 r4 | % 10
  bd4 bd4 r2 r4 | % 11
  bd2 r2 r4 | % 12
  bd2 r2 r4 | % 13
  bd2 r2 r4 | % 14
  bd4 bd4 r2 r4 | % 15
  bd2 r2 r4 | % 16
  
  s1*5/4 | % 17
  bd2 r2 r4 | % 18
  bd4 bd4 r2 r4 | % 19
  bd2 r2 r4 | % 20
  bd2 r2 r4 | % 21
  bd2 r2 r4 | % 22
  bd4 bd4 r2 r4 | % 23
  bd2 r2 r4 | % 24
  
  bd2 r2 r4 | % 25
  bd2 r2 r4 | % 26
  bd4 bd4 r2 r4 | % 27
  bd2 r2 r4 | % 28
  bd2 r2 r4 | % 29
  bd2 r2 r4 | % 30
  bd4 bd4 r2 r4 | % 31
  bd2 r2 r4 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1 s4
  s1 s4
  s1 s4
  s1 s4
  s1 s4
  s1 s4
  s1 s4
  s1 s4
  s1\mp s4
  s1 s4
  s1 s4
  s1 s4
  s1\< s4
  s1 s4
  s1 s4
  s1\! s4
  s4 s1\mf
  s1 s4
  s1 s4
  s1 s4
  s1\< s4
  s1 s4
  s1 s4
  s1\! s4
  s1\f s4
  s1 s4
  s1 s4
  s1 s4
  s1\> s4
  s1 s4
  s1^\markup { \italic "rit." } s4
  s1\!\mp s4 } } >>
 } }

\bookpart {  \header { title = "No. 57" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 57" number = "57" opus = "Snare: a bouncy, dancing pulse. This example features a 9-stroke roll: four double strokes and an accented final note. It also uses a flam and a smooth, closed (buzz) roll. Bass drum: the first beat of each group." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 6/8 \tempo "Jig tempo" 4. = 62 \mark \default sn8-> sn8 sn8 sn8-> sn8 sn8 | % 1
  sn4.-> sn8 sn8 sn8 | % 2
  sn8-> sn8 sn8 sn4.-> | % 3
  r8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn8->^\markup { \tiny "L" } | % 4
  sn8-> sn8 sn8 sn8-> sn8 sn8 | % 5
  sn4.-> sn8 sn8 sn8 | % 6
  sn8-> sn8 sn8 sn4.-> | % 7
  r4 sn16 sn16 \acciaccatura sn8 sn8^\markup { \tiny "lR" } sn8^\markup { \tiny "L" } \acciaccatura sn8 sn8->^\markup { \tiny "lR" } | % 8
  \break
  \mark \default r4. sn4. | % 9
  sn4. sn4. | % 10
  sn4. sn8 sn8 sn8 | % 11
  r4. sn8 sn8 sn8-> | % 12
  r4. sn4. | % 13
  sn4. sn4. | % 14
  sn4. sn8 sn8 sn8 | % 15
  r4. sn4.:32-> | % 16
  \break
  \mark \default sn8-> sn8 sn8 sn8-> sn8 sn8 | % 17
  sn4.-> sn8 sn8 sn8 | % 18
  sn8-> sn8 sn8 sn4.-> | % 19
  sn4.-> sn4.:32-> | % 20
  sn8-> sn8 sn8 sn8-> sn8 sn8 | % 21
  sn4.-> sn8 sn8 sn8 | % 22
  sn8-> sn8 sn8 sn4.-> | % 23
  r8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn8->^\markup { \tiny "L" } | % 24
  \break
  \mark \default sn8-> sn8 sn8 sn8-> sn8 sn8 | % 25
  sn4.-> sn8 sn8 sn8 | % 26
  sn8-> sn8 sn8 sn4.-> | % 27
  r8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn8->^\markup { \tiny "L" } | % 28
  sn8-> sn8 sn8 sn8-> sn8 sn8 | % 29
  sn4.-> sn8 sn8 sn8 | % 30
  sn8-> sn8 sn8 sn4.-> | % 31
  sn2.:32-> | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 6/8 bd4. bd4. | % 1
  bd4. bd4 bd8 | % 2
  bd4. bd4. | % 3
  bd4. bd8 bd8 r8 | % 4
  bd4. bd4. | % 5
  bd4. bd4 bd8 | % 6
  bd4. bd4. | % 7
  bd4. bd8 bd8 r8 | % 8
  
  bd2. | % 9
  bd4. bd4. | % 10
  bd2. | % 11
  bd4. bd8 bd8 r8 | % 12
  bd2. | % 13
  bd4. bd4. | % 14
  bd2. | % 15
  bd4. bd8 bd8 r8 | % 16
  
  bd4. bd4. | % 17
  bd4. bd4 bd8 | % 18
  bd4. bd4. | % 19
  bd4. bd8 bd8 r8 | % 20
  bd4. bd4. | % 21
  bd4. bd4 bd8 | % 22
  bd4. bd4. | % 23
  bd4. bd8 bd8 r8 | % 24
  
  bd4. bd4. | % 25
  bd4. bd4 bd8 | % 26
  bd4. bd4. | % 27
  bd4. bd8 bd8 r8 | % 28
  bd4. bd4. | % 29
  bd4. bd4 bd8 | % 30
  bd4. bd4. | % 31
  bd2. | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s2.\mf
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.\mp
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s2.\f
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s2.\mf
  s2.
  s2.
  s2.
  s2.\>
  s2.
  s2.^\markup { \italic "rit." }
  s2.\!\mp } } >>
 }
\score { \header { piece = "No. 58" number = "58" opus = "Snare: quiet, long strokes under the melody. This example features flam taps: a flam, then a single tap, with hands alternating; keep the taps lighter than the flams. It also uses a smooth, closed (buzz) roll and a flam. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 3/4 \tempo "Andante" 4 = 62 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  r4 \acciaccatura sn8 sn8^\markup { \tiny "lR" } sn8^\markup { \tiny "L" } \acciaccatura sn8 sn8^\markup { \tiny "rL" } sn8^\markup { \tiny "R" } | % 8
  \break
  \mark \default r4 sn8 sn8 sn4 | % 9
  sn4 sn4 sn4 | % 10
  r4 sn4 sn8 sn8 | % 11
  r4 sn8 sn8 sn4 | % 12
  r4 sn4 sn4 | % 13
  r4 sn8 sn8 sn4 | % 14
  r4 sn4 sn8 sn8 | % 15
  r4 sn2:32-> | % 16
  \break
  \tempo "Più mosso" 4 = 66 \mark \default r4 sn4 sn4 | % 17
  sn4 r4 sn8 sn8 | % 18
  r4 sn8 sn8 sn4 | % 19
  r4 sn4 sn8 sn8 | % 20
  sn4 r4 sn8 sn8 | % 21
  sn4 sn4 sn4 | % 22
  sn8 sn8 sn4 sn4 | % 23
  sn4 \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 24
  \break
  \mark \default sn4 r4 sn8 sn8 | % 25
  r4 sn8 sn8 sn4 | % 26
  sn4 sn4 sn4 | % 27
  sn4 r4 sn8 sn8 | % 28
  sn4 sn4 sn4 | % 29
  sn4 r4 sn8 sn8 | % 30
  sn8 sn8 sn4 sn4 | % 31
  \acciaccatura sn8 sn4-> r4 r4 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 3/4 s1*3/4 | % 1
  s1*3/4 | % 2
  s1*3/4 | % 3
  s1*3/4 | % 4
  s1*3/4 | % 5
  s1*3/4 | % 6
  s1*3/4 | % 7
  s1*3/4 | % 8
  
  bd4 bd4 r4 | % 9
  bd2. | % 10
  bd4 bd4 r4 | % 11
  bd4 r8 bd8 r4 | % 12
  bd2 bd4 | % 13
  bd2. | % 14
  bd2 bd4 | % 15
  bd4 r8 bd8 r4 | % 16
  
  s1*3/4 | % 17
  bd2. | % 18
  bd2 bd4 | % 19
  bd4 r8 bd8 r4 | % 20
  bd4 r8 bd8 r4 | % 21
  bd2. | % 22
  bd4 r8 bd8 r4 | % 23
  bd4 bd4 r4 | % 24
  
  bd4 bd4 r4 | % 25
  bd2. | % 26
  bd4 bd4 r4 | % 27
  bd4 r8 bd8 r4 | % 28
  bd4 r8 bd8 r4 | % 29
  bd2 bd4 | % 30
  bd4 r8 bd8 r4 | % 31
  bd2. | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.\mp
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s4 s2\mf
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s2.\f
  s2.
  s2.
  s2.
  s2.\>
  s2.
  s2.^\markup { \italic "rit." }
  s2.\!\mp } } >>
 } }

\bookpart {  \header { title = "No. 59" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 59" number = "59" opus = "Snare: quiet, long strokes under the melody. This example features a drag: two quick grace notes before the main note; keep the two small notes soft and close, then play the main note strongly. It also uses a paradiddle (R L R R, L R L L) and a 9-stroke roll. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Allegretto" 4 = 90 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  r2 sn4^\markup { \tiny "R" } \appoggiatura { sn32[ sn32] } sn4->^\markup { \tiny "rrL" } | % 8
  \break
  \mark \default sn4 sn4 sn4 sn4 | % 9
  sn4 r4 sn4 sn4 | % 10
  sn4 r4 sn8 sn8 sn4 | % 11
  sn4 sn4 sn4 sn4 | % 12
  sn4 r4 sn8 sn8 sn4 | % 13
  r4 sn4 sn8 sn8 sn8 sn8 | % 14
  r4 sn4 r4 sn4 | % 15
  sn4 r4 sn16->^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16->^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } | % 16
  \break
  \mark \default r4 sn4 r4 sn4 | % 17
  r4 sn4 sn8 sn8 sn8 sn8 | % 18
  sn4 sn4 sn4 sn4 | % 19
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 20
  sn4 r4 sn8 sn8 sn4 | % 21
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 22
  r4 sn4 r4 sn4 | % 23
  sn4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 24
  \break
  \mark \default r4 sn4 sn8 sn8 sn8 sn8 | % 25
  r4 sn4 r4 sn4 | % 26
  sn4 r4 sn8 sn8 sn4 | % 27
  r4 sn4 sn8 sn8 sn8 sn8 | % 28
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 29
  r4 sn4 sn8 sn8 sn8 sn8 | % 30
  r4 sn4 r4 sn4 | % 31
  sn4-> r4 r2 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd4 bd4 | % 9
  bd1 | % 10
  bd2 bd4 bd4 | % 11
  bd2 bd2 | % 12
  bd4 bd4 bd2 | % 13
  bd2 bd4 bd4 | % 14
  bd4 bd4 bd2 | % 15
  bd2. bd4 | % 16
  
  s1*4/4 | % 17
  bd2. bd4 | % 18
  bd4 bd4 bd2 | % 19
  bd2 bd4 bd4 | % 20
  bd2. bd4 | % 21
  bd1 | % 22
  bd2. bd4 | % 23
  bd4 bd4 bd2 | % 24
  
  bd2 bd2 | % 25
  bd4 bd4 bd2 | % 26
  bd2 bd2 | % 27
  bd2 bd4 bd4 | % 28
  bd2 bd2 | % 29
  bd1 | % 30
  bd2 bd2 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s4 s2.\mf
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 }
\score { \header { piece = "No. 60" number = "60" opus = "Snare: an even pulse that never rushes. This example features a 7-stroke roll: three double strokes and an accented final note. It also uses a paradiddle (R L R R, L R L L) and a smooth, closed (buzz) roll. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Allegretto" 4 = 96 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  r4 r8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn4->^\markup { \tiny "R" } | % 8
  \break
  \mark \default sn4 r4 sn8 sn8 sn4 | % 9
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 10
  sn4 sn4 sn4 sn4 | % 11
  sn4 r4 sn8 sn8 sn4 | % 12
  sn4 r4 sn8 sn8 sn4 | % 13
  r4 sn4 sn8 sn8 sn8 sn8 | % 14
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 15
  sn4 r4 sn16->^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16->^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } | % 16
  \break
  \tempo "Più mosso" 4 = 103 \mark \default r4 sn4 r4 sn4 | % 17
  r4 sn4 r4 sn4 | % 18
  sn4 r8 sn8 sn4 sn4 | % 19
  sn4 r4 sn8 sn8 sn4 | % 20
  sn4 sn4 sn4 sn4 | % 21
  r4 sn4 sn8 sn8 sn8 sn8 | % 22
  sn4 r8 sn8 sn4 sn4 | % 23
  sn4 sn4 sn2:32-> | % 24
  \break
  \mark \default sn4 r8 sn8 sn4 sn4 | % 25
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 26
  sn4 r4 sn4 sn4 | % 27
  sn4 r8 sn8 sn4 sn4 | % 28
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 29
  r4 sn4 r4 sn4 | % 30
  r4 sn4 sn8 sn8 sn8 sn8 | % 31
  sn1:32-> | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd2 bd2 | % 10
  bd2 bd2 | % 11
  bd2. bd4 | % 12
  bd2 bd2 | % 13
  bd1 | % 14
  bd2 bd2 | % 15
  bd2 bd4 bd4 | % 16
  
  s1*4/4 | % 17
  bd2 bd2 | % 18
  bd2 bd4 bd4 | % 19
  bd4 bd4 bd2 | % 20
  bd2 bd4 bd4 | % 21
  bd2 bd2 | % 22
  bd2 bd4 bd4 | % 23
  bd2 bd2 | % 24
  
  bd1 | % 25
  bd4 bd4 bd2 | % 26
  bd1 | % 27
  bd2 bd2 | % 28
  bd2. bd4 | % 29
  bd1 | % 30
  bd2. bd4 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s4 s2.\mf
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 } }

\bookpart {  \header { title = "No. 61" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 61" number = "61" opus = "Snare: a gentle lilt on beats 2 and 3. This example features a 7-stroke roll: three double strokes and an accented final note. It also uses a drag and a smooth, closed (buzz) roll. Bass drum: soft and round on beat 1 of every bar." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 3/4 \tempo "Adagio" 4 = 58 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  r8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn4->^\markup { \tiny "R" } | % 8
  \break
  \mark \default r4 sn4 sn4 | % 9
  sn8 sn8 sn4 sn4-> | % 10
  sn4-> r4 sn8 sn8 | % 11
  r8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn4->^\markup { \tiny "R" } | % 12
  sn4 sn4 sn4 | % 13
  sn8 sn8 sn4 sn4-> | % 14
  r4 sn4 sn4 | % 15
  sn4 sn4^\markup { \tiny "R" } \appoggiatura { sn32[ sn32] } sn4->^\markup { \tiny "rrL" } | % 16
  \break
  \mark \default r4 sn4 sn4 | % 17
  r4 sn4 sn8 sn8 | % 18
  sn8 sn8 sn4 sn4 | % 19
  r4 sn4 sn4 | % 20
  sn4 sn4 sn4 | % 21
  sn8 sn8 sn4 sn4 | % 22
  sn4 r4 sn8 sn8 | % 23
  sn4 sn2:32-> | % 24
  \break
  \mark \default r4 sn4 sn4 | % 25
  r4 sn8 sn8 sn4 | % 26
  r4 sn4 sn8 sn8 | % 27
  r4 sn4 sn4 | % 28
  r4 sn4 sn8 sn8 | % 29
  sn4 sn4 sn4 | % 30
  sn4 r4 sn8 sn8 | % 31
  \acciaccatura sn8 sn4-> r4 r4 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 3/4 s1*3/4 | % 1
  s1*3/4 | % 2
  s1*3/4 | % 3
  s1*3/4 | % 4
  s1*3/4 | % 5
  s1*3/4 | % 6
  s1*3/4 | % 7
  s1*3/4 | % 8
  
  bd2. | % 9
  bd2. | % 10
  bd4 r8 bd8 r4 | % 11
  bd4 bd4 r4 | % 12
  bd2 bd4 | % 13
  bd2. | % 14
  bd2 bd4 | % 15
  bd2. | % 16
  
  s1*3/4 | % 17
  bd2. | % 18
  bd2. | % 19
  bd2. | % 20
  bd2 bd4 | % 21
  bd2. | % 22
  bd2 bd4 | % 23
  bd4 r8 bd8 r4 | % 24
  
  bd4 r8 bd8 r4 | % 25
  bd4 bd4 r4 | % 26
  bd4 r8 bd8 r4 | % 27
  bd2. | % 28
  bd2. | % 29
  bd2 bd4 | % 30
  bd2. | % 31
  bd2. | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.\p
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s4 s2\mp
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s2.\p
  s2.
  s2.
  s2.
  s2.\>
  s2.
  s2.^\markup { \italic "rit." }
  s2.\!\mp } } >>
 }
\score { \header { piece = "No. 62" number = "62" opus = "Snare: a steady two-step pulse. This example features a 9-stroke roll: four double strokes and an accented final note. It also uses a flam and a 5-stroke roll. Bass drum: two short, firm steps per bar with the tuba." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Tempo di marcia" 4 = 106 \mark \default r4 sn4-> r4 sn4-> | % 1
  sn8-> sn8 sn8 sn8 sn8-> sn8 sn8 sn8 | % 2
  sn4 sn4 sn4 sn4 | % 3
  sn8-> sn8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 4
  sn4-> r4 sn4 sn4 | % 5
  sn8 sn8 sn4-> sn8 sn8 sn4-> | % 6
  r4 sn4 sn8 sn8 sn8 sn8 | % 7
  sn8 sn8 sn4-> \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 106 \mark \default r4 sn4 sn4 | % 9
  r4 sn4 sn4 | % 10
  sn8 sn8 sn4 sn4-> | % 11
  r4 \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 12
  sn4 sn4 sn4 | % 13
  sn8 sn8 sn4 sn4-> | % 14
  sn4-> r4 sn8 sn8 | % 15
  sn4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 114 \mark \default sn4-> sn4 sn4-> sn4 | % 17
  sn8 sn8 sn4-> sn8 sn8 sn4-> | % 18
  sn4-> r8 sn8 sn4-> sn4 | % 19
  sn8 sn8 sn4-> sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 20
  sn8 sn8 sn4-> sn8 sn8 sn4-> | % 21
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 22
  r4 sn4 sn8 sn8 sn8 sn8 | % 23
  r8 sn8 r8 sn8 sn2:32-> | % 24
  \break
  \mark \default sn4-> sn4 sn4-> sn4 | % 25
  sn4-> r8 sn8 sn4-> sn4 | % 26
  r4 sn4 sn8 sn8 sn8 sn8 | % 27
  sn4-> r8 sn8 sn2:32-> | % 28
  r4 sn4-> r4 sn4-> | % 29
  sn8 sn8 sn4-> sn8 sn8 sn4-> | % 30
  sn4-> r4 sn4 sn4 | % 31
  sn4-> r4 r2 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 bd2 bd2 | % 1
  bd2 bd4 bd4 | % 2
  bd2 bd2 | % 3
  bd2. bd4 | % 4
  bd4 bd4 bd2 | % 5
  bd2. bd4 | % 6
  bd4 bd4 bd2 | % 7
  bd2 bd2 | % 8
  
  \time 3/4 bd2. | % 9
  bd2 bd4 | % 10
  bd4 bd4 r4 | % 11
  bd2. | % 12
  bd4 r8 bd8 r4 | % 13
  bd2. | % 14
  bd4 r8 bd8 r4 | % 15
  bd2. | % 16
  
  \time 4/4 bd2 bd2 | % 17
  bd2. bd4 | % 18
  bd2 bd2 | % 19
  bd4 bd4 bd2 | % 20
  bd2. bd4 | % 21
  bd1 | % 22
  bd2. bd4 | % 23
  bd2 bd2 | % 24
  
  bd2 bd2 | % 25
  bd4 bd4 bd2 | % 26
  bd2 bd2 | % 27
  bd2 bd4 bd4 | % 28
  bd2 bd2 | % 29
  bd2 bd4 bd4 | % 30
  bd2 bd2 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1\mf
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s2.\f
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s1
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\ff
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 } }

\bookpart {  \header { title = "No. 63" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 63" number = "63" opus = "Snare: quiet, long strokes under the melody. This example features flam taps: a flam, then a single tap, with hands alternating; keep the taps lighter than the flams. It also uses a 5-stroke roll and a 9-stroke roll. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Adagio" 4 = 64 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  r2 \acciaccatura sn8 sn8^\markup { \tiny "lR" } sn8^\markup { \tiny "L" } \acciaccatura sn8 sn8^\markup { \tiny "rL" } sn8^\markup { \tiny "R" } | % 8
  \break
  \mark \default sn4 r8 sn8 sn4 sn4 | % 9
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 10
  r4 sn4 sn8 sn8 sn8 sn8 | % 11
  sn4 r8 sn8 sn4 sn4 | % 12
  r4 sn4 sn8 sn8 sn8 sn8 | % 13
  sn4 sn4 sn4 sn4 | % 14
  r4 sn4 r4 sn4 | % 15
  r4 sn4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 16
  \break
  \mark \default r4 sn4 r4 sn4 | % 17
  r4 sn4 r4 sn4 | % 18
  sn4 r8 sn8 sn4 sn4 | % 19
  sn4 r4 sn8 sn8 sn4 | % 20
  r4 sn4 sn8 sn8 sn8 sn8 | % 21
  r4 sn4 r4 sn4 | % 22
  sn4 sn4 sn4 sn4 | % 23
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 24
  \break
  \mark \default r4 sn4 r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 r4 sn8 sn8 sn4 | % 27
  r4 sn4 r4 sn4 | % 28
  r4 sn4 sn8 sn8 sn8 sn8 | % 29
  r4 sn4 r4 sn4 | % 30
  sn4 sn4 sn4 sn4 | % 31
  sn1:32-> | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2. bd4 | % 9
  bd2 bd4 bd4 | % 10
  bd2. bd4 | % 11
  bd4 bd4 bd2 | % 12
  bd2. bd4 | % 13
  bd2 bd4 bd4 | % 14
  bd2. bd4 | % 15
  bd2 bd2 | % 16
  
  s1*4/4 | % 17
  bd2 bd4 bd4 | % 18
  bd2 bd2 | % 19
  bd2. bd4 | % 20
  bd4 bd4 bd2 | % 21
  bd1 | % 22
  bd4 bd4 bd2 | % 23
  bd2 bd2 | % 24
  
  bd1 | % 25
  bd2 bd2 | % 26
  bd1 | % 27
  bd2 bd2 | % 28
  bd1 | % 29
  bd2 bd2 | % 30
  bd1 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s4 s2.\mf
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 }
\score { \header { piece = "No. 64" number = "64" opus = "Snare: a bouncy, dancing pulse. This example features a 9-stroke roll: four double strokes and an accented final note. It also uses a flam and flam taps. Bass drum: the first beat of each group." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 6/8 \tempo "Allegro" 4. = 70 \mark \default sn8-> sn8 sn8 sn8-> sn8 sn8 | % 1
  sn4.-> sn8 sn8 sn8 | % 2
  sn8-> sn8 sn8 sn4.-> | % 3
  r8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn8->^\markup { \tiny "L" } | % 4
  sn8-> sn8 sn8 sn8-> sn8 sn8 | % 5
  sn4.-> sn8 sn8 sn8 | % 6
  sn8-> sn8 sn8 sn4.-> | % 7
  r4 sn16 sn16 \acciaccatura sn8 sn8^\markup { \tiny "lR" } sn8^\markup { \tiny "L" } \acciaccatura sn8 sn8->^\markup { \tiny "lR" } | % 8
  \break
  \mark \default r4. sn4. | % 9
  sn4. sn4. | % 10
  sn4. sn8 sn8 sn8 | % 11
  r4. sn8 sn8 sn8-> | % 12
  r4. sn4. | % 13
  sn4. sn4. | % 14
  sn4. sn8 sn8 sn8 | % 15
  r4. \acciaccatura sn8 sn8^\markup { \tiny "lR" } sn8^\markup { \tiny "L" } \acciaccatura sn8 sn8^\markup { \tiny "rL" } | % 16
  \break
  \tempo "Più mosso" 4. = 75 \mark \default sn8-> sn8 sn8 sn8-> sn8 sn8 | % 17
  sn4.-> sn8 sn8 sn8 | % 18
  sn8-> sn8 sn8 sn4.-> | % 19
  sn4.-> \acciaccatura sn8 sn8^\markup { \tiny "lR" } sn8^\markup { \tiny "L" } \acciaccatura sn8 sn8^\markup { \tiny "rL" } | % 20
  sn8-> sn8 sn8 sn8-> sn8 sn8 | % 21
  sn4.-> sn8 sn8 sn8 | % 22
  sn8-> sn8 sn8 sn4.-> | % 23
  r4 sn16 sn16 sn4.:32-> | % 24
  \break
  \mark \default sn8-> sn8 sn8 sn8-> sn8 sn8 | % 25
  sn4.-> sn8 sn8 sn8 | % 26
  sn8-> sn8 sn8 sn4.-> | % 27
  sn4.-> sn4.:32-> | % 28
  sn8-> sn8 sn8 sn8-> sn8 sn8 | % 29
  sn4.-> sn8 sn8 sn8 | % 30
  sn8-> sn8 sn8 sn4.-> | % 31
  \acciaccatura sn8 sn4.-> r4. | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 6/8 bd4. bd4. | % 1
  bd4. bd4 bd8 | % 2
  bd4. bd4. | % 3
  bd4. bd8 bd8 r8 | % 4
  bd4. bd4. | % 5
  bd4. bd4 bd8 | % 6
  bd4. bd4. | % 7
  bd4. bd8 bd8 r8 | % 8
  
  bd2. | % 9
  bd4. bd4. | % 10
  bd2. | % 11
  bd4. bd8 bd8 r8 | % 12
  bd2. | % 13
  bd4. bd4. | % 14
  bd2. | % 15
  bd4. bd8 bd8 r8 | % 16
  
  bd4. bd4. | % 17
  bd4. bd4 bd8 | % 18
  bd4. bd4. | % 19
  bd4. bd8 bd8 r8 | % 20
  bd4. bd4. | % 21
  bd4. bd4 bd8 | % 22
  bd4. bd4. | % 23
  bd4. bd8 bd8 r8 | % 24
  
  bd4. bd4. | % 25
  bd4. bd4 bd8 | % 26
  bd4. bd4. | % 27
  bd4. bd8 bd8 r8 | % 28
  bd4. bd4. | % 29
  bd4. bd4 bd8 | % 30
  bd4. bd4. | % 31
  bd2. | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s2.\mf
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.\mp
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s2.\f
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s2.\mf
  s2.
  s2.
  s2.
  s2.\>
  s2.
  s2.^\markup { \italic "rit." }
  s2.\!\mp } } >>
 } }

\bookpart {  \header { title = "No. 65" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 65" number = "65" opus = "Snare: quiet, long strokes under the melody. This example features a drag: two quick grace notes before the main note; keep the two small notes soft and close, then play the main note strongly. It also uses a 7-stroke roll and a smooth, closed (buzz) roll. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 2/2 \tempo "Allegretto" 4 = 90 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  r2 sn4^\markup { \tiny "R" } \appoggiatura { sn32[ sn32] } sn4->^\markup { \tiny "rrL" } | % 8
  \break
  \mark \default sn4 r4 sn8 sn8 sn4 | % 9
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 10
  sn4 r8 sn8 sn4 sn4 | % 11
  sn4 r4 sn8 sn8 sn4 | % 12
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 13
  sn4 r4 sn4 sn4 | % 14
  r4 sn4 sn8 sn8 sn8 sn8 | % 15
  r8 sn8 r8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn4->^\markup { \tiny "R" } | % 16
  \break
  \mark \default r4 sn4 r4 sn4 | % 17
  sn4 r4 sn4 sn4 | % 18
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 19
  r4 sn4 sn8 sn8 sn8 sn8 | % 20
  sn4 r8 sn8 sn4 sn4 | % 21
  sn4 r4 sn4 sn4 | % 22
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 23
  sn4 r8 sn8 sn2:32-> | % 24
  \break
  \mark \default r4 sn4 r4 sn4 | % 25
  r4 sn4 sn8 sn8 sn8 sn8 | % 26
  sn4 r4 sn8 sn8 sn4 | % 27
  r4 sn4 r4 sn4 | % 28
  sn4 r8 sn8 sn4 sn4 | % 29
  r4 sn4 r4 sn4 | % 30
  sn4 r4 sn8 sn8 sn4 | % 31
  sn4-> r4 r2 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 2/2 s1*2/2 | % 1
  s1*2/2 | % 2
  s1*2/2 | % 3
  s1*2/2 | % 4
  s1*2/2 | % 5
  s1*2/2 | % 6
  s1*2/2 | % 7
  s1*2/2 | % 8
  
  bd4 bd4 bd2 | % 9
  bd2 bd4 bd4 | % 10
  bd4 bd4 bd2 | % 11
  bd2 bd2 | % 12
  bd1 | % 13
  bd2 bd4 bd4 | % 14
  bd1 | % 15
  bd4 bd4 bd2 | % 16
  
  s1*2/2 | % 17
  bd2. bd4 | % 18
  bd2 bd2 | % 19
  bd1 | % 20
  bd4 bd4 bd2 | % 21
  bd2 bd2 | % 22
  bd4 bd4 bd2 | % 23
  bd1 | % 24
  
  bd4 bd4 bd2 | % 25
  bd1 | % 26
  bd4 bd4 bd2 | % 27
  bd2 bd2 | % 28
  bd2 bd4 bd4 | % 29
  bd1 | % 30
  bd2 bd4 bd4 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s4 s2.\mf
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 }
\score { \header { piece = "No. 66" number = "66" opus = "Snare: a gentle lilt on beats 2 and 3. This example features a flam: a quiet grace note played from a low stick just before the main note, which comes from a high stick; the two sounds are almost together. It also uses a paradiddle (R L R R, L R L L) and a 5-stroke roll. Bass drum: soft and round on beat 1 of every bar." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 3/4 \tempo "Waltz" 4 = 112 \mark \default r4 sn4-> sn8 sn8 | % 1
  r4 sn8 sn8 sn4-> | % 2
  sn4-> r4 sn8 sn8 | % 3
  r4 \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 4
  sn8 sn8 sn4 sn4-> | % 5
  sn4-> r4 sn8 sn8 | % 6
  sn4 sn4 sn4 | % 7
  sn8 sn8 sn16->^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16->^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } | % 8
  \break
  \mark \default r4 sn4 sn4 | % 9
  sn8 sn8 sn4 sn4-> | % 10
  r4 sn4-> sn8 sn8 | % 11
  r4 sn16->^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16->^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } | % 12
  sn4 sn4 sn4 | % 13
  r4 sn4 sn4 | % 14
  r4 sn4-> sn8 sn8 | % 15
  sn4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 16
  \break
  \tempo "Più mosso" 4 = 120 \mark \default r4 sn4 sn4 | % 17
  sn8 sn8 sn4 sn4-> | % 18
  r4 sn8 sn8 sn4-> | % 19
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 20
  r4 sn8 sn8 sn4-> | % 21
  sn4-> r4 sn8 sn8 | % 22
  sn8 sn8 sn4 sn4-> | % 23
  r4 sn2:32-> | % 24
  \break
  \mark \default r4 sn4 sn4 | % 25
  sn4 sn4 sn4 | % 26
  r4 sn4 sn8 sn8 | % 27
  r4 sn4 sn4 | % 28
  sn8 sn8 sn4 sn4 | % 29
  sn4 r4 sn8 sn8 | % 30
  r4 sn4 sn4 | % 31
  sn2.:32-> | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 3/4 bd2. | % 1
  bd2 bd4 | % 2
  bd2. | % 3
  bd2. | % 4
  bd2. | % 5
  bd2. | % 6
  bd2. | % 7
  bd2. | % 8
  
  bd2. | % 9
  bd2. | % 10
  bd2. | % 11
  bd4 bd4 r4 | % 12
  bd2 bd4 | % 13
  bd4 r8 bd8 r4 | % 14
  bd2 bd4 | % 15
  bd2. | % 16
  
  bd2. | % 17
  bd2. | % 18
  bd2. | % 19
  bd4 r8 bd8 r4 | % 20
  bd2. | % 21
  bd2 bd4 | % 22
  bd2. | % 23
  bd4 r8 bd8 r4 | % 24
  
  bd4 bd4 r4 | % 25
  bd2. | % 26
  bd4 bd4 r4 | % 27
  bd2. | % 28
  bd2. | % 29
  bd2. | % 30
  bd2. | % 31
  bd2. | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s2.\mp
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.\mf
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s2.\f
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s2.\mf
  s2.
  s2.
  s2.
  s2.\>
  s2.
  s2.^\markup { \italic "rit." }
  s2.\!\mp } } >>
 } }

\bookpart {  \header { title = "No. 67" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 67" number = "67" opus = "Snare: an even pulse that never rushes. This example features a 5-stroke roll: two double strokes and an accented final note, written as four sixteenths and an accent. It also uses a drag and a smooth, closed (buzz) roll. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 2/4 \tempo "Andante" 4 = 88 \mark \default R1*2/4 | % 1
  R1*2/4 | % 2
  R1*2/4 | % 3
  R1*2/4 | % 4
  R1*2/4 | % 5
  R1*2/4 | % 6
  R1*2/4 | % 7
  sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 8
  \break
  \mark \default r4 sn8 sn8 | % 9
  sn4 sn8 sn8 | % 10
  sn8 sn8 sn4 | % 11
  r4 sn8 sn8 | % 12
  r4 sn4 | % 13
  sn8 sn8 sn4 | % 14
  sn4 sn4 | % 15
  r4 \appoggiatura { sn32[ sn32] } sn4->^\markup { \tiny "llR" } | % 16
  \break
  \mark \default r4 sn4 | % 17
  r4 sn4 | % 18
  r4 sn8 sn8 | % 19
  sn8 sn8 sn4 | % 20
  r4 sn8 sn8 | % 21
  r4 sn4 | % 22
  sn4 sn8 sn8 | % 23
  r4 sn4:32-> | % 24
  \break
  \mark \default sn4 sn4 | % 25
  r4 sn8 sn8 | % 26
  r4 sn4 | % 27
  sn4 sn4 | % 28
  r4 sn8 sn8 | % 29
  sn4 sn8 sn8 | % 30
  sn4 sn4 | % 31
  \acciaccatura sn8 sn4-> r4 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 2/4 s1*2/4 | % 1
  s1*2/4 | % 2
  s1*2/4 | % 3
  s1*2/4 | % 4
  s1*2/4 | % 5
  s1*2/4 | % 6
  s1*2/4 | % 7
  s1*2/4 | % 8
  
  bd4 bd4 | % 9
  bd8 bd8 bd4 | % 10
  bd4 bd4 | % 11
  r4 bd4 | % 12
  bd2 | % 13
  bd8 bd8 bd4 | % 14
  bd2 | % 15
  bd2 | % 16
  
  s1*2/4 | % 17
  bd2 | % 18
  bd2 | % 19
  bd4 bd4 | % 20
  bd4 bd4 | % 21
  bd4 r8 bd8 | % 22
  bd4 bd4 | % 23
  bd8 bd8 bd4 | % 24
  
  bd2 | % 25
  r4 bd4 | % 26
  bd2 | % 27
  bd8 bd8 bd4 | % 28
  bd4 bd4 | % 29
  bd2 | % 30
  bd4 bd4 | % 31
  bd2 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s2
  s2
  s2
  s2
  s2
  s2
  s2
  s2
  s2\mp
  s2
  s2
  s2
  s2\<
  s2
  s2
  s2\!
  s4 s4\mf
  s2
  s2
  s2
  s2\<
  s2
  s2
  s2\!
  s2\f
  s2
  s2
  s2
  s2\>
  s2
  s2^\markup { \italic "rit." }
  s2\!\mp } } >>
 }
\score { \header { piece = "No. 68" number = "68" opus = "Snare: quiet, long strokes under the melody. Keep the strokes even, the accents clear and the entrances clean. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 3,2 5/4 \tempo "Moderato" 4 = 66 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default r4 sn4 r2 r4 | % 9
  sn4 sn4 r2 r4 | % 10
  sn4 r4 r2 r4 | % 11
  r4 sn8 sn8-> r2 r4 | % 12
  r4 sn4 r2 r4 | % 13
  sn4 sn4 r2 r4 | % 14
  sn4 r4 r2 r4 | % 15
  r4 sn8 sn8-> r2 r4 | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default r4 sn4 r2 r4 | % 17
  sn4 sn4 r2 r4 | % 18
  sn4 r4 r2 r4 | % 19
  r4 sn8 sn8-> r2 r4 | % 20
  r4 sn4 r2 r4 | % 21
  sn4 sn4 r2 r4 | % 22
  sn4 r4 r2 r4 | % 23
  r4 sn8 sn8-> r2 r4 | % 24
  \break
  \mark \default r4 sn4 r2 r4 | % 25
  sn4 sn4 r2 r4 | % 26
  sn4 r4 r2 r4 | % 27
  r4 sn8 sn8-> r2 r4 | % 28
  r4 sn4 r2 r4 | % 29
  sn4 sn4 r2 r4 | % 30
  sn4 r4 r2 r4 | % 31
  sn4-> r4 r2 r4 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 3,2 5/4 s1*5/4 | % 1
  s1*5/4 | % 2
  s1*5/4 | % 3
  s1*5/4 | % 4
  s1*5/4 | % 5
  s1*5/4 | % 6
  s1*5/4 | % 7
  s1*5/4 | % 8
  
  bd2 r2 r4 | % 9
  bd2 r2 r4 | % 10
  bd4 bd4 r2 r4 | % 11
  bd2 r2 r4 | % 12
  bd2 r2 r4 | % 13
  bd2 r2 r4 | % 14
  bd4 bd4 r2 r4 | % 15
  bd2 r2 r4 | % 16
  
  s1*5/4 | % 17
  bd2 r2 r4 | % 18
  bd4 bd4 r2 r4 | % 19
  bd2 r2 r4 | % 20
  bd2 r2 r4 | % 21
  bd2 r2 r4 | % 22
  bd4 bd4 r2 r4 | % 23
  bd2 r2 r4 | % 24
  
  bd2 r2 r4 | % 25
  bd2 r2 r4 | % 26
  bd4 bd4 r2 r4 | % 27
  bd2 r2 r4 | % 28
  bd2 r2 r4 | % 29
  bd2 r2 r4 | % 30
  bd4 bd4 r2 r4 | % 31
  bd2 r2 r4 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1 s4
  s1 s4
  s1 s4
  s1 s4
  s1 s4
  s1 s4
  s1 s4
  s1 s4
  s1\mp s4
  s1 s4
  s1 s4
  s1 s4
  s1\< s4
  s1 s4
  s1 s4
  s1\! s4
  s4 s1\mf
  s1 s4
  s1 s4
  s1 s4
  s1\< s4
  s1 s4
  s1 s4
  s1\! s4
  s1\f s4
  s1 s4
  s1 s4
  s1 s4
  s1\> s4
  s1 s4
  s1^\markup { \italic "rit." } s4
  s1\!\mp s4 } } >>
 } }

\bookpart {  \header { title = "No. 69" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 69" number = "69" opus = "Snare: quiet, long strokes under the melody. This example features a paradiddle (R L R R, L R L L): the accent falls on the first note of each group, and the hands alternate through it. It also uses a flam and a 9-stroke roll. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 2/2 \tempo "Moderato" 4 = 92 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  r2 sn16->^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16->^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } | % 8
  \break
  \mark \default sn4 r4 sn4 sn4 | % 9
  sn4 r8 sn8 sn4 sn4 | % 10
  sn4 sn4 sn4 sn4 | % 11
  sn4 r4 sn4 sn4 | % 12
  sn4 sn4 sn4 sn4 | % 13
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 14
  sn4 r8 sn8 sn4 sn4 | % 15
  sn4 sn4 \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 16
  \break
  \mark \default r4 sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 r4 sn4 sn4 | % 19
  r4 sn4 r4 sn4 | % 20
  r4 sn4 sn8 sn8 sn8 sn8 | % 21
  sn4 r4 sn4 sn4 | % 22
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 23
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 24
  \break
  \mark \default sn4 r8 sn8 sn4 sn4 | % 25
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 26
  r4 sn4 sn8 sn8 sn8 sn8 | % 27
  sn4 r8 sn8 sn4 sn4 | % 28
  r4 sn4 sn8 sn8 sn8 sn8 | % 29
  r4 sn4 r4 sn4 | % 30
  sn4 r4 sn8 sn8 sn4 | % 31
  sn1:32-> | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 2/2 s1*2/2 | % 1
  s1*2/2 | % 2
  s1*2/2 | % 3
  s1*2/2 | % 4
  s1*2/2 | % 5
  s1*2/2 | % 6
  s1*2/2 | % 7
  s1*2/2 | % 8
  
  bd1 | % 9
  bd2 bd4 bd4 | % 10
  bd1 | % 11
  bd2 bd2 | % 12
  bd2 bd4 bd4 | % 13
  bd1 | % 14
  bd2 bd4 bd4 | % 15
  bd2 bd2 | % 16
  
  s1*2/2 | % 17
  bd2 bd4 bd4 | % 18
  bd2 bd2 | % 19
  bd4 bd4 bd2 | % 20
  bd2 bd2 | % 21
  bd2 bd2 | % 22
  bd2 bd2 | % 23
  bd1 | % 24
  
  bd1 | % 25
  bd2. bd4 | % 26
  bd1 | % 27
  bd2 bd2 | % 28
  bd2. bd4 | % 29
  bd2 bd4 bd4 | % 30
  bd2. bd4 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s4 s2.\mf
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 }
\score { \header { piece = "No. 70" number = "70" opus = "Snare: a light, even, off-beat dance. This example features a 9-stroke roll: four double strokes and an accented final note. It also uses a 7-stroke roll and a 5-stroke roll. Bass drum: lock with the bass line, soft and short." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Bossa nova" 4 = 102 \mark \default ss4 r8 ss8 r4 ss4 | % 1
  r4 ss4 ss4 r4 | % 2
  ss4 r8 ss8 r4 ss4 | % 3
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 4
  ss4 r8 ss8 r4 ss4 | % 5
  r4 ss4 ss4 r4 | % 6
  ss4 r8 ss8 r4 ss4 | % 7
  r4 ss8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn4->^\markup { \tiny "R" } | % 8
  \break
  \mark \default ss4 r8 ss8 r4 ss4 | % 9
  r4 ss4 ss4 r4 | % 10
  ss4 r8 ss8 r4 ss4 | % 11
  r4 ss8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn4->^\markup { \tiny "R" } | % 12
  ss4 r8 ss8 r4 ss4 | % 13
  r4 ss4 ss4 r4 | % 14
  ss4 r8 ss8 r4 ss4 | % 15
  r4 ss4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 16
  \break
  \tempo "Più mosso" 4 = 110 \mark \default ss4 r8 ss8 r4 ss4 | % 17
  r4 ss4 ss4 r4 | % 18
  ss4 r8 ss8 r4 ss4 | % 19
  r4 ss4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 20
  ss4 r8 ss8 r4 ss4 | % 21
  r4 ss4 ss4 r4 | % 22
  ss4 r8 ss8 r4 ss4 | % 23
  r4 ss4 sn2:32-> | % 24
  \break
  \mark \default ss4 r8 ss8 r4 ss4 | % 25
  r4 ss4 ss4 r4 | % 26
  ss4 r8 ss8 r4 ss4 | % 27
  r4 ss4 sn2:32-> | % 28
  ss4 r8 ss8 r4 ss4 | % 29
  r4 ss4 ss4 r4 | % 30
  ss4 r8 ss8 r4 ss4 | % 31
  \acciaccatura sn8 sn4-> r4 r2 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 bd4 r8 bd8 bd4 r8 bd8 | % 1
  bd4 r8 bd8 bd4 bd4 | % 2
  bd4 r8 bd8 bd4 r8 bd8 | % 3
  bd4 r8 bd8 bd4 bd4 | % 4
  bd4 r8 bd8 bd4 r8 bd8 | % 5
  bd4 r8 bd8 bd4 bd4 | % 6
  bd4 r8 bd8 bd4 r8 bd8 | % 7
  bd4 r8 bd8 bd4 bd4 | % 8
  
  bd4 r8 bd8 bd4 r8 bd8 | % 9
  bd4 r8 bd8 bd4 bd4 | % 10
  bd4 r8 bd8 bd4 r8 bd8 | % 11
  bd4 r8 bd8 bd4 bd4 | % 12
  bd4 r8 bd8 bd4 r8 bd8 | % 13
  bd4 r8 bd8 bd4 bd4 | % 14
  bd4 r8 bd8 bd4 r8 bd8 | % 15
  bd4 r8 bd8 bd4 bd4 | % 16
  
  bd4 r8 bd8 bd4 r8 bd8 | % 17
  bd4 r8 bd8 bd4 bd4 | % 18
  bd4 r8 bd8 bd4 r8 bd8 | % 19
  bd4 r8 bd8 bd4 bd4 | % 20
  bd4 r8 bd8 bd4 r8 bd8 | % 21
  bd4 r8 bd8 bd4 bd4 | % 22
  bd4 r8 bd8 bd4 r8 bd8 | % 23
  bd4 r8 bd8 bd4 bd4 | % 24
  
  bd4 r8 bd8 bd4 r8 bd8 | % 25
  bd4 r8 bd8 bd4 bd4 | % 26
  bd4 r8 bd8 bd4 r8 bd8 | % 27
  bd4 r8 bd8 bd4 bd4 | % 28
  bd4 r8 bd8 bd4 r8 bd8 | % 29
  bd4 r8 bd8 bd4 bd4 | % 30
  bd4 r8 bd8 bd4 r8 bd8 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1\mf
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\mf
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 } }

\bookpart {  \header { title = "No. 71" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 71" number = "71" opus = "Snare: a bouncy, dancing pulse. This example features a 9-stroke roll: four double strokes and an accented final note. It also uses a paradiddle (R L R R, L R L L) and flam taps. Bass drum: the first beat of each group." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 6/8 \tempo "Allegretto" 4. = 74 \mark \default sn8-> sn8 sn8 sn8-> sn8 sn8 | % 1
  sn4.-> sn8 sn8 sn8 | % 2
  sn8-> sn8 sn8 sn4.-> | % 3
  r8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn8->^\markup { \tiny "L" } | % 4
  sn8-> sn8 sn8 sn8-> sn8 sn8 | % 5
  sn4.-> sn8 sn8 sn8 | % 6
  sn8-> sn8 sn8 sn4.-> | % 7
  r4 sn16 sn16 sn8->^\markup { \tiny "R" } sn8^\markup { \tiny "L" } sn8^\markup { \tiny "R" } | % 8
  \break
  \mark \default r4. sn4. | % 9
  sn4. sn4. | % 10
  sn4. sn8 sn8 sn8 | % 11
  r4. sn8 sn8 sn8-> | % 12
  r4. sn4. | % 13
  sn4. sn4. | % 14
  sn4. sn8 sn8 sn8 | % 15
  r4. \acciaccatura sn8 sn8^\markup { \tiny "lR" } sn8^\markup { \tiny "L" } \acciaccatura sn8 sn8^\markup { \tiny "rL" } | % 16
  \break
  \mark \default sn8-> sn8 sn8 sn8-> sn8 sn8 | % 17
  sn4.-> sn8 sn8 sn8 | % 18
  sn8-> sn8 sn8 sn4.-> | % 19
  sn4.-> \acciaccatura sn8 sn8^\markup { \tiny "lR" } sn8^\markup { \tiny "L" } \acciaccatura sn8 sn8^\markup { \tiny "rL" } | % 20
  sn8-> sn8 sn8 sn8-> sn8 sn8 | % 21
  sn4.-> sn8 sn8 sn8 | % 22
  sn8-> sn8 sn8 sn4.-> | % 23
  r4 sn16 sn16 sn4.:32-> | % 24
  \break
  \mark \default sn8-> sn8 sn8 sn8-> sn8 sn8 | % 25
  sn4.-> sn8 sn8 sn8 | % 26
  sn8-> sn8 sn8 sn4.-> | % 27
  sn4.-> sn4.:32-> | % 28
  sn8-> sn8 sn8 sn8-> sn8 sn8 | % 29
  sn4.-> sn8 sn8 sn8 | % 30
  sn8-> sn8 sn8 sn4.-> | % 31
  sn4.-> r4. | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 6/8 bd4. bd4. | % 1
  bd4. bd4 bd8 | % 2
  bd4. bd4. | % 3
  bd4. bd8 bd8 r8 | % 4
  bd4. bd4. | % 5
  bd4. bd4 bd8 | % 6
  bd4. bd4. | % 7
  bd4. bd8 bd8 r8 | % 8
  
  bd2. | % 9
  bd4. bd4. | % 10
  bd2. | % 11
  bd4. bd8 bd8 r8 | % 12
  bd2. | % 13
  bd4. bd4. | % 14
  bd2. | % 15
  bd4. bd8 bd8 r8 | % 16
  
  bd4. bd4. | % 17
  bd4. bd4 bd8 | % 18
  bd4. bd4. | % 19
  bd4. bd8 bd8 r8 | % 20
  bd4. bd4. | % 21
  bd4. bd4 bd8 | % 22
  bd4. bd4. | % 23
  bd4. bd8 bd8 r8 | % 24
  
  bd4. bd4. | % 25
  bd4. bd4 bd8 | % 26
  bd4. bd4. | % 27
  bd4. bd8 bd8 r8 | % 28
  bd4. bd4. | % 29
  bd4. bd4 bd8 | % 30
  bd4. bd4. | % 31
  bd2. | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s2.\mf
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.\mp
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s2.\f
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s2.\mf
  s2.
  s2.
  s2.
  s2.\>
  s2.
  s2.^\markup { \italic "rit." }
  s2.\!\mp } } >>
 }
\score { \header { piece = "No. 72" number = "72" opus = "Snare: a light, rolling pulse (swing the eighth notes). This example features a flam: a quiet grace note played from a low stick just before the main note, which comes from a high stick; the two sounds are almost together. It also uses flam taps and a smooth, closed (buzz) roll. Bass drum: feather the beats, very light." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Medium swing" 4 = 120 \mark \default r4 sn4 r4 sn4 | % 1
  r4 sn4 r4 sn4 | % 2
  r4 sn4 r4 sn4-> | % 3
  r4 sn4 \tuplet 3/2 { sn8^\markup { \tiny "R" } sn8^\markup { \tiny "L" } sn8^\markup { \tiny "R" } } sn4->^\markup { \tiny "L" } | % 4
  r4 sn4 r4 sn4 | % 5
  r4 sn4 r4 sn4 | % 6
  r4 sn4 r4 sn4-> | % 7
  r4 sn4 \tuplet 3/2 { sn4^\markup { \tiny "R" } sn4^\markup { \tiny "L" } sn4->^\markup { \tiny "R" } } | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 120 \mark \default r4 sn4 sn4 | % 9
  sn4 sn4 sn4 | % 10
  r4 sn4 sn4 | % 11
  r4 \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 12
  r4 sn8 sn8 sn4-> | % 13
  r4 sn4-> sn8 sn8 | % 14
  sn8 sn8 sn4 sn4-> | % 15
  r4 \acciaccatura sn8 sn8^\markup { \tiny "lR" } sn8^\markup { \tiny "L" } \acciaccatura sn8 sn8^\markup { \tiny "rL" } sn8^\markup { \tiny "R" } | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 129 \mark \default r4 sn4 r4 sn4 | % 17
  r4 sn4 r4 sn4 | % 18
  r4 sn4 r4 sn4-> | % 19
  r4 sn4 r4 \tuplet 3/2 { sn8^\markup { \tiny "R" } sn8^\markup { \tiny "L" } sn8->^\markup { \tiny "R" } } | % 20
  r4 sn4 r4 sn4 | % 21
  r4 sn4 r4 sn4 | % 22
  r4 sn4 r4 sn4-> | % 23
  r4 sn4 \tuplet 3/2 { sn8^\markup { \tiny "R" } sn8^\markup { \tiny "L" } sn8^\markup { \tiny "R" } } sn4->^\markup { \tiny "L" } | % 24
  \break
  \mark \default r4 sn4 r4 sn4 | % 25
  r4 sn4 r4 sn4 | % 26
  r4 sn4 r4 sn4-> | % 27
  r4 sn4 \tuplet 3/2 { sn8^\markup { \tiny "R" } sn8^\markup { \tiny "L" } sn8^\markup { \tiny "R" } } sn4->^\markup { \tiny "L" } | % 28
  r4 sn4 r4 sn4 | % 29
  r4 sn4 r4 sn4 | % 30
  r4 sn4 r4 sn4-> | % 31
  sn1:32-> | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 bd4 bd4 bd4 bd4 | % 1
  bd4 bd4 bd4 bd4 | % 2
  bd4 bd4 bd4 bd4 | % 3
  bd4 bd4 bd4 bd4 | % 4
  bd4 bd4 bd4 bd4 | % 5
  bd4 bd4 bd4 bd4 | % 6
  bd4 bd4 bd4 bd4 | % 7
  bd4 bd4 bd4 bd4 | % 8
  
  \time 3/4 bd2. | % 9
  bd2 bd4 | % 10
  bd2. | % 11
  bd2. | % 12
  bd2. | % 13
  bd4 r8 bd8 r4 | % 14
  bd2. | % 15
  bd2. | % 16
  
  \time 4/4 bd4 bd4 bd4 bd4 | % 17
  bd4 bd4 bd4 bd4 | % 18
  bd4 bd4 bd4 bd4 | % 19
  bd4 bd4 bd4 bd4 | % 20
  bd4 bd4 bd4 bd4 | % 21
  bd4 bd4 bd4 bd4 | % 22
  bd4 bd4 bd4 bd4 | % 23
  bd4 bd4 bd4 bd4 | % 24
  
  bd4 bd4 bd4 bd4 | % 25
  bd4 bd4 bd4 bd4 | % 26
  bd4 bd4 bd4 bd4 | % 27
  bd4 bd4 bd4 bd4 | % 28
  bd4 bd4 bd4 bd4 | % 29
  bd4 bd4 bd4 bd4 | % 30
  bd4 bd4 bd4 bd4 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1\mf
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s2.\mp
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s1\f
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\mf
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 } }

\bookpart {  \header { title = "No. 73" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 73" number = "73" opus = "Snare: quiet, long strokes under the melody. This example features a paradiddle (R L R R, L R L L): the accent falls on the first note of each group, and the hands alternate through it. It also uses a drag and a flam. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 3/4 \tempo "Andante" 4 = 60 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  r4 sn16->^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16->^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } | % 8
  \break
  \mark \default r4 sn8 sn8 sn4 | % 9
  sn8 sn8 sn4 sn4 | % 10
  r4 sn4 sn8 sn8 | % 11
  r4 sn8 sn8 sn4 | % 12
  sn4 r4 sn8 sn8 | % 13
  r4 sn4 sn8 sn8 | % 14
  r4 sn8 sn8 sn4 | % 15
  sn4 sn4^\markup { \tiny "R" } \appoggiatura { sn32[ sn32] } sn4->^\markup { \tiny "rrL" } | % 16
  \break
  \mark \default r4 sn4 sn4 | % 17
  r4 sn4 sn4 | % 18
  r4 sn4 sn8 sn8 | % 19
  r4 sn8 sn8 sn4 | % 20
  sn4 sn4 sn4 | % 21
  sn8 sn8 sn4 sn4 | % 22
  r4 sn4 sn4 | % 23
  sn4 \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 24
  \break
  \mark \default r4 sn8 sn8 sn4 | % 25
  sn4 r4 sn8 sn8 | % 26
  sn8 sn8 sn4 sn4 | % 27
  r4 sn8 sn8 sn4 | % 28
  sn8 sn8 sn4 sn4 | % 29
  r4 sn4 sn4 | % 30
  r4 sn8 sn8 sn4 | % 31
  \acciaccatura sn8 sn4-> r4 r4 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 3/4 s1*3/4 | % 1
  s1*3/4 | % 2
  s1*3/4 | % 3
  s1*3/4 | % 4
  s1*3/4 | % 5
  s1*3/4 | % 6
  s1*3/4 | % 7
  s1*3/4 | % 8
  
  bd2. | % 9
  bd4 bd4 r4 | % 10
  bd2. | % 11
  bd2. | % 12
  bd2. | % 13
  bd2. | % 14
  bd2. | % 15
  bd2 bd4 | % 16
  
  s1*3/4 | % 17
  bd2. | % 18
  bd2. | % 19
  bd4 bd4 r4 | % 20
  bd2. | % 21
  bd2. | % 22
  bd2. | % 23
  bd2 bd4 | % 24
  
  bd2. | % 25
  bd2. | % 26
  bd2. | % 27
  bd2. | % 28
  bd4 bd4 r4 | % 29
  bd2 bd4 | % 30
  bd4 bd4 r4 | % 31
  bd2. | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.\mp
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s4 s2\mf
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s2.\f
  s2.
  s2.
  s2.
  s2.\>
  s2.
  s2.^\markup { \italic "rit." }
  s2.\!\mp } } >>
 }
\score { \header { piece = "No. 74" number = "74" opus = "Snare: an even pulse that never rushes. Keep the strokes even, the accents clear and the entrances clean. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 3,2 5/4 \tempo "Moderato" 4 = 90 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default r4 sn4 r2 r4 | % 9
  sn4 sn4 r2 r4 | % 10
  sn4 r4 r2 r4 | % 11
  r4 sn8 sn8-> r2 r4 | % 12
  r4 sn4 r2 r4 | % 13
  sn4 sn4 r2 r4 | % 14
  sn4 r4 r2 r4 | % 15
  r4 sn8 sn8-> r2 r4 | % 16
  \break
  \tempo "Più mosso" 4 = 97 \mark \default r4 sn4 r2 r4 | % 17
  sn4 sn4 r2 r4 | % 18
  sn4 r4 r2 r4 | % 19
  r4 sn8 sn8-> r2 r4 | % 20
  r4 sn4 r2 r4 | % 21
  sn4 sn4 r2 r4 | % 22
  sn4 r4 r2 r4 | % 23
  r4 sn8 sn8-> r2 r4 | % 24
  \break
  \mark \default r4 sn4 r2 r4 | % 25
  sn4 sn4 r2 r4 | % 26
  sn4 r4 r2 r4 | % 27
  r4 sn8 sn8-> r2 r4 | % 28
  r4 sn4 r2 r4 | % 29
  sn4 sn4 r2 r4 | % 30
  sn4 r4 r2 r4 | % 31
  sn4-> r4 r2 r4 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 3,2 5/4 s1*5/4 | % 1
  s1*5/4 | % 2
  s1*5/4 | % 3
  s1*5/4 | % 4
  s1*5/4 | % 5
  s1*5/4 | % 6
  s1*5/4 | % 7
  s1*5/4 | % 8
  
  bd2 r2 r4 | % 9
  bd2 r2 r4 | % 10
  bd4 bd4 r2 r4 | % 11
  bd2 r2 r4 | % 12
  bd2 r2 r4 | % 13
  bd2 r2 r4 | % 14
  bd4 bd4 r2 r4 | % 15
  bd2 r2 r4 | % 16
  
  s1*5/4 | % 17
  bd2 r2 r4 | % 18
  bd4 bd4 r2 r4 | % 19
  bd2 r2 r4 | % 20
  bd2 r2 r4 | % 21
  bd2 r2 r4 | % 22
  bd4 bd4 r2 r4 | % 23
  bd2 r2 r4 | % 24
  
  bd2 r2 r4 | % 25
  bd2 r2 r4 | % 26
  bd4 bd4 r2 r4 | % 27
  bd2 r2 r4 | % 28
  bd2 r2 r4 | % 29
  bd2 r2 r4 | % 30
  bd4 bd4 r2 r4 | % 31
  bd2 r2 r4 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1 s4
  s1 s4
  s1 s4
  s1 s4
  s1 s4
  s1 s4
  s1 s4
  s1 s4
  s1\mp s4
  s1 s4
  s1 s4
  s1 s4
  s1\< s4
  s1 s4
  s1 s4
  s1\! s4
  s4 s1\mf
  s1 s4
  s1 s4
  s1 s4
  s1\< s4
  s1 s4
  s1 s4
  s1\! s4
  s1\f s4
  s1 s4
  s1 s4
  s1 s4
  s1\> s4
  s1 s4
  s1^\markup { \italic "rit." } s4
  s1\!\mp s4 } } >>
 } }

\bookpart {  \header { title = "No. 75" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 75" number = "75" opus = "Snare: quiet, long strokes under the melody. This example features flam taps: a flam, then a single tap, with hands alternating; keep the taps lighter than the flams. It also uses a 5-stroke roll and a smooth, closed (buzz) roll. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Moderato" 4 = 80 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  r2 \acciaccatura sn8 sn8^\markup { \tiny "lR" } sn8^\markup { \tiny "L" } \acciaccatura sn8 sn8^\markup { \tiny "rL" } sn8^\markup { \tiny "R" } | % 8
  \break
  \mark \default sn4 sn4 sn4 sn4 | % 9
  sn4 r4 sn8 sn8 sn4 | % 10
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 11
  sn4 sn4 sn4 sn4 | % 12
  r4 sn4 r4 sn4 | % 13
  sn4 r4 sn8 sn8 sn4 | % 14
  sn4 r8 sn8 sn4 sn4 | % 15
  r4 sn4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 16
  \break
  \mark \default r4 sn4 r4 sn4 | % 17
  sn4 r4 sn8 sn8 sn4 | % 18
  r4 sn4 r4 sn4 | % 19
  r4 sn4 sn8 sn8 sn8 sn8 | % 20
  sn4 sn4 sn4 sn4 | % 21
  sn4 r4 sn4 sn4 | % 22
  sn4 r8 sn8 sn4 sn4 | % 23
  sn4 sn4 sn2:32-> | % 24
  \break
  \mark \default r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 25
  sn4 r8 sn8 sn4 sn4 | % 26
  sn4 r4 sn8 sn8 sn4 | % 27
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 28
  sn4 sn4 sn4 sn4 | % 29
  sn4 r8 sn8 sn4 sn4 | % 30
  sn4 r4 sn8 sn8 sn4 | % 31
  sn1:32-> | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd4 bd4 | % 9
  bd2 bd2 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 bd4 bd2 | % 14
  bd2 bd2 | % 15
  bd2 bd4 bd4 | % 16
  
  s1*4/4 | % 17
  bd2 bd2 | % 18
  bd2 bd4 bd4 | % 19
  bd4 bd4 bd2 | % 20
  bd2 bd2 | % 21
  bd2 bd4 bd4 | % 22
  bd2 bd2 | % 23
  bd2 bd2 | % 24
  
  bd2 bd2 | % 25
  bd1 | % 26
  bd2 bd2 | % 27
  bd2 bd2 | % 28
  bd2 bd2 | % 29
  bd2 bd2 | % 30
  bd2 bd2 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s4 s2.\mf
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 }
\score { \header { piece = "No. 76" number = "76" opus = "Snare: quiet, long strokes under the melody. This example features a 7-stroke roll: three double strokes and an accented final note. It also uses a flam and a 9-stroke roll. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 2/2 \tempo "Adagio" 4 = 70 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  r4 r8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn4->^\markup { \tiny "R" } | % 8
  \break
  \mark \default sn4 r4 sn8 sn8 sn4 | % 9
  r4 sn4 sn8 sn8 sn8 sn8 | % 10
  sn4 sn4 sn4 sn4 | % 11
  sn4 r4 sn8 sn8 sn4 | % 12
  sn4 r8 sn8 sn4 sn4 | % 13
  r4 sn4 sn8 sn8 sn8 sn8 | % 14
  sn4 r4 sn4 sn4 | % 15
  sn4 r8 sn8 \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 16
  \break
  \tempo "Più mosso" 4 = 75 \mark \default r4 sn4 r4 sn4 | % 17
  r4 sn4 r4 sn4 | % 18
  sn4 sn4 sn4 sn4 | % 19
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 20
  sn4 r4 sn8 sn8 sn4 | % 21
  r4 sn4 r4 sn4 | % 22
  sn4 r4 sn4 sn4 | % 23
  sn4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 24
  \break
  \mark \default r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 25
  r4 sn4 sn8 sn8 sn8 sn8 | % 26
  sn4 r8 sn8 sn4 sn4 | % 27
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 28
  sn4 r4 sn4 sn4 | % 29
  sn4 r8 sn8 sn4 sn4 | % 30
  r4 sn4 r4 sn4 | % 31
  \acciaccatura sn8 sn4-> r4 r2 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 2/2 s1*2/2 | % 1
  s1*2/2 | % 2
  s1*2/2 | % 3
  s1*2/2 | % 4
  s1*2/2 | % 5
  s1*2/2 | % 6
  s1*2/2 | % 7
  s1*2/2 | % 8
  
  bd2. bd4 | % 9
  bd2 bd4 bd4 | % 10
  bd2. bd4 | % 11
  bd2 bd2 | % 12
  bd1 | % 13
  bd2 bd2 | % 14
  bd1 | % 15
  bd2 bd2 | % 16
  
  s1*2/2 | % 17
  bd2 bd2 | % 18
  bd2 bd2 | % 19
  bd1 | % 20
  bd4 bd4 bd2 | % 21
  bd2 bd2 | % 22
  bd4 bd4 bd2 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 bd4 bd2 | % 26
  bd2 bd2 | % 27
  bd2 bd2 | % 28
  bd1 | % 29
  bd2 bd2 | % 30
  bd1 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s4 s2.\f
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\mf
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 } }

\bookpart {  \header { title = "No. 77" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 77" number = "77" opus = "Snare: a light, even, off-beat dance. This example features a 9-stroke roll: four double strokes and an accented final note. It also uses a 5-stroke roll and a paradiddle (R L R R, L R L L). Bass drum: lock with the bass line, soft and short." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Rhumba" 4 = 114 \mark \default ss4 r8 ss8 r4 ss4 | % 1
  r4 ss4 ss4 r4 | % 2
  ss4 r8 ss8 r4 ss4 | % 3
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 4
  ss4 r8 ss8 r4 ss4 | % 5
  r4 ss4 ss4 r4 | % 6
  ss4 r8 ss8 r4 ss4 | % 7
  r4 ss4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 8
  \break
  \mark \default ss4 r8 ss8 r4 ss4 | % 9
  r4 ss4 ss4 r4 | % 10
  ss4 r8 ss8 r4 ss4 | % 11
  r4 ss4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 12
  ss4 r8 ss8 r4 ss4 | % 13
  r4 ss4 ss4 r4 | % 14
  ss4 r8 ss8 r4 ss4 | % 15
  r4 ss4 sn16->^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16->^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } | % 16
  \break
  \mark \default ss4 r8 ss8 r4 ss4 | % 17
  r4 ss4 ss4 r4 | % 18
  ss4 r8 ss8 r4 ss4 | % 19
  r4 ss4 sn16->^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16->^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } | % 20
  ss4 r8 ss8 r4 ss4 | % 21
  r4 ss4 ss4 r4 | % 22
  ss4 r8 ss8 r4 ss4 | % 23
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 24
  \break
  \mark \default ss4 r8 ss8 r4 ss4 | % 25
  r4 ss4 ss4 r4 | % 26
  ss4 r8 ss8 r4 ss4 | % 27
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 28
  ss4 r8 ss8 r4 ss4 | % 29
  r4 ss4 ss4 r4 | % 30
  ss4 r8 ss8 r4 ss4 | % 31
  sn4-> r4 r2 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 bd4 r8 bd8 bd4 r8 bd8 | % 1
  bd4 r8 bd8 bd4 bd4 | % 2
  bd4 r8 bd8 bd4 r8 bd8 | % 3
  bd4 r8 bd8 bd4 bd4 | % 4
  bd4 r8 bd8 bd4 r8 bd8 | % 5
  bd4 r8 bd8 bd4 bd4 | % 6
  bd4 r8 bd8 bd4 r8 bd8 | % 7
  bd4 r8 bd8 bd4 bd4 | % 8
  
  bd4 r8 bd8 bd4 r8 bd8 | % 9
  bd4 r8 bd8 bd4 bd4 | % 10
  bd4 r8 bd8 bd4 r8 bd8 | % 11
  bd4 r8 bd8 bd4 bd4 | % 12
  bd4 r8 bd8 bd4 r8 bd8 | % 13
  bd4 r8 bd8 bd4 bd4 | % 14
  bd4 r8 bd8 bd4 r8 bd8 | % 15
  bd4 r8 bd8 bd4 bd4 | % 16
  
  bd4 r8 bd8 bd4 r8 bd8 | % 17
  bd4 r8 bd8 bd4 bd4 | % 18
  bd4 r8 bd8 bd4 r8 bd8 | % 19
  bd4 r8 bd8 bd4 bd4 | % 20
  bd4 r8 bd8 bd4 r8 bd8 | % 21
  bd4 r8 bd8 bd4 bd4 | % 22
  bd4 r8 bd8 bd4 r8 bd8 | % 23
  bd4 r8 bd8 bd4 bd4 | % 24
  
  bd4 r8 bd8 bd4 r8 bd8 | % 25
  bd4 r8 bd8 bd4 bd4 | % 26
  bd4 r8 bd8 bd4 r8 bd8 | % 27
  bd4 r8 bd8 bd4 bd4 | % 28
  bd4 r8 bd8 bd4 r8 bd8 | % 29
  bd4 r8 bd8 bd4 bd4 | % 30
  bd4 r8 bd8 bd4 r8 bd8 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1\mf
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\mf
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 }
\score { \header { piece = "No. 78" number = "78" opus = "Snare: quiet, long strokes under the melody. This example features a drag: two quick grace notes before the main note; keep the two small notes soft and close, then play the main note strongly. It also uses a flam and a smooth, closed (buzz) roll. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Adagio" 4 = 58 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  r2 sn4^\markup { \tiny "R" } \appoggiatura { sn32[ sn32] } sn4->^\markup { \tiny "rrL" } | % 8
  \break
  \mark \default sn4 r8 sn8 sn4 sn4 | % 9
  r4 sn4 r4 sn4 | % 10
  sn4 r4 sn4 sn4 | % 11
  sn4 r8 sn8 sn4 sn4 | % 12
  sn4 r4 sn8 sn8 sn4 | % 13
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 14
  r4 sn4 sn8 sn8 sn8 sn8 | % 15
  sn4 r4 \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default r4 sn4 r4 sn4 | % 17
  sn4 r4 sn8 sn8 sn4 | % 18
  sn4 r8 sn8 sn4 sn4 | % 19
  r4 sn4 sn8 sn8 sn8 sn8 | % 20
  r4 sn4 sn8 sn8 sn8 sn8 | % 21
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 22
  sn4 r8 sn8 sn4 sn4 | % 23
  r4 sn4 sn2:32-> | % 24
  \break
  \mark \default r4 sn4 r4 sn4 | % 25
  sn4 r4 sn8 sn8 sn4 | % 26
  r4 sn4 sn8 sn8 sn8 sn8 | % 27
  r4 sn4 r4 sn4 | % 28
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 29
  r4 sn4 sn8 sn8 sn8 sn8 | % 30
  sn4 r4 sn8 sn8 sn4 | % 31
  sn1:32-> | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 bd4 bd2 | % 10
  bd2 bd2 | % 11
  bd2 bd4 bd4 | % 12
  bd2 bd2 | % 13
  bd2 bd2 | % 14
  bd2 bd2 | % 15
  bd1 | % 16
  
  s1*4/4 | % 17
  bd2 bd2 | % 18
  bd1 | % 19
  bd2 bd4 bd4 | % 20
  bd2 bd2 | % 21
  bd1 | % 22
  bd2 bd2 | % 23
  bd2 bd4 bd4 | % 24
  
  bd2 bd2 | % 25
  bd2 bd2 | % 26
  bd2 bd2 | % 27
  bd2 bd4 bd4 | % 28
  bd2. bd4 | % 29
  bd1 | % 30
  bd2. bd4 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s4 s2.\mf
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 } }

\bookpart {  \header { title = "No. 79" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 79" number = "79" opus = "Snare: quiet, long strokes under the melody. This example features a 5-stroke roll: two double strokes and an accented final note, written as four sixteenths and an accent. It also uses a smooth, closed (buzz) roll and a 9-stroke roll. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Allegro" 4 = 90 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  r2 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 8
  \break
  \mark \default sn4 r4 sn8 sn8 sn4 | % 9
  sn4 r8 sn8 sn4 sn4 | % 10
  r4 sn4 r4 sn4 | % 11
  sn4 r4 sn8 sn8 sn4 | % 12
  sn4 r4 sn4 sn4 | % 13
  r4 sn4 sn8 sn8 sn8 sn8 | % 14
  r4 sn4 r4 sn4 | % 15
  sn4 r4 sn2:32-> | % 16
  \break
  \mark \default r4 sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 r8 sn8 sn4 sn4 | % 19
  r4 sn4 r4 sn4 | % 20
  sn4 r4 sn8 sn8 sn4 | % 21
  r4 sn4 sn8 sn8 sn8 sn8 | % 22
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 23
  sn4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 24
  \break
  \mark \default sn4 r8 sn8 sn4 sn4 | % 25
  sn4 r4 sn8 sn8 sn4 | % 26
  sn4 sn4 sn4 sn4 | % 27
  sn4 r8 sn8 sn4 sn4 | % 28
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 29
  sn4 sn4 sn4 sn4 | % 30
  r4 sn4 sn8 sn8 sn8 sn8 | % 31
  \acciaccatura sn8 sn4-> r4 r2 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd4 bd4 | % 9
  bd1 | % 10
  bd2 bd4 bd4 | % 11
  bd2. bd4 | % 12
  bd2. bd4 | % 13
  bd4 bd4 bd2 | % 14
  bd2. bd4 | % 15
  bd2 bd4 bd4 | % 16
  
  s1*4/4 | % 17
  bd2. bd4 | % 18
  bd2 bd2 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 bd4 bd2 | % 22
  bd2 bd2 | % 23
  bd2 bd2 | % 24
  
  bd2 bd2 | % 25
  bd1 | % 26
  bd2 bd2 | % 27
  bd2 bd4 bd4 | % 28
  bd1 | % 29
  bd2 bd2 | % 30
  bd1 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s4 s2.\mf
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 }
\score { \header { piece = "No. 80" number = "80" opus = "Snare: a steady two-step pulse. This example features a 9-stroke roll: four double strokes and an accented final note. It also uses a 7-stroke roll and a 5-stroke roll. Bass drum: two short, firm steps per bar with the tuba." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Tempo di marcia" 4 = 108 \mark \default sn4 sn4 sn4 sn4 | % 1
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 2
  r4 sn4-> r4 sn4-> | % 3
  r8 sn8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 4
  sn4 sn4 sn4 sn4 | % 5
  sn4-> r4 sn4 sn4 | % 6
  r4 sn4-> r4 sn4-> | % 7
  r4 r8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn4->^\markup { \tiny "R" } | % 8
  \break
  \mark \default sn4-> sn4 sn4-> sn4 | % 9
  r4 sn4 sn8 sn8 sn8 sn8 | % 10
  sn4-> r4 sn4 sn4 | % 11
  r4 r8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn4->^\markup { \tiny "R" } | % 12
  sn4-> r4 sn8 sn8 sn4-> | % 13
  sn8 sn8 sn4-> sn8 sn8 sn4-> | % 14
  sn4-> r8 sn8 sn4-> sn4 | % 15
  sn8 sn8 sn4-> sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 16
  \break
  \tempo "Più mosso" 4 = 116 \mark \default sn4-> sn4 sn4-> sn4 | % 17
  sn4-> r4 sn8 sn8 sn4-> | % 18
  sn4-> r8 sn8 sn4-> sn4 | % 19
  sn4-> r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 20
  sn4 sn4 sn4 sn4 | % 21
  sn4-> r8 sn8 sn4-> sn4 | % 22
  sn8-> sn8 sn8 sn8 sn8-> sn8 sn8 sn8 | % 23
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 24
  \break
  \mark \default sn4-> sn4 sn4-> sn4 | % 25
  r4 sn4-> r4 sn4-> | % 26
  sn4-> r4 sn8 sn8 sn4-> | % 27
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 28
  sn8 sn8 sn4-> sn8 sn8 sn4-> | % 29
  r4 sn4 sn8 sn8 sn8 sn8 | % 30
  sn4 sn4 sn4 sn4 | % 31
  sn4-> r4 r2 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 bd2. bd4 | % 1
  bd2 bd4 bd4 | % 2
  bd2. bd4 | % 3
  bd2 bd2 | % 4
  bd1 | % 5
  bd2 bd2 | % 6
  bd1 | % 7
  bd2 bd4 bd4 | % 8
  
  bd2 bd2 | % 9
  bd2 bd2 | % 10
  bd2 bd2 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd2 bd4 bd4 | % 14
  bd2 bd2 | % 15
  bd2. bd4 | % 16
  
  bd2 bd2 | % 17
  bd4 bd4 bd2 | % 18
  bd2 bd2 | % 19
  bd2 bd2 | % 20
  bd2 bd4 bd4 | % 21
  bd2 bd2 | % 22
  bd2 bd4 bd4 | % 23
  bd4 bd4 bd2 | % 24
  
  bd2 bd2 | % 25
  bd2 bd2 | % 26
  bd2. bd4 | % 27
  bd4 bd4 bd2 | % 28
  bd2. bd4 | % 29
  bd2 bd4 bd4 | % 30
  bd2. bd4 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1\mf
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\f
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\ff
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 } }

\bookpart {  \header { title = "No. 81" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 81" number = "81" opus = "Snare: an even pulse that never rushes. This example features a drag: two quick grace notes before the main note; keep the two small notes soft and close, then play the main note strongly. It also uses a smooth, closed (buzz) roll and a 9-stroke roll. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Allegretto" 4 = 86 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  r2 sn4^\markup { \tiny "R" } \appoggiatura { sn32[ sn32] } sn4->^\markup { \tiny "rrL" } | % 8
  \break
  \mark \default r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 9
  sn4 r4 sn4 sn4 | % 10
  r4 sn4 r4 sn4 | % 11
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 12
  r4 sn4 r4 sn4 | % 13
  sn4 r8 sn8 sn4 sn4 | % 14
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 15
  r4 sn4 sn2:32-> | % 16
  \break
  \mark \default r4 sn4 r4 sn4 | % 17
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 18
  sn4 sn4 sn4 sn4 | % 19
  sn4 r8 sn8 sn4 sn4 | % 20
  sn4 sn4 sn4 sn4 | % 21
  r4 sn4 sn8 sn8 sn8 sn8 | % 22
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 23
  sn4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 24
  \break
  \mark \default sn4 sn4 sn4 sn4 | % 25
  r4 sn4 r4 sn4 | % 26
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 27
  sn4 sn4 sn4 sn4 | % 28
  r4 sn4 sn8 sn8 sn8 sn8 | % 29
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 30
  r4 sn4 r4 sn4 | % 31
  sn1:32-> | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd1 | % 9
  bd4 bd4 bd2 | % 10
  bd1 | % 11
  bd2 bd4 bd4 | % 12
  bd2 bd4 bd4 | % 13
  bd2. bd4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  s1*4/4 | % 17
  bd4 bd4 bd2 | % 18
  bd2 bd2 | % 19
  bd2 bd2 | % 20
  bd2 bd2 | % 21
  bd2 bd2 | % 22
  bd2 bd2 | % 23
  bd2. bd4 | % 24
  
  bd2 bd2 | % 25
  bd2. bd4 | % 26
  bd2 bd2 | % 27
  bd1 | % 28
  bd2. bd4 | % 29
  bd2 bd2 | % 30
  bd2. bd4 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s4 s2.\mf
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 }
\score { \header { piece = "No. 82" number = "82" opus = "Snare: a gentle lilt on beats 2 and 3. This example features a 5-stroke roll: two double strokes and an accented final note, written as four sixteenths and an accent. It also uses a smooth, closed (buzz) roll and a 9-stroke roll. Bass drum: soft and round on beat 1 of every bar." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Allegro maestoso" 2 = 48 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  r2 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 48 \mark \default r4 sn4 sn4 | % 9
  r4 sn4 sn4 | % 10
  sn4 sn4 sn4 | % 11
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 12
  sn4 sn4 sn4 | % 13
  sn4-> r4 sn8 sn8 | % 14
  r4 sn4-> sn8 sn8 | % 15
  sn4 sn2:32-> | % 16
  \break
  \time 4/4 \tempo "Più mosso" 2 = 51 \mark \default r4 sn4 r4 sn4 | % 17
  sn4 r4 sn4 sn4 | % 18
  sn4 r8 sn8 sn4 sn4 | % 19
  r4 sn4 r4 sn4 | % 20
  r4 sn4 r4 sn4 | % 21
  sn4 r4 sn8 sn8 sn4 | % 22
  sn4 r8 sn8 sn4 sn4 | % 23
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 24
  \break
  \mark \default sn4-> sn4 sn4-> sn4 | % 25
  sn4-> r8 sn8 sn4-> sn4 | % 26
  sn4 sn4 sn4 sn4 | % 27
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 28
  sn4 sn4 sn4 sn4 | % 29
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 30
  sn4-> r8 sn8 sn4-> sn4 | % 31
  \acciaccatura sn8 sn4-> r4 r2 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  \time 3/4 bd2. | % 9
  bd4 r8 bd8 r4 | % 10
  bd2. | % 11
  bd2. | % 12
  bd4 r8 bd8 r4 | % 13
  bd2. | % 14
  bd4 r8 bd8 r4 | % 15
  bd2 bd4 | % 16
  
  \time 4/4 s1*4/4 | % 17
  bd2. bd4 | % 18
  bd4 bd4 bd2 | % 19
  bd2 bd4 bd4 | % 20
  bd4 bd4 bd2 | % 21
  bd2 bd2 | % 22
  bd4 bd4 bd2 | % 23
  bd2 bd4 bd4 | % 24
  
  bd2 bd2 | % 25
  bd2 bd2 | % 26
  bd2. bd4 | % 27
  bd4 bd4 bd2 | % 28
  bd2 bd2 | % 29
  bd4 bd4 bd2 | % 30
  bd2 bd2 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s2.\mp
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s4 s2.\f
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\ff
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 } }

\bookpart {  \header { title = "No. 83" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 83" number = "83" opus = "Snare: quiet, long strokes under the melody. Keep the strokes even, the accents clear and the entrances clean. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 3,2 5/4 \tempo "Moderato" 4 = 74 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default r4 sn4 r2 r4 | % 9
  sn4 sn4 r2 r4 | % 10
  sn4 r4 r2 r4 | % 11
  r4 sn8 sn8-> r2 r4 | % 12
  r4 sn4 r2 r4 | % 13
  sn4 sn4 r2 r4 | % 14
  sn4 r4 r2 r4 | % 15
  r4 sn8 sn8-> r2 r4 | % 16
  \break
  \mark \default r4 sn4 r2 r4 | % 17
  sn4 sn4 r2 r4 | % 18
  sn4 r4 r2 r4 | % 19
  r4 sn8 sn8-> r2 r4 | % 20
  r4 sn4 r2 r4 | % 21
  sn4 sn4 r2 r4 | % 22
  sn4 r4 r2 r4 | % 23
  r4 sn8 sn8-> r2 r4 | % 24
  \break
  \mark \default r4 sn4 r2 r4 | % 25
  sn4 sn4 r2 r4 | % 26
  sn4 r4 r2 r4 | % 27
  r4 sn8 sn8-> r2 r4 | % 28
  r4 sn4 r2 r4 | % 29
  sn4 sn4 r2 r4 | % 30
  sn4 r4 r2 r4 | % 31
  sn4-> r4 r2 r4 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 3,2 5/4 s1*5/4 | % 1
  s1*5/4 | % 2
  s1*5/4 | % 3
  s1*5/4 | % 4
  s1*5/4 | % 5
  s1*5/4 | % 6
  s1*5/4 | % 7
  s1*5/4 | % 8
  
  bd2 r2 r4 | % 9
  bd2 r2 r4 | % 10
  bd4 bd4 r2 r4 | % 11
  bd2 r2 r4 | % 12
  bd2 r2 r4 | % 13
  bd2 r2 r4 | % 14
  bd4 bd4 r2 r4 | % 15
  bd2 r2 r4 | % 16
  
  s1*5/4 | % 17
  bd2 r2 r4 | % 18
  bd4 bd4 r2 r4 | % 19
  bd2 r2 r4 | % 20
  bd2 r2 r4 | % 21
  bd2 r2 r4 | % 22
  bd4 bd4 r2 r4 | % 23
  bd2 r2 r4 | % 24
  
  bd2 r2 r4 | % 25
  bd2 r2 r4 | % 26
  bd4 bd4 r2 r4 | % 27
  bd2 r2 r4 | % 28
  bd2 r2 r4 | % 29
  bd2 r2 r4 | % 30
  bd4 bd4 r2 r4 | % 31
  bd2 r2 r4 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1 s4
  s1 s4
  s1 s4
  s1 s4
  s1 s4
  s1 s4
  s1 s4
  s1 s4
  s1\mp s4
  s1 s4
  s1 s4
  s1 s4
  s1\< s4
  s1 s4
  s1 s4
  s1\! s4
  s4 s1\mf
  s1 s4
  s1 s4
  s1 s4
  s1\< s4
  s1 s4
  s1 s4
  s1\! s4
  s1\f s4
  s1 s4
  s1 s4
  s1 s4
  s1\> s4
  s1 s4
  s1^\markup { \italic "rit." } s4
  s1\!\mp s4 } } >>
 }
\score { \header { piece = "No. 84" number = "84" opus = "Snare: a light, even, off-beat dance. This example features a 9-stroke roll: four double strokes and an accented final note. It also uses a paradiddle (R L R R, L R L L) and flam taps. Bass drum: lock with the bass line, soft and short." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Latin groove" 4 = 110 \mark \default ss4 r8 ss8 r4 ss4 | % 1
  r4 ss4 ss4 r4 | % 2
  ss4 r8 ss8 r4 ss4 | % 3
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 4
  ss4 r8 ss8 r4 ss4 | % 5
  r4 ss4 ss4 r4 | % 6
  ss4 r8 ss8 r4 ss4 | % 7
  r4 ss4 sn16->^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16->^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } | % 8
  \break
  \mark \default ss4 r8 ss8 r4 ss4 | % 9
  r4 ss4 ss4 r4 | % 10
  ss4 r8 ss8 r4 ss4 | % 11
  r4 ss4 sn16->^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16->^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } | % 12
  ss4 r8 ss8 r4 ss4 | % 13
  r4 ss4 ss4 r4 | % 14
  ss4 r8 ss8 r4 ss4 | % 15
  r4 ss4 \acciaccatura sn8 sn8^\markup { \tiny "lR" } sn8^\markup { \tiny "L" } \acciaccatura sn8 sn8^\markup { \tiny "rL" } sn8^\markup { \tiny "R" } | % 16
  \break
  \tempo "Più mosso" 4 = 118 \mark \default ss4 r8 ss8 r4 ss4 | % 17
  r4 ss4 ss4 r4 | % 18
  ss4 r8 ss8 r4 ss4 | % 19
  r4 ss4 \acciaccatura sn8 sn8^\markup { \tiny "lR" } sn8^\markup { \tiny "L" } \acciaccatura sn8 sn8^\markup { \tiny "rL" } sn8^\markup { \tiny "R" } | % 20
  ss4 r8 ss8 r4 ss4 | % 21
  r4 ss4 ss4 r4 | % 22
  ss4 r8 ss8 r4 ss4 | % 23
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 24
  \break
  \mark \default ss4 r8 ss8 r4 ss4 | % 25
  r4 ss4 ss4 r4 | % 26
  ss4 r8 ss8 r4 ss4 | % 27
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 28
  ss4 r8 ss8 r4 ss4 | % 29
  r4 ss4 ss4 r4 | % 30
  ss4 r8 ss8 r4 ss4 | % 31
  sn1:32-> | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 bd4 r8 bd8 bd4 r8 bd8 | % 1
  bd4 r8 bd8 bd4 bd4 | % 2
  bd4 r8 bd8 bd4 r8 bd8 | % 3
  bd4 r8 bd8 bd4 bd4 | % 4
  bd4 r8 bd8 bd4 r8 bd8 | % 5
  bd4 r8 bd8 bd4 bd4 | % 6
  bd4 r8 bd8 bd4 r8 bd8 | % 7
  bd4 r8 bd8 bd4 bd4 | % 8
  
  bd4 r8 bd8 bd4 r8 bd8 | % 9
  bd4 r8 bd8 bd4 bd4 | % 10
  bd4 r8 bd8 bd4 r8 bd8 | % 11
  bd4 r8 bd8 bd4 bd4 | % 12
  bd4 r8 bd8 bd4 r8 bd8 | % 13
  bd4 r8 bd8 bd4 bd4 | % 14
  bd4 r8 bd8 bd4 r8 bd8 | % 15
  bd4 r8 bd8 bd4 bd4 | % 16
  
  bd4 r8 bd8 bd4 r8 bd8 | % 17
  bd4 r8 bd8 bd4 bd4 | % 18
  bd4 r8 bd8 bd4 r8 bd8 | % 19
  bd4 r8 bd8 bd4 bd4 | % 20
  bd4 r8 bd8 bd4 r8 bd8 | % 21
  bd4 r8 bd8 bd4 bd4 | % 22
  bd4 r8 bd8 bd4 r8 bd8 | % 23
  bd4 r8 bd8 bd4 bd4 | % 24
  
  bd4 r8 bd8 bd4 r8 bd8 | % 25
  bd4 r8 bd8 bd4 bd4 | % 26
  bd4 r8 bd8 bd4 r8 bd8 | % 27
  bd4 r8 bd8 bd4 bd4 | % 28
  bd4 r8 bd8 bd4 r8 bd8 | % 29
  bd4 r8 bd8 bd4 bd4 | % 30
  bd4 r8 bd8 bd4 r8 bd8 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1\mf
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\mf
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 } }

\bookpart {  \header { title = "No. 85" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 85" number = "85" opus = "Snare: quiet, long strokes under the melody. This example features a flam: a quiet grace note played from a low stick just before the main note, which comes from a high stick; the two sounds are almost together. It also uses flam taps and a 9-stroke roll. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 2/2 \tempo "Allegro" 4 = 100 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  r2 \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 8
  \break
  \mark \default sn4 r4 sn8 sn8 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 r4 sn4 sn4 | % 11
  sn4 r4 sn8 sn8 sn4 | % 12
  sn4 sn4 sn4 sn4 | % 13
  sn4 r8 sn8 sn4 sn4 | % 14
  r4 sn4 r4 sn4 | % 15
  sn4 sn4 \acciaccatura sn8 sn8^\markup { \tiny "lR" } sn8^\markup { \tiny "L" } \acciaccatura sn8 sn8^\markup { \tiny "rL" } sn8^\markup { \tiny "R" } | % 16
  \break
  \mark \default r4 sn4 r4 sn4 | % 17
  r4 sn4 sn8 sn8 sn8 sn8 | % 18
  sn4 r8 sn8 sn4 sn4 | % 19
  sn4 sn4 sn4 sn4 | % 20
  r4 sn4 sn8 sn8 sn8 sn8 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 r8 sn8 sn4 sn4 | % 23
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 24
  \break
  \mark \default sn4 sn4 sn4 sn4 | % 25
  sn4 r4 sn4 sn4 | % 26
  sn4 r8 sn8 sn4 sn4 | % 27
  sn4 sn4 sn4 sn4 | % 28
  r4 sn4 r4 sn4 | % 29
  r4 sn4 sn8 sn8 sn8 sn8 | % 30
  sn4 r8 sn8 sn4 sn4 | % 31
  \acciaccatura sn8 sn4-> r4 r2 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 2/2 s1*2/2 | % 1
  s1*2/2 | % 2
  s1*2/2 | % 3
  s1*2/2 | % 4
  s1*2/2 | % 5
  s1*2/2 | % 6
  s1*2/2 | % 7
  s1*2/2 | % 8
  
  bd2 bd4 bd4 | % 9
  bd1 | % 10
  bd2 bd4 bd4 | % 11
  bd2 bd2 | % 12
  bd2 bd4 bd4 | % 13
  bd2 bd2 | % 14
  bd2 bd4 bd4 | % 15
  bd2. bd4 | % 16
  
  s1*2/2 | % 17
  bd4 bd4 bd2 | % 18
  bd2. bd4 | % 19
  bd2 bd4 bd4 | % 20
  bd2 bd2 | % 21
  bd2. bd4 | % 22
  bd2 bd2 | % 23
  bd2 bd2 | % 24
  
  bd2 bd2 | % 25
  bd2 bd4 bd4 | % 26
  bd2 bd2 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 bd4 bd2 | % 30
  bd2 bd2 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s4 s2.\mf
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 }
\score { \header { piece = "No. 86" number = "86" opus = "Snare: quiet, long strokes under the melody. Keep the strokes even, the accents clear and the entrances clean. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 12/8 \tempo "Andante" 4. = 36 \mark \default R1*12/8 | % 1
  R1*12/8 | % 2
  R1*12/8 | % 3
  R1*12/8 | % 4
  R1*12/8 | % 5
  R1*12/8 | % 6
  R1*12/8 | % 7
  R1*12/8 | % 8
  \break
  \mark \default r4. sn4. r4. r4. | % 9
  sn4. sn4. r4. r4. | % 10
  sn4. sn8 sn8 sn8 r4. r4. | % 11
  r4. sn8 sn8 sn8-> r4. r4. | % 12
  r4. sn4. r4. r4. | % 13
  sn4. sn4. r4. r4. | % 14
  sn4. sn8 sn8 sn8 r4. r4. | % 15
  r4. sn8 sn8 sn8-> r4. r4. | % 16
  \break
  \tempo "Più mosso" 4. = 38 \mark \default r4. sn4. r4. r4. | % 17
  sn4. sn4. r4. r4. | % 18
  sn4. sn8 sn8 sn8 r4. r4. | % 19
  r4. sn8 sn8 sn8-> r4. r4. | % 20
  r4. sn4. r4. r4. | % 21
  sn4. sn4. r4. r4. | % 22
  sn4. sn8 sn8 sn8 r4. r4. | % 23
  r4. sn8 sn8 sn8-> r4. r4. | % 24
  \break
  \mark \default r4. sn4. r4. r4. | % 25
  sn4. sn4. r4. r4. | % 26
  sn4. sn8 sn8 sn8 r4. r4. | % 27
  r4. sn8 sn8 sn8-> r4. r4. | % 28
  r4. sn4. r4. r4. | % 29
  sn4. sn4. r4. r4. | % 30
  sn4. sn8 sn8 sn8 r4. r4. | % 31
  sn4.-> r4. r4. r4. | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 12/8 s1*12/8 | % 1
  s1*12/8 | % 2
  s1*12/8 | % 3
  s1*12/8 | % 4
  s1*12/8 | % 5
  s1*12/8 | % 6
  s1*12/8 | % 7
  s1*12/8 | % 8
  
  bd4. r4. r4. r4. | % 9
  bd4. bd4. r4. r4. | % 10
  bd4. r4. r4. r4. | % 11
  bd4. bd8 bd8 r8 r4. r4. | % 12
  bd4. r4. r4. r4. | % 13
  bd4. bd4. r4. r4. | % 14
  bd4. r4. r4. r4. | % 15
  bd4. bd8 bd8 r8 r4. r4. | % 16
  
  s1*12/8 | % 17
  bd4. bd4. r4. r4. | % 18
  bd4. r4. r4. r4. | % 19
  bd4. bd8 bd8 r8 r4. r4. | % 20
  bd4. r4. r4. r4. | % 21
  bd4. bd4. r4. r4. | % 22
  bd4. r4. r4. r4. | % 23
  bd4. bd8 bd8 r8 r4. r4. | % 24
  
  bd4. r4. r4. r4. | % 25
  bd4. bd4. r4. r4. | % 26
  bd4. r4. r4. r4. | % 27
  bd4. bd8 bd8 r8 r4. r4. | % 28
  bd4. r4. r4. r4. | % 29
  bd4. bd4. r4. r4. | % 30
  bd4. r4. r4. r4. | % 31
  bd4. r4. r4. r4. | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1 s2
  s1 s2
  s1 s2
  s1 s2
  s1 s2
  s1 s2
  s1 s2
  s1 s2
  s1\p s2
  s1 s2
  s1 s2
  s1 s2
  s1\< s2
  s1 s2
  s1 s2
  s1\! s2
  s4. s1\mp s8
  s1 s2
  s1 s2
  s1 s2
  s1\< s2
  s1 s2
  s1 s2
  s1\! s2
  s1\p s2
  s1 s2
  s1 s2
  s1 s2
  s1\> s2
  s1 s2
  s1^\markup { \italic "rit." } s2
  s1\!\mp s2 } } >>
 } }

\bookpart {  \header { title = "No. 87" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 87" number = "87" opus = "Snare: a steady two-step pulse. This example features a 9-stroke roll: four double strokes and an accented final note. It also uses a 5-stroke roll and a flam. Bass drum: two short, firm steps per bar with the tuba." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 2/2 \tempo "March" 4 = 106 \mark \default sn4-> r4 sn8 sn8 sn4-> | % 1
  r4 sn4-> r4 sn4-> | % 2
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 3
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 4
  sn4-> r8 sn8 sn4-> sn4 | % 5
  r4 sn4 sn8 sn8 sn8 sn8 | % 6
  r4 sn4-> r4 sn4-> | % 7
  r4 sn4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 8
  \break
  \mark \default sn4-> sn4 sn4-> sn4 | % 9
  sn8 sn8 sn4-> sn8 sn8 sn4-> | % 10
  sn4 sn4 sn4 sn4 | % 11
  sn8 sn8 sn4-> sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 12
  sn8 sn8 sn4-> sn8 sn8 sn4-> | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4-> r4 sn4 sn4 | % 15
  sn4 sn4 \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 16
  \break
  \mark \default sn4-> sn4 sn4-> sn4 | % 17
  sn8 sn8 sn4-> sn8 sn8 sn4-> | % 18
  sn4-> r4 sn8 sn8 sn4-> | % 19
  sn8 sn8 sn4-> \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 20
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 21
  sn8 sn8 sn4-> sn8 sn8 sn4-> | % 22
  sn8-> sn8 sn8 sn8 sn8-> sn8 sn8 sn8 | % 23
  sn8 sn8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 24
  \break
  \mark \default sn4-> sn4 sn4-> sn4 | % 25
  sn8 sn8 sn4-> sn8 sn8 sn4-> | % 26
  r4 sn4-> r4 sn4-> | % 27
  sn8 sn8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 28
  sn8-> sn8 sn8 sn8 sn8-> sn8 sn8 sn8 | % 29
  r4 sn4-> r4 sn4-> | % 30
  sn4-> r8 sn8 sn4-> sn4 | % 31
  sn1:32-> | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 2/2 bd2 bd2 | % 1
  bd1 | % 2
  bd2 bd2 | % 3
  bd2 bd4 bd4 | % 4
  bd2 bd2 | % 5
  bd2. bd4 | % 6
  bd2 bd2 | % 7
  bd2 bd4 bd4 | % 8
  
  bd2 bd2 | % 9
  bd1 | % 10
  bd4 bd4 bd2 | % 11
  bd2 bd2 | % 12
  bd2 bd4 bd4 | % 13
  bd1 | % 14
  bd2 bd4 bd4 | % 15
  bd2 bd2 | % 16
  
  bd2 bd2 | % 17
  bd1 | % 18
  bd2 bd2 | % 19
  bd2 bd4 bd4 | % 20
  bd2 bd2 | % 21
  bd2 bd2 | % 22
  bd2 bd2 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd2 bd2 | % 26
  bd2 bd4 bd4 | % 27
  bd4 bd4 bd2 | % 28
  bd2 bd4 bd4 | % 29
  bd1 | % 30
  bd2 bd4 bd4 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1\mf
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\f
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\ff
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 }
\score { \header { piece = "No. 88" number = "88" opus = "Snare: quiet, long strokes under the melody. This example features a 7-stroke roll: three double strokes and an accented final note. It also uses a drag and a flam. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 3/4 \tempo "Andante" 4 = 58 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  r8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn4->^\markup { \tiny "R" } | % 8
  \break
  \mark \default r4 sn8 sn8 sn4 | % 9
  sn4 sn4 sn4 | % 10
  r4 sn4 sn4 | % 11
  r4 sn8 sn8 sn4 | % 12
  r4 sn4 sn4 | % 13
  r4 sn8 sn8 sn4 | % 14
  sn4 r4 sn8 sn8 | % 15
  r4 sn4^\markup { \tiny "R" } \appoggiatura { sn32[ sn32] } sn4->^\markup { \tiny "rrL" } | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default r4 sn4 sn4 | % 17
  sn4 sn4 sn4 | % 18
  r4 sn4 sn8 sn8 | % 19
  sn4 r4 sn8 sn8 | % 20
  sn4 sn4 sn4 | % 21
  r4 sn4 sn4 | % 22
  r4 sn8 sn8 sn4 | % 23
  sn4 \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 24
  \break
  \mark \default sn4 sn4 sn4 | % 25
  r4 sn4 sn8 sn8 | % 26
  sn4 r4 sn8 sn8 | % 27
  sn4 sn4 sn4 | % 28
  sn4 sn4 sn4 | % 29
  r4 sn8 sn8 sn4 | % 30
  r4 sn4 sn8 sn8 | % 31
  \acciaccatura sn8 sn4-> r4 r4 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 3/4 s1*3/4 | % 1
  s1*3/4 | % 2
  s1*3/4 | % 3
  s1*3/4 | % 4
  s1*3/4 | % 5
  s1*3/4 | % 6
  s1*3/4 | % 7
  s1*3/4 | % 8
  
  bd4 bd4 r4 | % 9
  bd2 bd4 | % 10
  bd4 bd4 r4 | % 11
  bd2. | % 12
  bd4 bd4 r4 | % 13
  bd4 r8 bd8 r4 | % 14
  bd4 bd4 r4 | % 15
  bd2 bd4 | % 16
  
  s1*3/4 | % 17
  bd4 r8 bd8 r4 | % 18
  bd2 bd4 | % 19
  bd2. | % 20
  bd4 r8 bd8 r4 | % 21
  bd2. | % 22
  bd4 r8 bd8 r4 | % 23
  bd2. | % 24
  
  bd4 bd4 r4 | % 25
  bd2. | % 26
  bd4 bd4 r4 | % 27
  bd4 r8 bd8 r4 | % 28
  bd2. | % 29
  bd4 bd4 r4 | % 30
  bd2. | % 31
  bd2. | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.
  s2.\mp
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s4 s2\mf
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s2.\f
  s2.
  s2.
  s2.
  s2.\>
  s2.
  s2.^\markup { \italic "rit." }
  s2.\!\mp } } >>
 } }

\bookpart {  \header { title = "No. 89" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 89" number = "89" opus = "Snare: quiet, long strokes under the melody. This example features a 5-stroke roll: two double strokes and an accented final note, written as four sixteenths and an accent. It also uses a smooth, closed (buzz) roll and a 9-stroke roll. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 2/2 \tempo "Allegretto" 4 = 84 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  r2 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 8
  \break
  \mark \default r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 9
  sn4 r4 sn4 sn4 | % 10
  r4 sn4 r4 sn4 | % 11
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 12
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 r8 sn8 sn4 sn4 | % 15
  r8 sn8 r8 sn8 sn2:32-> | % 16
  \break
  \mark \default r4 sn4 r4 sn4 | % 17
  sn4 r8 sn8 sn4 sn4 | % 18
  sn4 r4 sn8 sn8 sn4 | % 19
  sn4 sn4 sn4 sn4 | % 20
  sn4 r4 sn8 sn8 sn4 | % 21
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 22
  r4 sn4 sn8 sn8 sn8 sn8 | % 23
  sn4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 24
  \break
  \mark \default sn4 r4 sn8 sn8 sn4 | % 25
  sn4 r8 sn8 sn4 sn4 | % 26
  r4 sn4 sn8 sn8 sn8 sn8 | % 27
  sn4 r4 sn8 sn8 sn4 | % 28
  sn4 r8 sn8 sn4 sn4 | % 29
  sn4 r4 sn4 sn4 | % 30
  r4 sn4 sn8 sn8 sn8 sn8 | % 31
  sn4-> r4 r2 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 2/2 s1*2/2 | % 1
  s1*2/2 | % 2
  s1*2/2 | % 3
  s1*2/2 | % 4
  s1*2/2 | % 5
  s1*2/2 | % 6
  s1*2/2 | % 7
  s1*2/2 | % 8
  
  bd1 | % 9
  bd2. bd4 | % 10
  bd1 | % 11
  bd2 bd2 | % 12
  bd2 bd2 | % 13
  bd2 bd2 | % 14
  bd2 bd2 | % 15
  bd1 | % 16
  
  s1*2/2 | % 17
  bd2. bd4 | % 18
  bd2 bd4 bd4 | % 19
  bd2 bd2 | % 20
  bd2 bd2 | % 21
  bd1 | % 22
  bd2 bd2 | % 23
  bd2 bd2 | % 24
  
  bd2 bd4 bd4 | % 25
  bd4 bd4 bd2 | % 26
  bd2 bd4 bd4 | % 27
  bd2 bd2 | % 28
  bd1 | % 29
  bd4 bd4 bd2 | % 30
  bd1 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s4 s2.\mf
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 }
\score { \header { piece = "No. 90" number = "90" opus = "Snare: a light, rolling pulse (swing the eighth notes). This example features a smooth, closed (buzz) roll: press the sticks lightly and let the sound stay even from start to finish. Bass drum: feather the beats, very light." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Medium swing" 4 = 104 \mark \default r4 sn4 r4 sn4 | % 1
  r4 sn4 r4 sn4 | % 2
  r4 sn4 r4 sn4-> | % 3
  r4 sn4 \tuplet 3/2 { sn8^\markup { \tiny "R" } sn8^\markup { \tiny "L" } sn8^\markup { \tiny "R" } } sn4->^\markup { \tiny "L" } | % 4
  r4 sn4 r4 sn4 | % 5
  r4 sn4 r4 sn4 | % 6
  r4 sn4 r4 sn4-> | % 7
  r4 sn4 \tuplet 3/2 { sn4^\markup { \tiny "R" } sn4^\markup { \tiny "L" } sn4->^\markup { \tiny "R" } } | % 8
  \break
  \mark \default r4 sn4 r4 sn4 | % 9
  r4 sn4 r4 sn4 | % 10
  r4 sn4 r4 sn4-> | % 11
  r4 sn4 \tuplet 3/2 { sn4^\markup { \tiny "R" } sn4^\markup { \tiny "L" } sn4->^\markup { \tiny "R" } } | % 12
  r4 sn4 r4 sn4 | % 13
  r4 sn4 r4 sn4 | % 14
  r4 sn4 r4 sn4-> | % 15
  r4 sn4 r4 \tuplet 3/2 { sn8^\markup { \tiny "R" } sn8^\markup { \tiny "L" } sn8->^\markup { \tiny "R" } } | % 16
  \break
  \tempo "Più mosso" 4 = 112 \mark \default r4 sn4 r4 sn4 | % 17
  r4 sn4 r4 sn4 | % 18
  r4 sn4 r4 sn4-> | % 19
  r4 sn4 r4 \tuplet 3/2 { sn8^\markup { \tiny "R" } sn8^\markup { \tiny "L" } sn8->^\markup { \tiny "R" } } | % 20
  r4 sn4 r4 sn4 | % 21
  r4 sn4 r4 sn4 | % 22
  r4 sn4 r4 sn4-> | % 23
  r4 sn4 \tuplet 3/2 { sn8^\markup { \tiny "R" } sn8^\markup { \tiny "L" } sn8^\markup { \tiny "R" } } sn4->^\markup { \tiny "L" } | % 24
  \break
  \mark \default r4 sn4 r4 sn4 | % 25
  r4 sn4 r4 sn4 | % 26
  r4 sn4 r4 sn4-> | % 27
  r4 sn4 \tuplet 3/2 { sn8^\markup { \tiny "R" } sn8^\markup { \tiny "L" } sn8^\markup { \tiny "R" } } sn4->^\markup { \tiny "L" } | % 28
  r4 sn4 r4 sn4 | % 29
  r4 sn4 r4 sn4 | % 30
  r4 sn4 r4 sn4-> | % 31
  sn1:32-> | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 bd4 bd4 bd4 bd4 | % 1
  bd4 bd4 bd4 bd4 | % 2
  bd4 bd4 bd4 bd4 | % 3
  bd4 bd4 bd4 bd4 | % 4
  bd4 bd4 bd4 bd4 | % 5
  bd4 bd4 bd4 bd4 | % 6
  bd4 bd4 bd4 bd4 | % 7
  bd4 bd4 bd4 bd4 | % 8
  
  bd4 bd4 bd4 bd4 | % 9
  bd4 bd4 bd4 bd4 | % 10
  bd4 bd4 bd4 bd4 | % 11
  bd4 bd4 bd4 bd4 | % 12
  bd4 bd4 bd4 bd4 | % 13
  bd4 bd4 bd4 bd4 | % 14
  bd4 bd4 bd4 bd4 | % 15
  bd4 bd4 bd4 bd4 | % 16
  
  bd4 bd4 bd4 bd4 | % 17
  bd4 bd4 bd4 bd4 | % 18
  bd4 bd4 bd4 bd4 | % 19
  bd4 bd4 bd4 bd4 | % 20
  bd4 bd4 bd4 bd4 | % 21
  bd4 bd4 bd4 bd4 | % 22
  bd4 bd4 bd4 bd4 | % 23
  bd4 bd4 bd4 bd4 | % 24
  
  bd4 bd4 bd4 bd4 | % 25
  bd4 bd4 bd4 bd4 | % 26
  bd4 bd4 bd4 bd4 | % 27
  bd4 bd4 bd4 bd4 | % 28
  bd4 bd4 bd4 bd4 | % 29
  bd4 bd4 bd4 bd4 | % 30
  bd4 bd4 bd4 bd4 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1\mf
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\mf
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 } }

\bookpart {  \header { title = "No. 91" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 91" number = "91" opus = "Snare: a light, even, off-beat dance. This example features a 9-stroke roll: four double strokes and an accented final note. It also uses a flam and a paradiddle (R L R R, L R L L). Bass drum: lock with the bass line, soft and short." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Bossa nova" 4 = 108 \mark \default ss4 r8 ss8 r4 ss4 | % 1
  r4 ss4 ss4 r4 | % 2
  ss4 r8 ss8 r4 ss4 | % 3
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 4
  ss4 r8 ss8 r4 ss4 | % 5
  r4 ss4 ss4 r4 | % 6
  ss4 r8 ss8 r4 ss4 | % 7
  r4 ss4 \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 8
  \break
  \mark \default ss4 r8 ss8 r4 ss4 | % 9
  r4 ss4 ss4 r4 | % 10
  ss4 r8 ss8 r4 ss4 | % 11
  r4 ss4 \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 12
  ss4 r8 ss8 r4 ss4 | % 13
  r4 ss4 ss4 r4 | % 14
  ss4 r8 ss8 r4 ss4 | % 15
  r4 ss4 sn16->^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16->^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } | % 16
  \break
  \mark \default ss4 r8 ss8 r4 ss4 | % 17
  r4 ss4 ss4 r4 | % 18
  ss4 r8 ss8 r4 ss4 | % 19
  r4 ss4 sn16->^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16->^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } | % 20
  ss4 r8 ss8 r4 ss4 | % 21
  r4 ss4 ss4 r4 | % 22
  ss4 r8 ss8 r4 ss4 | % 23
  r4 ss4 sn2:32-> | % 24
  \break
  \mark \default ss4 r8 ss8 r4 ss4 | % 25
  r4 ss4 ss4 r4 | % 26
  ss4 r8 ss8 r4 ss4 | % 27
  r4 ss4 sn2:32-> | % 28
  ss4 r8 ss8 r4 ss4 | % 29
  r4 ss4 ss4 r4 | % 30
  ss4 r8 ss8 r4 ss4 | % 31
  \acciaccatura sn8 sn4-> r4 r2 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 bd4 r8 bd8 bd4 r8 bd8 | % 1
  bd4 r8 bd8 bd4 bd4 | % 2
  bd4 r8 bd8 bd4 r8 bd8 | % 3
  bd4 r8 bd8 bd4 bd4 | % 4
  bd4 r8 bd8 bd4 r8 bd8 | % 5
  bd4 r8 bd8 bd4 bd4 | % 6
  bd4 r8 bd8 bd4 r8 bd8 | % 7
  bd4 r8 bd8 bd4 bd4 | % 8
  
  bd4 r8 bd8 bd4 r8 bd8 | % 9
  bd4 r8 bd8 bd4 bd4 | % 10
  bd4 r8 bd8 bd4 r8 bd8 | % 11
  bd4 r8 bd8 bd4 bd4 | % 12
  bd4 r8 bd8 bd4 r8 bd8 | % 13
  bd4 r8 bd8 bd4 bd4 | % 14
  bd4 r8 bd8 bd4 r8 bd8 | % 15
  bd4 r8 bd8 bd4 bd4 | % 16
  
  bd4 r8 bd8 bd4 r8 bd8 | % 17
  bd4 r8 bd8 bd4 bd4 | % 18
  bd4 r8 bd8 bd4 r8 bd8 | % 19
  bd4 r8 bd8 bd4 bd4 | % 20
  bd4 r8 bd8 bd4 r8 bd8 | % 21
  bd4 r8 bd8 bd4 bd4 | % 22
  bd4 r8 bd8 bd4 r8 bd8 | % 23
  bd4 r8 bd8 bd4 bd4 | % 24
  
  bd4 r8 bd8 bd4 r8 bd8 | % 25
  bd4 r8 bd8 bd4 bd4 | % 26
  bd4 r8 bd8 bd4 r8 bd8 | % 27
  bd4 r8 bd8 bd4 bd4 | % 28
  bd4 r8 bd8 bd4 r8 bd8 | % 29
  bd4 r8 bd8 bd4 bd4 | % 30
  bd4 r8 bd8 bd4 r8 bd8 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1\mf
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\mf
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 }
\score { \header { piece = "No. 92" number = "92" opus = "Snare: a steady backbeat. This example features a 9-stroke roll: four double strokes and an accented final note. It also uses a 7-stroke roll and a drag. Bass drum: lock with the bass line." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Straight eighths" 4 = 110 \mark \default r4 sn4-> r4 sn4-> | % 1
  r4 sn4-> r8 sn8 sn4-> | % 2
  r8 sn8 sn4-> sn4 sn4-> | % 3
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 4
  r4 sn4-> r4 sn4-> | % 5
  r4 sn4-> r8 sn8 sn4-> | % 6
  r8 sn8 sn4-> sn4 sn4-> | % 7
  r4 r8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn4->^\markup { \tiny "R" } | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 110 \mark \default r4 sn4 sn4 | % 9
  r4 sn4 sn4 | % 10
  sn8 sn8 sn4 sn4-> | % 11
  r8 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn4->^\markup { \tiny "R" } | % 12
  sn8 sn8 sn4 sn4-> | % 13
  r4 sn4-> sn8 sn8 | % 14
  r4 sn4 sn4 | % 15
  sn8 sn8 sn4^\markup { \tiny "R" } \appoggiatura { sn32[ sn32] } sn4->^\markup { \tiny "rrL" } | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 118 \mark \default r4 sn4-> r4 sn4-> | % 17
  r4 sn4-> r8 sn8 sn4-> | % 18
  r8 sn8 sn4-> sn4 sn4-> | % 19
  r4 sn4-> sn4^\markup { \tiny "R" } \appoggiatura { sn32[ sn32] } sn4->^\markup { \tiny "rrL" } | % 20
  r4 sn4-> r4 sn4-> | % 21
  r4 sn4-> r8 sn8 sn4-> | % 22
  r8 sn8 sn4-> sn4 sn4-> | % 23
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 24
  \break
  \mark \default r4 sn4-> r4 sn4-> | % 25
  r4 sn4-> r8 sn8 sn4-> | % 26
  r8 sn8 sn4-> sn4 sn4-> | % 27
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 28
  r4 sn4-> r4 sn4-> | % 29
  r4 sn4-> r8 sn8 sn4-> | % 30
  r8 sn8 sn4-> sn4 sn4-> | % 31
  sn4-> r4 r2 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 bd2 bd2 | % 1
  bd4 r8 bd8 bd2 | % 2
  bd8 bd8 r4 bd4 bd4 | % 3
  bd2 bd8 bd8 r4 | % 4
  bd2 bd2 | % 5
  bd4 r8 bd8 bd2 | % 6
  bd8 bd8 r4 bd4 bd4 | % 7
  bd2 bd8 bd8 r4 | % 8
  
  \time 3/4 bd2. | % 9
  bd2. | % 10
  bd4 bd4 r4 | % 11
  bd2. | % 12
  bd2. | % 13
  bd4 r8 bd8 r4 | % 14
  bd2. | % 15
  bd4 bd4 r4 | % 16
  
  \time 4/4 bd2 bd2 | % 17
  bd4 r8 bd8 bd2 | % 18
  bd8 bd8 r4 bd4 bd4 | % 19
  bd2 bd8 bd8 r4 | % 20
  bd2 bd2 | % 21
  bd4 r8 bd8 bd2 | % 22
  bd8 bd8 r4 bd4 bd4 | % 23
  bd2 bd8 bd8 r4 | % 24
  
  bd2 bd2 | % 25
  bd4 r8 bd8 bd2 | % 26
  bd8 bd8 r4 bd4 bd4 | % 27
  bd2 bd8 bd8 r4 | % 28
  bd2 bd2 | % 29
  bd4 r8 bd8 bd2 | % 30
  bd8 bd8 r4 bd4 bd4 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1\mf
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s2.\mp
  s2.
  s2.
  s2.
  s2.\<
  s2.
  s2.
  s2.\!
  s1\f
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\ff
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 } }

\bookpart {  \header { title = "No. 93" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 93" number = "93" opus = "Snare: quiet, long strokes under the melody. This example features a drag: two quick grace notes before the main note; keep the two small notes soft and close, then play the main note strongly. It also uses a smooth, closed (buzz) roll and a 9-stroke roll. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Adagio" 4 = 72 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  r2 sn4^\markup { \tiny "R" } \appoggiatura { sn32[ sn32] } sn4->^\markup { \tiny "rrL" } | % 8
  \break
  \mark \default sn4 r8 sn8 sn4 sn4 | % 9
  r4 sn4 r4 sn4 | % 10
  sn4 sn4 sn4 sn4 | % 11
  sn4 r8 sn8 sn4 sn4 | % 12
  sn4 r8 sn8 sn4 sn4 | % 13
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 14
  r4 sn4 r4 sn4 | % 15
  sn4 r8 sn8 sn2:32-> | % 16
  \break
  \mark \default r4 sn4 r4 sn4 | % 17
  sn4 r4 sn4 sn4 | % 18
  sn4 r8 sn8 sn4 sn4 | % 19
  sn4 sn4 sn4 sn4 | % 20
  sn4 sn4 sn4 sn4 | % 21
  sn4 r8 sn8 sn4 sn4 | % 22
  sn4 r4 sn4 sn4 | % 23
  sn4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 24
  \break
  \mark \default r4 sn4 sn8 sn8 sn8 sn8 | % 25
  sn4 r8 sn8 sn4 sn4 | % 26
  sn4 r4 sn4 sn4 | % 27
  r4 sn4 sn8 sn8 sn8 sn8 | % 28
  r4 sn4 sn8 sn8 sn8 sn8 | % 29
  r4 sn4 r4 sn4 | % 30
  sn4 sn4 sn4 sn4 | % 31
  sn1:32-> | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd2. bd4 | % 10
  bd2 bd2 | % 11
  bd2 bd4 bd4 | % 12
  bd2 bd2 | % 13
  bd2 bd4 bd4 | % 14
  bd2 bd2 | % 15
  bd2 bd2 | % 16
  
  s1*4/4 | % 17
  bd2. bd4 | % 18
  bd2 bd2 | % 19
  bd4 bd4 bd2 | % 20
  bd2 bd2 | % 21
  bd2 bd2 | % 22
  bd2 bd2 | % 23
  bd1 | % 24
  
  bd2 bd4 bd4 | % 25
  bd2 bd2 | % 26
  bd2 bd4 bd4 | % 27
  bd2. bd4 | % 28
  bd2 bd2 | % 29
  bd2 bd4 bd4 | % 30
  bd2 bd2 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s4 s2.\mf
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 }
\score { \header { piece = "No. 94" number = "94" opus = "Snare: a steady two-step pulse. This example features a flam: a quiet grace note played from a low stick just before the main note, which comes from a high stick; the two sounds are almost together. It also uses a 5-stroke roll and a smooth, closed (buzz) roll. Bass drum: two short, firm steps per bar with the tuba." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 2/4 \tempo "Alla marcia" 4 = 102 \mark \default sn4-> sn8 sn8 | % 1
  sn8 sn8 sn4-> | % 2
  r4 sn4 | % 3
  sn8 sn8 \acciaccatura sn8 sn4->^\markup { \tiny "lR" } | % 4
  r4 sn8 sn8 | % 5
  r4 sn4 | % 6
  sn4-> sn8 sn8 | % 7
  r4 \acciaccatura sn8 sn4->^\markup { \tiny "lR" } | % 8
  \break
  \mark \default sn8-> sn8 sn8-> sn8 | % 9
  sn8 sn8 sn4-> | % 10
  r4 sn8 sn8 | % 11
  sn8 sn8 \acciaccatura sn8 sn4->^\markup { \tiny "lR" } | % 12
  r4 sn4 | % 13
  sn8 sn8 sn4-> | % 14
  sn4-> sn8 sn8 | % 15
  sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 16
  \break
  \tempo "Più mosso" 4 = 110 \mark \default sn8-> sn8 sn8-> sn8 | % 17
  sn4-> sn8 sn8 | % 18
  sn4 sn4 | % 19
  sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 20
  sn8 sn8 sn4-> | % 21
  sn4-> sn8 sn8 | % 22
  r4 sn4 | % 23
  sn4-> sn4:32-> | % 24
  \break
  \mark \default sn8-> sn8 sn8-> sn8 | % 25
  sn4-> sn8 sn8 | % 26
  r4 sn8 sn8 | % 27
  sn4-> sn4:32-> | % 28
  sn4-> sn8 sn8 | % 29
  r4 sn8 sn8 | % 30
  sn4 sn4 | % 31
  \acciaccatura sn8 sn4-> r4 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 2/4 bd2 | % 1
  r4 bd4 | % 2
  bd2 | % 3
  bd4 r8 bd8 | % 4
  bd4 r8 bd8 | % 5
  r4 bd4 | % 6
  bd4 r8 bd8 | % 7
  bd4 bd4 | % 8
  
  bd4 bd4 | % 9
  bd4 r8 bd8 | % 10
  bd2 | % 11
  r4 bd4 | % 12
  bd4 bd4 | % 13
  bd4 r8 bd8 | % 14
  bd4 bd4 | % 15
  r4 bd4 | % 16
  
  bd4 bd4 | % 17
  bd4 bd4 | % 18
  bd2 | % 19
  bd8 bd8 bd4 | % 20
  bd4 bd4 | % 21
  bd4 r8 bd8 | % 22
  bd4 bd4 | % 23
  bd2 | % 24
  
  bd4 bd4 | % 25
  r4 bd4 | % 26
  bd4 r8 bd8 | % 27
  bd8 bd8 bd4 | % 28
  r4 bd4 | % 29
  bd4 bd4 | % 30
  r4 bd4 | % 31
  bd2 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s2\mf
  s2
  s2
  s2
  s2
  s2
  s2
  s2
  s2\f
  s2
  s2
  s2
  s2\<
  s2
  s2
  s2\!
  s2
  s2
  s2
  s2
  s2\<
  s2
  s2
  s2\!
  s2\ff
  s2
  s2
  s2
  s2\>
  s2
  s2^\markup { \italic "rit." }
  s2\!\mp } } >>
 } }

\bookpart { \paper { system-system-spacing = #'((basic-distance . 11.5) (minimum-distance . 8) (padding . 1.5) (stretchability . 1)) } \header { title = "No. 95" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 95" number = "95" opus = "Snare: quiet, long strokes under the melody. This example features a flam: a quiet grace note played from a low stick just before the main note, which comes from a high stick; the two sounds are almost together. It also uses flam taps and a smooth, closed (buzz) roll. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Allegretto" 4 = 100 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  r2 \acciaccatura sn8 sn4^\markup { \tiny "lR" } \acciaccatura sn8 sn4->^\markup { \tiny "rL" } | % 8
  \break
  \mark \default r4 sn4 r4 sn4 | % 9
  r4 sn4 sn8 sn8 sn8 sn8 | % 10
  sn4 r4 sn4 sn4 | % 11
  r4 sn4 r4 sn4 | % 12
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 13
  r4 sn4 r4 sn4 | % 14
  sn4 r4 sn8 sn8 sn4 | % 15
  r8 sn8 r8 sn8 \acciaccatura sn8 sn8^\markup { \tiny "lR" } sn8^\markup { \tiny "L" } \acciaccatura sn8 sn8^\markup { \tiny "rL" } sn8^\markup { \tiny "R" } | % 16
  \break
  \mark \default r4 sn4 r4 sn4 | % 17
  r4 sn4 r4 sn4 | % 18
  sn4 r8 sn8 sn4 sn4 | % 19
  r4 sn4 sn8 sn8 sn8 sn8 | % 20
  r4 sn4 r4 sn4 | % 21
  r4 sn4 sn8 sn8 sn8 sn8 | % 22
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 23
  r4 sn4 sn2:32-> | % 24
  \break
  \mark \default sn4 r4 sn8 sn8 sn4 | % 25
  r4 sn4 r4 sn4 | % 26
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 27
  sn4 r4 sn8 sn8 sn4 | % 28
  sn4 r4 sn4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  r4 sn4 r4 sn4 | % 31
  sn4-> r4 r2 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd1 | % 9
  bd2 bd4 bd4 | % 10
  bd1 | % 11
  bd2. bd4 | % 12
  bd2 bd4 bd4 | % 13
  bd2. bd4 | % 14
  bd2 bd4 bd4 | % 15
  bd4 bd4 bd2 | % 16
  
  s1*4/4 | % 17
  bd2 bd4 bd4 | % 18
  bd2 bd2 | % 19
  bd2. bd4 | % 20
  bd2 bd2 | % 21
  bd1 | % 22
  bd2 bd2 | % 23
  bd2 bd2 | % 24
  
  bd2 bd2 | % 25
  bd2. bd4 | % 26
  bd2 bd2 | % 27
  bd1 | % 28
  bd4 bd4 bd2 | % 29
  bd1 | % 30
  bd4 bd4 bd2 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s4 s2.\mf
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 }
\score { \header { piece = "No. 96" number = "96" opus = "Snare: a bouncy, dancing pulse. This example features a smooth, closed (buzz) roll: press the sticks lightly and let the sound stay even from start to finish. Bass drum: the first beat of each group." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 12/8 \tempo "Jig tempo" 4. = 46 \mark \default sn8-> sn8 sn8 sn8-> sn8 sn8 r4. r4. | % 1
  sn4.-> sn8 sn8 sn8 r4. r4. | % 2
  sn8-> sn8 sn8 sn4.-> r4. r4. | % 3
  sn4.-> sn16 sn16 sn16 sn16 sn16 sn16 r4. r4. | % 4
  sn8-> sn8 sn8 sn8-> sn8 sn8 r4. r4. | % 5
  sn4.-> sn8 sn8 sn8 r4. r4. | % 6
  sn8-> sn8 sn8 sn4.-> r4. r4. | % 7
  sn4.-> sn16 sn16 sn16 sn16 sn16 sn16 r4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 8
  \break
  \mark \default r4. sn4. r4. r4. | % 9
  sn4. sn4. r4. r4. | % 10
  sn4. sn8 sn8 sn8 r4. r4. | % 11
  r4. sn8 sn8 sn8-> r4. r4. | % 12
  r4. sn4. r4. r4. | % 13
  sn4. sn4. r4. r4. | % 14
  sn4. sn8 sn8 sn8 r4. r4. | % 15
  r4. sn8 sn8 sn8-> r4. r4. | % 16
  \break
  \tempo "Più mosso" 4. = 49 \mark \default sn8-> sn8 sn8 sn8-> sn8 sn8 r4. r4. | % 17
  sn4.-> sn8 sn8 sn8 r4. r4. | % 18
  sn8-> sn8 sn8 sn4.-> r4. r4. | % 19
  sn4.-> sn16 sn16 sn16 sn16 sn16 sn16 r4. r4. | % 20
  sn8-> sn8 sn8 sn8-> sn8 sn8 r4. r4. | % 21
  sn4.-> sn8 sn8 sn8 r4. r4. | % 22
  sn8-> sn8 sn8 sn4.-> r4. r4. | % 23
  sn4.-> sn16 sn16 sn16 sn16 sn16 sn16 r4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 24
  \break
  \mark \default sn8-> sn8 sn8 sn8-> sn8 sn8 r4. r4. | % 25
  sn4.-> sn8 sn8 sn8 r4. r4. | % 26
  sn8-> sn8 sn8 sn4.-> r4. r4. | % 27
  sn4.-> sn16 sn16 sn16 sn16 sn16 sn16 r4. r4. | % 28
  sn8-> sn8 sn8 sn8-> sn8 sn8 r4. r4. | % 29
  sn4.-> sn8 sn8 sn8 r4. r4. | % 30
  sn8-> sn8 sn8 sn4.-> r4. r4. | % 31
  sn1.:32-> | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 12/8 bd4. bd4. r4. r4. | % 1
  bd4. bd4 bd8 r4. r4. | % 2
  bd4. bd4. r4. r4. | % 3
  bd4. bd8 bd8 r8 r4. r4. | % 4
  bd4. bd4. r4. r4. | % 5
  bd4. bd4 bd8 r4. r4. | % 6
  bd4. bd4. r4. r4. | % 7
  bd4. bd8 bd8 r8 r4. r4. | % 8
  
  bd4. r4. r4. r4. | % 9
  bd4. bd4. r4. r4. | % 10
  bd4. r4. r4. r4. | % 11
  bd4. bd8 bd8 r8 r4. r4. | % 12
  bd4. r4. r4. r4. | % 13
  bd4. bd4. r4. r4. | % 14
  bd4. r4. r4. r4. | % 15
  bd4. bd8 bd8 r8 r4. r4. | % 16
  
  bd4. bd4. r4. r4. | % 17
  bd4. bd4 bd8 r4. r4. | % 18
  bd4. bd4. r4. r4. | % 19
  bd4. bd8 bd8 r8 r4. r4. | % 20
  bd4. bd4. r4. r4. | % 21
  bd4. bd4 bd8 r4. r4. | % 22
  bd4. bd4. r4. r4. | % 23
  bd4. bd8 bd8 r8 r4. r4. | % 24
  
  bd4. bd4. r4. r4. | % 25
  bd4. bd4 bd8 r4. r4. | % 26
  bd4. bd4. r4. r4. | % 27
  bd4. bd8 bd8 r8 r4. r4. | % 28
  bd4. bd4. r4. r4. | % 29
  bd4. bd4 bd8 r4. r4. | % 30
  bd4. bd4. r4. r4. | % 31
  bd4. r4. r4. r4. | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1\mf s2
  s1 s2
  s1 s2
  s1 s2
  s1 s2
  s1 s2
  s1 s2
  s1 s2
  s1\mp s2
  s1 s2
  s1 s2
  s1 s2
  s1\< s2
  s1 s2
  s1 s2
  s1\! s2
  s1\f s2
  s1 s2
  s1 s2
  s1 s2
  s1\< s2
  s1 s2
  s1 s2
  s1\! s2
  s1\mf s2
  s1 s2
  s1 s2
  s1 s2
  s1\> s2
  s1 s2
  s1^\markup { \italic "rit." } s2
  s1\!\mp s2 } } >>
 } }

\bookpart {  \header { title = "No. 97" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 97" number = "97" opus = "Snare: a light, rolling pulse (swing the eighth notes). This example features a flam: a quiet grace note played from a low stick just before the main note, which comes from a high stick; the two sounds are almost together. Bass drum: feather the beats, very light." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Easy swing" 4 = 112 \mark \default r4 sn4 r4 sn4 | % 1
  r4 sn4 r4 sn4 | % 2
  r4 sn4 r4 sn4-> | % 3
  r4 sn4 \tuplet 3/2 { sn4^\markup { \tiny "R" } sn4^\markup { \tiny "L" } sn4->^\markup { \tiny "R" } } | % 4
  r4 sn4 r4 sn4 | % 5
  r4 sn4 r4 sn4 | % 6
  r4 sn4 r4 sn4-> | % 7
  r4 sn4 r4 \tuplet 3/2 { sn8^\markup { \tiny "R" } sn8^\markup { \tiny "L" } sn8->^\markup { \tiny "R" } } | % 8
  \break
  \mark \default r4 sn4 r4 sn4 | % 9
  r4 sn4 r4 sn4 | % 10
  r4 sn4 r4 sn4-> | % 11
  r4 sn4 r4 \tuplet 3/2 { sn8^\markup { \tiny "R" } sn8^\markup { \tiny "L" } sn8->^\markup { \tiny "R" } } | % 12
  r4 sn4 r4 sn4 | % 13
  r4 sn4 r4 sn4 | % 14
  r4 sn4 r4 sn4-> | % 15
  r4 sn4 \tuplet 3/2 { sn8^\markup { \tiny "R" } sn8^\markup { \tiny "L" } sn8^\markup { \tiny "R" } } sn4->^\markup { \tiny "L" } | % 16
  \break
  \mark \default r4 sn4 r4 sn4 | % 17
  r4 sn4 r4 sn4 | % 18
  r4 sn4 r4 sn4-> | % 19
  r4 sn4 \tuplet 3/2 { sn8^\markup { \tiny "R" } sn8^\markup { \tiny "L" } sn8^\markup { \tiny "R" } } sn4->^\markup { \tiny "L" } | % 20
  r4 sn4 r4 sn4 | % 21
  r4 sn4 r4 sn4 | % 22
  r4 sn4 r4 sn4-> | % 23
  r4 sn4 \tuplet 3/2 { sn4^\markup { \tiny "R" } sn4^\markup { \tiny "L" } sn4->^\markup { \tiny "R" } } | % 24
  \break
  \mark \default r4 sn4 r4 sn4 | % 25
  r4 sn4 r4 sn4 | % 26
  r4 sn4 r4 sn4-> | % 27
  r4 sn4 \tuplet 3/2 { sn4^\markup { \tiny "R" } sn4^\markup { \tiny "L" } sn4->^\markup { \tiny "R" } } | % 28
  r4 sn4 r4 sn4 | % 29
  r4 sn4 r4 sn4 | % 30
  r4 sn4 r4 sn4-> | % 31
  \acciaccatura sn8 sn4-> r4 r2 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 bd4 bd4 bd4 bd4 | % 1
  bd4 bd4 bd4 bd4 | % 2
  bd4 bd4 bd4 bd4 | % 3
  bd4 bd4 bd4 bd4 | % 4
  bd4 bd4 bd4 bd4 | % 5
  bd4 bd4 bd4 bd4 | % 6
  bd4 bd4 bd4 bd4 | % 7
  bd4 bd4 bd4 bd4 | % 8
  
  bd4 bd4 bd4 bd4 | % 9
  bd4 bd4 bd4 bd4 | % 10
  bd4 bd4 bd4 bd4 | % 11
  bd4 bd4 bd4 bd4 | % 12
  bd4 bd4 bd4 bd4 | % 13
  bd4 bd4 bd4 bd4 | % 14
  bd4 bd4 bd4 bd4 | % 15
  bd4 bd4 bd4 bd4 | % 16
  
  bd4 bd4 bd4 bd4 | % 17
  bd4 bd4 bd4 bd4 | % 18
  bd4 bd4 bd4 bd4 | % 19
  bd4 bd4 bd4 bd4 | % 20
  bd4 bd4 bd4 bd4 | % 21
  bd4 bd4 bd4 bd4 | % 22
  bd4 bd4 bd4 bd4 | % 23
  bd4 bd4 bd4 bd4 | % 24
  
  bd4 bd4 bd4 bd4 | % 25
  bd4 bd4 bd4 bd4 | % 26
  bd4 bd4 bd4 bd4 | % 27
  bd4 bd4 bd4 bd4 | % 28
  bd4 bd4 bd4 bd4 | % 29
  bd4 bd4 bd4 bd4 | % 30
  bd4 bd4 bd4 bd4 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1\mf
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\mf
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 }
\score { \header { piece = "No. 98" number = "98" opus = "Snare: quiet, long strokes under the melody. Keep the strokes even, the accents clear and the entrances clean. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 3,2 5/4 \tempo "Moderato" 4 = 66 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default r4 sn4 r2 r4 | % 9
  sn4 sn4 r2 r4 | % 10
  sn4 r4 r2 r4 | % 11
  r4 sn8 sn8-> r2 r4 | % 12
  r4 sn4 r2 r4 | % 13
  sn4 sn4 r2 r4 | % 14
  sn4 r4 r2 r4 | % 15
  r4 sn8 sn8-> r2 r4 | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default r4 sn4 r2 r4 | % 17
  sn4 sn4 r2 r4 | % 18
  sn4 r4 r2 r4 | % 19
  r4 sn8 sn8-> r2 r4 | % 20
  r4 sn4 r2 r4 | % 21
  sn4 sn4 r2 r4 | % 22
  sn4 r4 r2 r4 | % 23
  r4 sn8 sn8-> r2 r4 | % 24
  \break
  \mark \default r4 sn4 r2 r4 | % 25
  sn4 sn4 r2 r4 | % 26
  sn4 r4 r2 r4 | % 27
  r4 sn8 sn8-> r2 r4 | % 28
  r4 sn4 r2 r4 | % 29
  sn4 sn4 r2 r4 | % 30
  sn4 r4 r2 r4 | % 31
  sn4-> r4 r2 r4 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 3,2 5/4 s1*5/4 | % 1
  s1*5/4 | % 2
  s1*5/4 | % 3
  s1*5/4 | % 4
  s1*5/4 | % 5
  s1*5/4 | % 6
  s1*5/4 | % 7
  s1*5/4 | % 8
  
  bd2 r2 r4 | % 9
  bd2 r2 r4 | % 10
  bd4 bd4 r2 r4 | % 11
  bd2 r2 r4 | % 12
  bd2 r2 r4 | % 13
  bd2 r2 r4 | % 14
  bd4 bd4 r2 r4 | % 15
  bd2 r2 r4 | % 16
  
  s1*5/4 | % 17
  bd2 r2 r4 | % 18
  bd4 bd4 r2 r4 | % 19
  bd2 r2 r4 | % 20
  bd2 r2 r4 | % 21
  bd2 r2 r4 | % 22
  bd4 bd4 r2 r4 | % 23
  bd2 r2 r4 | % 24
  
  bd2 r2 r4 | % 25
  bd2 r2 r4 | % 26
  bd4 bd4 r2 r4 | % 27
  bd2 r2 r4 | % 28
  bd2 r2 r4 | % 29
  bd2 r2 r4 | % 30
  bd4 bd4 r2 r4 | % 31
  bd2 r2 r4 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1 s4
  s1 s4
  s1 s4
  s1 s4
  s1 s4
  s1 s4
  s1 s4
  s1 s4
  s1\mp s4
  s1 s4
  s1 s4
  s1 s4
  s1\< s4
  s1 s4
  s1 s4
  s1\! s4
  s4 s1\mf
  s1 s4
  s1 s4
  s1 s4
  s1\< s4
  s1 s4
  s1 s4
  s1\! s4
  s1\f s4
  s1 s4
  s1 s4
  s1 s4
  s1\> s4
  s1 s4
  s1^\markup { \italic "rit." } s4
  s1\!\mp s4 } } >>
 } }

\bookpart {  \header { title = "No. 99" instrument = \markup { Snare Drum & Bass Drum — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 99" number = "99" opus = "Snare: quiet, long strokes under the melody. This example features a 5-stroke roll: two double strokes and an accented final note, written as four sixteenths and an accent. It also uses a smooth, closed (buzz) roll and a 9-stroke roll. Bass drum: support the bass line and match its note lengths." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Moderato" 4 = 82 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  r2 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 8
  \break
  \mark \default sn4 r4 sn8 sn8 sn4 | % 9
  r4 sn4 sn8 sn8 sn8 sn8 | % 10
  sn4 r4 sn4 sn4 | % 11
  sn4 r4 sn8 sn8 sn4 | % 12
  sn4 r8 sn8 sn4 sn4 | % 13
  sn4 r4 sn4 sn4 | % 14
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 15
  sn4 r8 sn8 sn2:32-> | % 16
  \break
  \mark \default r4 sn4 r4 sn4 | % 17
  sn4 r4 sn8 sn8 sn4 | % 18
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 19
  sn4 r4 sn4 sn4 | % 20
  sn4 r4 sn8 sn8 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 r4 sn4 sn4 | % 23
  sn4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 24
  \break
  \mark \default r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 25
  sn4 r4 sn4 sn4 | % 26
  sn4 sn4 sn4 sn4 | % 27
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 28
  sn4 sn4 sn4 sn4 | % 29
  r4 sn4 r4 sn4 | % 30
  r4 sn4 sn8 sn8 sn8 sn8 | % 31
  sn1:32-> | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2. bd4 | % 9
  bd2 bd4 bd4 | % 10
  bd2. bd4 | % 11
  bd2 bd2 | % 12
  bd2 bd2 | % 13
  bd2. bd4 | % 14
  bd2 bd2 | % 15
  bd1 | % 16
  
  s1*4/4 | % 17
  bd2 bd4 bd4 | % 18
  bd1 | % 19
  bd2 bd2 | % 20
  bd2 bd2 | % 21
  bd2 bd2 | % 22
  bd2 bd2 | % 23
  bd2. bd4 | % 24
  
  bd4 bd4 bd2 | % 25
  bd2. bd4 | % 26
  bd4 bd4 bd2 | % 27
  bd2 bd2 | % 28
  bd1 | % 29
  bd2 bd4 bd4 | % 30
  bd1 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s4 s2.\mf
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\f
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 }
\score { \header { piece = "No. 100" number = "100" opus = "Snare: a steady two-step pulse. This example features a 5-stroke roll: two double strokes and an accented final note, written as four sixteenths and an accent. It also uses flam taps and a 9-stroke roll. Bass drum: two short, firm steps per bar with the tuba." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) instrumentName = \markup \center-column { "S.D." "B.D." } } << \new DrumVoice { \voiceOne \override Slur.direction = #DOWN \override Slur.height-limit = #0.45 \override Rest.staff-position = #3 \override MultiMeasureRest.staff-position = #2 \override DynamicLineSpanner.direction = #DOWN \drummode { \compressMMRests { \time 4/4 \tempo "Allegro maestoso" 2 = 50 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  r2 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 8
  \break
  \mark \default sn4 sn4 sn4 sn4 | % 9
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 10
  sn4 r4 sn4 sn4 | % 11
  sn4 sn4 sn4 sn4 | % 12
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 13
  sn4 r4 sn4 sn4 | % 14
  sn4 r8 sn8 sn4 sn4 | % 15
  r8 sn8 r8 sn8 \acciaccatura sn8 sn8^\markup { \tiny "lR" } sn8^\markup { \tiny "L" } \acciaccatura sn8 sn8^\markup { \tiny "rL" } sn8^\markup { \tiny "R" } | % 16
  \break
  \tempo "Più mosso" 2 = 54 \mark \default r4 sn4 r4 sn4 | % 17
  sn4 r4 sn8 sn8 sn4 | % 18
  sn4 r8 sn8 sn4 sn4 | % 19
  sn4 sn4 sn4 sn4 | % 20
  sn4 r4 sn4 sn4 | % 21
  r8 sn8 r8 sn8 r8 sn8 r8 sn8 | % 22
  r4 sn4 sn8 sn8 sn8 sn8 | % 23
  r4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 24
  \break
  \mark \default sn4-> sn4 sn4-> sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn8-> sn8 sn8 sn8 sn8-> sn8 sn8 sn8 | % 27
  sn4 sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "L" } sn16^\markup { \tiny "R" } sn16^\markup { \tiny "R" } sn4->^\markup { \tiny "L" } | % 28
  sn8-> sn8 sn8 sn8 sn8-> sn8 sn8 sn8 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4-> r4 sn4 sn4 | % 31
  \acciaccatura sn8 sn4-> r4 r2 | % 32
 \bar "|." } } } \new DrumVoice { \voiceTwo \override Rest.staff-position = #-5.2 \override MultiMeasureRest.staff-position = #-3 \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd2 bd4 bd4 | % 10
  bd2 bd2 | % 11
  bd1 | % 12
  bd2. bd4 | % 13
  bd2 bd2 | % 14
  bd2. bd4 | % 15
  bd2 bd4 bd4 | % 16
  
  s1*4/4 | % 17
  bd2. bd4 | % 18
  bd1 | % 19
  bd2 bd4 bd4 | % 20
  bd2 bd2 | % 21
  bd1 | % 22
  bd2 bd2 | % 23
  bd2. bd4 | % 24
  
  bd2 bd2 | % 25
  bd2. bd4 | % 26
  bd1 | % 27
  bd4 bd4 bd2 | % 28
  bd2 bd2 | % 29
  bd2 bd2 | % 30
  bd2 bd2 | % 31
  bd1 | % 32
 \bar "|." } } \new DrumVoice { \dynamicDown \drummode { s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1
  s1\mp
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s4 s2.\f
  s1
  s1
  s1
  s1\<
  s1
  s1
  s1\!
  s1\ff
  s1
  s1
  s1
  s1\>
  s1
  s1^\markup { \italic "rit." }
  s1\!\mp } } >>
 } }

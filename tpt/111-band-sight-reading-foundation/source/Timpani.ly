\version "2.24.3"
#(set-global-staff-size 14.5)

\paper { paper-width = 8.5\in paper-height = 11\in left-margin = 0.55\in right-margin = 0.55\in top-margin = 0.45\in bottom-margin = 0.5\in
  indent = 0 ragged-right = ##f ragged-bottom = ##t ragged-last-bottom = ##t page-breaking = #ly:minimal-breaking
  system-system-spacing = #'((basic-distance . 16) (minimum-distance . 11) (padding . 3) (stretchability . 3))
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
    \override BarNumber.font-size = #-3 \override BarNumber.padding = #1.4 \override RehearsalMark.stencil = #(make-stencil-boxer 0.1 0.8 ly:text-interface::print)
    \override RehearsalMark.font-size = #1 \override MultiMeasureRest.expand-limit = #2 \override MetronomeMark.padding = #1.8 \override MetronomeMark.outside-staff-padding = #1.2
    \override RehearsalMark.padding = #2.0 \override RehearsalMark.outside-staff-padding = #1.4 \override TextScript.padding = #1.4 \override TextScript.outside-staff-padding = #1.0
    \override Script.padding = #0.9
    \override StaffGrouper.staff-staff-spacing.basic-distance = #7 \override StaffGrouper.staff-staff-spacing.minimum-distance = #5 \override StaffGrouper.staff-staff-spacing.padding = #0.5 }
  \context { \Voice \override DynamicLineSpanner.staff-padding = #3.2 \override DynamicLineSpanner.outside-staff-padding = #1.0 }
  \context { \Staff \override TimeSignature.break-align-anchor-alignment = #CENTER } }

\header { tagline = ##f }

\bookpart {  \header { title = "No. 1" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Andante" 4 = 66 \mark \default bes,1--\p | % 1
  R1*4/4 | % 2
  bes,1-- | % 3
  R1*4/4 | % 4
  bes,1-- | % 5
  R1*4/4 | % 6
  f,1-- | % 7
  bes,1-- | % 8
  \break
  \mark \default f,1--\mp | % 9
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
  bes,1--\< | % 21
  R1*4/4 | % 22
  bes,1-- | % 23
  f,1--\! | % 24
  \break
  \mark \default bes,1--\mf | % 25
  R1*4/4 | % 26
  bes,1-- | % 27
  R1*4/4 | % 28
  bes,1--\> | % 29
  R1*4/4 | % 30
  f,1--^\markup { \italic "rit." } | % 31
  bes,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 2" opus = "Play the ground bass with the tuba and basses: tonic and dominant, even and warm. You are part of the foundation." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Adagio" 4 = 58 \mark \default ees1--\p | % 1
  R1*4/4 | % 2
  ees1-- | % 3
  R1*4/4 | % 4
  ees1-- | % 5
  R1*4/4 | % 6
  ees1-- | % 7
  bes,1-- | % 8
  \break
  \mark \default ees1--\mp | % 9
  R1*4/4 | % 10
  ees1-- | % 11
  R1*4/4 | % 12
  ees1--\< | % 13
  R1*4/4 | % 14
  ees1-- | % 15
  bes,1--\! | % 16
  \break
  \mark \default ees1--\mf | % 17
  R1*4/4 | % 18
  ees1-- | % 19
  R1*4/4 | % 20
  ees1--\< | % 21
  R1*4/4 | % 22
  ees1-- | % 23
  bes,1--\! | % 24
  \break
  \mark \default ees1--\f | % 25
  R1*4/4 | % 26
  ees1-- | % 27
  R1*4/4 | % 28
  ees1--\> | % 29
  R1*4/4 | % 30
  bes,1--^\markup { \italic "rit." } | % 31
  ees1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 3" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 3" opus = "Support the bass line with tonic and dominant notes on the strong beats; keep the sound clear so the tune entries are heard." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Moderato" 4 = 84 \mark \default f,1--\mp | % 1
  R1*4/4 | % 2
  f,1-- | % 3
  R1*4/4 | % 4
  f,1-- | % 5
  R1*4/4 | % 6
  f,1-- | % 7
  c1-- | % 8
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
  \mark \default f,1--\mf | % 17
  R1*4/4 | % 18
  f,1-- | % 19
  R1*4/4 | % 20
  f,1--\< | % 21
  R1*4/4 | % 22
  f,1-- | % 23
  c1--\! | % 24
  \break
  \mark \default f,1--\f | % 25
  R1*4/4 | % 26
  f,1-- | % 27
  R1*4/4 | % 28
  f,1--\> | % 29
  R1*4/4 | % 30
  c1--^\markup { \italic "rit." } | % 31
  f,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 4" opus = "Short, dry strokes on the beat, tonic or dominant, doubling the bass line. Damp each note so it does not blur." } \new Staff { \clef bass \compressMMRests { \time 2/2 \tempo "March" 2 = 54 \mark \default bes,2-.\mf bes,2-. | % 1
  bes,2.-. bes,4-. | % 2
  f,2-. f,2-. | % 3
  f,2-. f,2-. | % 4
  bes,2-. bes,2-. | % 5
  bes,2.-. bes,4-. | % 6
  f,2-. f,2-. | % 7
  bes,2-. bes,2-. | % 8
  \break
  \mark \default bes,2-.\f bes,2-. | % 9
  bes,2.-. bes,4-. | % 10
  f,2-. f,2-. | % 11
  f,2-. f,2-. | % 12
  bes,2-.\< bes,2-. | % 13
  bes,2.-. bes,4-. | % 14
  bes,2-. bes,2-. | % 15
  f,2-.\! f,2-. | % 16
  \break
  \mark \default bes,2-. bes,2-. | % 17
  bes,2.-. bes,4-. | % 18
  f,2-. f,2-. | % 19
  f,2-. f,2-. | % 20
  bes,2-.\< bes,2-. | % 21
  bes,2.-. bes,4-. | % 22
  bes,2-. bes,2-. | % 23
  f,2-.\! f,2-. | % 24
  \break
  \mark \default bes,2-.\ff bes,2-. | % 25
  bes,2.-. bes,4-. | % 26
  bes,2-. bes,2-. | % 27
  bes,2-. bes,2-. | % 28
  bes,2-.\> bes,2-. | % 29
  bes,2.-. bes,4-. | % 30
  f,2-.^\markup { \italic "rit." } f,2-. | % 31
  bes,2-.\!\mp bes,2-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 5" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 5" opus = "Play the ground bass with the tuba and basses: tonic and dominant, even and warm. You are part of the foundation." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Andante" 4 = 76 \mark \default f,1--\p | % 1
  R1*4/4 | % 2
  f,1-- | % 3
  R1*4/4 | % 4
  f,1-- | % 5
  R1*4/4 | % 6
  f,1-- | % 7
  c1-- | % 8
  \break
  \mark \default f,1--\mp | % 9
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
  f,1--\< | % 21
  R1*4/4 | % 22
  f,1-- | % 23
  c1--\! | % 24
  \break
  \mark \default f,1--\mf | % 25
  R1*4/4 | % 26
  f,1-- | % 27
  R1*4/4 | % 28
  f,1--\> | % 29
  R1*4/4 | % 30
  c1--^\markup { \italic "rit." } | % 31
  f,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 6" opus = "Light, short strokes locked with the bass line; the off-beats belong to the others." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Allegretto" 4 = 104 \mark \default ees1--\mf | % 1
  R1*4/4 | % 2
  ees1-- | % 3
  R1*4/4 | % 4
  ees1-- | % 5
  R1*4/4 | % 6
  bes,1-- | % 7
  ees1-- | % 8
  \break
  \mark \default ees1--\mp | % 9
  R1*4/4 | % 10
  ees1-- | % 11
  R1*4/4 | % 12
  bes,1--\< | % 13
  R1*4/4 | % 14
  ees1-- | % 15
  bes,1--\! | % 16
  \break
  \mark \default ees1--\mf | % 17
  R1*4/4 | % 18
  bes,1-- | % 19
  R1*4/4 | % 20
  ees1--\< | % 21
  R1*4/4 | % 22
  ees1-- | % 23
  bes,1--\! | % 24
  \break
  \mark \default ees1--\f | % 25
  R1*4/4 | % 26
  ees1-- | % 27
  R1*4/4 | % 28
  ees1--\> | % 29
  R1*4/4 | % 30
  bes,1--^\markup { \italic "rit." } | % 31
  ees1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 7" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 7" opus = "Long, soft, warm notes on the tonic or dominant, like a heartbeat; let them ring." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Lento" 4 = 54 \mark \default f,1--\pp | % 1
  R1*4/4 | % 2
  f,1-- | % 3
  R1*4/4 | % 4
  f,1-- | % 5
  R1*4/4 | % 6
  c1-- | % 7
  f,1-- | % 8
  \break
  \mark \default f,1--\p | % 9
  R1*4/4 | % 10
  f,1-- | % 11
  R1*4/4 | % 12
  f,1--\< | % 13
  R1*4/4 | % 14
  f,1-- | % 15
  c1--\! | % 16
  \break
  \mark \default f,1--\mp | % 17
  R1*4/4 | % 18
  f,1-- | % 19
  R1*4/4 | % 20
  f,1--\< | % 21
  R1*4/4 | % 22
  f,1-- | % 23
  c1--\! | % 24
  \break
  \mark \default f,1--\p | % 25
  R1*4/4 | % 26
  f,1-- | % 27
  R1*4/4 | % 28
  f,1--\> | % 29
  R1*4/4 | % 30
  c1--^\markup { \italic "rit." } | % 31
  f,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 8" opus = "Strong strokes on the first note of each bar and a rolled-sounding build into the finish, tonic or dominant. Play with the brass." } \new Staff { \clef bass \compressMMRests { \time 2/2 \tempo "Maestoso" 2 = 50 \mark \default ees1--\f | % 1
  R1*2/2 | % 2
  ees1-- | % 3
  R1*2/2 | % 4
  ees1-- | % 5
  R1*2/2 | % 6
  bes,1-- | % 7
  ees1-- | % 8
  \break
  \mark \default ees1--\mp | % 9
  R1*2/2 | % 10
  bes,1-- | % 11
  R1*2/2 | % 12
  ees1--\< | % 13
  R1*2/2 | % 14
  ees1-- | % 15
  bes,1--\! | % 16
  \break
  \mark \default ees1--\f | % 17
  R1*2/2 | % 18
  bes,1-- | % 19
  R1*2/2 | % 20
  ees1--\< | % 21
  R1*2/2 | % 22
  ees1-- | % 23
  bes,1--\! | % 24
  \break
  \mark \default ees2-.\ff ees2-. | % 25
  ees2.-. ees4-. | % 26
  ees2-. ees2-. | % 27
  ees2-. ees2-. | % 28
  ees2-.\> ees2-. | % 29
  ees2.-. ees4-. | % 30
  bes,2-.^\markup { \italic "rit." } bes,2-. | % 31
  ees2-.\!\mp ees2-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 9" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 9" opus = "Support the bass line with tonic and dominant notes on the strong beats; keep the sound clear so the tune entries are heard." } \new Staff { \clef bass \compressMMRests { \time 2/2 \tempo "Allegro" 2 = 58 \mark \default bes,1--\mf | % 1
  R1*2/2 | % 2
  bes,1-- | % 3
  R1*2/2 | % 4
  bes,1-- | % 5
  R1*2/2 | % 6
  bes,1-- | % 7
  f,1-- | % 8
  \break
  \mark \default bes,1-- | % 9
  R1*2/2 | % 10
  bes,1-- | % 11
  R1*2/2 | % 12
  bes,1--\< | % 13
  R1*2/2 | % 14
  bes,1-- | % 15
  f,1--\! | % 16
  \break
  \mark \default bes,1--\f | % 17
  R1*2/2 | % 18
  bes,1-- | % 19
  R1*2/2 | % 20
  bes,1--\< | % 21
  R1*2/2 | % 22
  bes,1-- | % 23
  f,1--\! | % 24
  \break
  \mark \default bes,1--\ff | % 25
  R1*2/2 | % 26
  bes,1-- | % 27
  R1*2/2 | % 28
  bes,1--\> | % 29
  R1*2/2 | % 30
  f,1--^\markup { \italic "rit." } | % 31
  bes,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 10" opus = "Support the bass line and add weight to every phrase; the last phrase is the loudest. Tonic and dominant only." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Moderato" 4 = 92 \mark \default f,1--\mf | % 1
  R1*4/4 | % 2
  c1-- | % 3
  R1*4/4 | % 4
  f,1-- | % 5
  R1*4/4 | % 6
  c1-- | % 7
  f,1-- | % 8
  \break
  \mark \default f,1--\mp | % 9
  R1*4/4 | % 10
  c1-- | % 11
  R1*4/4 | % 12
  f,1--\< | % 13
  R1*4/4 | % 14
  f,1-- | % 15
  c1--\! | % 16
  \break
  \mark \default f,2-.\f f,2-. | % 17
  f,2.-. f,4-. | % 18
  f,2-. f,2-. | % 19
  c2-. c2-. | % 20
  f,2-.\< f,2-. | % 21
  f,2.-. f,4-. | % 22
  f,2-. f,2-. | % 23
  c2-.\! c2-. | % 24
  \break
  \mark \default f,1--\ff | % 25
  R1*4/4 | % 26
  c1-- | % 27
  R1*4/4 | % 28
  f,1--\> | % 29
  R1*4/4 | % 30
  c1--^\markup { \italic "rit." } | % 31
  f,1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 11" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 11" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Moderato" 4 = 64 \mark \default c1--\p | % 1
  R1*4/4 | % 2
  c1-- | % 3
  R1*4/4 | % 4
  g,1-- | % 5
  R1*4/4 | % 6
  g,1-- | % 7
  c1-- | % 8
  \break
  \mark \default c1--\mp | % 9
  R1*4/4 | % 10
  c1-- | % 11
  R1*4/4 | % 12
  g,1--\< | % 13
  R1*4/4 | % 14
  c1-- | % 15
  g,1--\! | % 16
  \break
  \mark \default g,1--\f | % 17
  R1*4/4 | % 18
  g,1-- | % 19
  R1*4/4 | % 20
  c1--\< | % 21
  R1*4/4 | % 22
  c1-- | % 23
  g,1--\! | % 24
  \break
  \mark \default c1--\mf | % 25
  R1*4/4 | % 26
  c1-- | % 27
  R1*4/4 | % 28
  c1--\> | % 29
  R1*4/4 | % 30
  g,1--^\markup { \italic "rit." } | % 31
  c1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 12" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 3/4 \tempo "Waltz" 4 = 116 \mark \default ees4-.\mp r4 r4 | % 1
  ees4-. r4 r4 | % 2
  ees4-. r4 ees4-. | % 3
  ees4-. r4 r4 | % 4
  ees4-. r4 r4 | % 5
  ees4-. r4 r4 | % 6
  bes,4-. r4 bes,4-. | % 7
  ees4-. r4 r4 | % 8
  \break
  \mark \default ees4-.\mf r4 r4 | % 9
  ees4-. r4 r4 | % 10
  bes,4-. r4 bes,4-. | % 11
  ees4-. r4 r4 | % 12
  ees4-.\< r4 r4 | % 13
  ees4-. r4 r4 | % 14
  ees4-. r4 ees4-. | % 15
  bes,4-.\! r4 r4 | % 16
  \break
  \mark \default ees4-.\f r4 r4 | % 17
  bes,4-. r4 r4 | % 18
  ees4-. r4 ees4-. | % 19
  ees4-. r4 r4 | % 20
  bes,4-.\< r4 r4 | % 21
  ees4-. r4 r4 | % 22
  ees4-. r4 ees4-. | % 23
  bes,4-.\! r4 r4 | % 24
  \break
  \mark \default bes,2.--\mf | % 25
  R1*3/4 | % 26
  ees2.-- | % 27
  R1*3/4 | % 28
  ees2.--\> | % 29
  R1*3/4 | % 30
  bes,2.--^\markup { \italic "rit." } | % 31
  ees2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 13" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 13" opus = "Play the ground bass with the tuba and basses: tonic and dominant, even and warm. You are part of the foundation." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Andante" 4 = 74 \mark \default c1--\p | % 1
  R1*4/4 | % 2
  c1-- | % 3
  R1*4/4 | % 4
  c1-- | % 5
  R1*4/4 | % 6
  c1-- | % 7
  g,1-- | % 8
  \break
  \mark \default c1--\mp | % 9
  R1*4/4 | % 10
  c1-- | % 11
  R1*4/4 | % 12
  c1--\< | % 13
  R1*4/4 | % 14
  c1-- | % 15
  g,1--\! | % 16
  \break
  \mark \default c1--\mf | % 17
  R1*4/4 | % 18
  c1-- | % 19
  R1*4/4 | % 20
  c1--\< | % 21
  R1*4/4 | % 22
  c1-- | % 23
  g,1--\! | % 24
  \break
  \mark \default c1--\f | % 25
  R1*4/4 | % 26
  c1-- | % 27
  R1*4/4 | % 28
  c1--\> | % 29
  R1*4/4 | % 30
  g,1--^\markup { \italic "rit." } | % 31
  c1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 14" opus = "Light, short strokes locked with the bass line; the off-beats belong to the others." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Vivace" 4 = 108 \mark \default ees1--\mf | % 1
  R1*4/4 | % 2
  ees1-- | % 3
  R1*4/4 | % 4
  ees1-- | % 5
  R1*4/4 | % 6
  bes,1-- | % 7
  ees1-- | % 8
  \break
  \mark \default ees1--\mp | % 9
  R1*4/4 | % 10
  ees1-- | % 11
  R1*4/4 | % 12
  ees1--\< | % 13
  R1*4/4 | % 14
  ees1-- | % 15
  bes,1--\! | % 16
  \break
  \mark \default ees1--\mf | % 17
  R1*4/4 | % 18
  ees1-- | % 19
  R1*4/4 | % 20
  ees1--\< | % 21
  R1*4/4 | % 22
  ees1-- | % 23
  bes,1--\! | % 24
  \break
  \mark \default ees1--\f | % 25
  R1*4/4 | % 26
  ees1-- | % 27
  R1*4/4 | % 28
  ees1--\> | % 29
  R1*4/4 | % 30
  bes,1--^\markup { \italic "rit." } | % 31
  ees1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 15" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 15" opus = "Support the bass line with tonic and dominant notes on the strong beats; keep the sound clear so the tune entries are heard." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Moderato" 4 = 82 \mark \default c1--\mp | % 1
  R1*4/4 | % 2
  c1-- | % 3
  R1*4/4 | % 4
  c1-- | % 5
  R1*4/4 | % 6
  c1-- | % 7
  g,1-- | % 8
  \break
  \mark \default c1-- | % 9
  R1*4/4 | % 10
  c1-- | % 11
  R1*4/4 | % 12
  c1--\< | % 13
  R1*4/4 | % 14
  c1-- | % 15
  g,1--\! | % 16
  \break
  \mark \default c1--\mf | % 17
  R1*4/4 | % 18
  c1-- | % 19
  R1*4/4 | % 20
  c1--\< | % 21
  R1*4/4 | % 22
  c1-- | % 23
  g,1--\! | % 24
  \break
  \mark \default c1--\f | % 25
  R1*4/4 | % 26
  c1-- | % 27
  R1*4/4 | % 28
  c1--\> | % 29
  R1*4/4 | % 30
  g,1--^\markup { \italic "rit." } | % 31
  c1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 16" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Andante" 4 = 92 \mark \default ees1--\mf | % 1
  R1*4/4 | % 2
  ees1-- | % 3
  R1*4/4 | % 4
  ees1-- | % 5
  R1*4/4 | % 6
  bes,1-- | % 7
  ees1-- | % 8
  \break
  \mark \default ees1--\mp | % 9
  R1*4/4 | % 10
  ees1-- | % 11
  R1*4/4 | % 12
  ees1--\< | % 13
  R1*4/4 | % 14
  ees1-- | % 15
  bes,1--\! | % 16
  \break
  \mark \default ees1--\mf | % 17
  R1*4/4 | % 18
  bes,1-- | % 19
  R1*4/4 | % 20
  bes,1--\< | % 21
  R1*4/4 | % 22
  ees1-- | % 23
  bes,1--\! | % 24
  \break
  \mark \default ees1--\f | % 25
  R1*4/4 | % 26
  ees1-- | % 27
  R1*4/4 | % 28
  ees1--\> | % 29
  R1*4/4 | % 30
  bes,1--^\markup { \italic "rit." } | % 31
  ees1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 17" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 17" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Moderato" 4 = 66 \mark \default c1--\p | % 1
  R1*4/4 | % 2
  c1-- | % 3
  R1*4/4 | % 4
  c1-- | % 5
  R1*4/4 | % 6
  g,1-- | % 7
  c1-- | % 8
  \break
  \mark \default c1--\mp | % 9
  R1*4/4 | % 10
  g,1-- | % 11
  R1*4/4 | % 12
  c1--\< | % 13
  R1*4/4 | % 14
  c1-- | % 15
  g,1--\! | % 16
  \break
  \mark \default c1--\f | % 17
  R1*4/4 | % 18
  g,1-- | % 19
  R1*4/4 | % 20
  c1--\< | % 21
  R1*4/4 | % 22
  c1-- | % 23
  g,1--\! | % 24
  \break
  \mark \default c1--\mf | % 25
  R1*4/4 | % 26
  c1-- | % 27
  R1*4/4 | % 28
  c1--\> | % 29
  R1*4/4 | % 30
  g,1--^\markup { \italic "rit." } | % 31
  c1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 18" opus = "Play the ground bass with the tuba and basses: tonic and dominant, even and warm. You are part of the foundation." } \new Staff { \clef bass \compressMMRests { \time 3/4 \tempo "Adagio" 4 = 64 \mark \default ees2.--\p | % 1
  R1*3/4 | % 2
  ees2.-- | % 3
  R1*3/4 | % 4
  ees2.-- | % 5
  R1*3/4 | % 6
  ees2.-- | % 7
  bes,2.-- | % 8
  \break
  \mark \default ees2.--\mp | % 9
  R1*3/4 | % 10
  ees2.-- | % 11
  R1*3/4 | % 12
  ees2.--\< | % 13
  R1*3/4 | % 14
  ees2.-- | % 15
  bes,2.--\! | % 16
  \break
  \mark \default ees2.--\mf | % 17
  R1*3/4 | % 18
  ees2.-- | % 19
  R1*3/4 | % 20
  ees2.--\< | % 21
  R1*3/4 | % 22
  ees2.-- | % 23
  bes,2.--\! | % 24
  \break
  \mark \default ees2.--\f | % 25
  R1*3/4 | % 26
  ees2.-- | % 27
  R1*3/4 | % 28
  ees2.--\> | % 29
  R1*3/4 | % 30
  bes,2.--^\markup { \italic "rit." } | % 31
  ees2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 19" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 19" opus = "Support the bass line with tonic and dominant notes on the strong beats; keep the sound clear so the tune entries are heard." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Allegro" 4 = 80 \mark \default c1--\mp | % 1
  R1*4/4 | % 2
  c1-- | % 3
  R1*4/4 | % 4
  c1-- | % 5
  R1*4/4 | % 6
  c1-- | % 7
  g,1-- | % 8
  \break
  \mark \default c1-- | % 9
  R1*4/4 | % 10
  c1-- | % 11
  R1*4/4 | % 12
  c1--\< | % 13
  R1*4/4 | % 14
  c1-- | % 15
  g,1--\! | % 16
  \break
  \mark \default c1--\mf | % 17
  R1*4/4 | % 18
  c1-- | % 19
  R1*4/4 | % 20
  c1--\< | % 21
  R1*4/4 | % 22
  c1-- | % 23
  g,1--\! | % 24
  \break
  \mark \default c1--\f | % 25
  R1*4/4 | % 26
  c1-- | % 27
  R1*4/4 | % 28
  c1--\> | % 29
  R1*4/4 | % 30
  g,1--^\markup { \italic "rit." } | % 31
  c1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 20" opus = "Light, short strokes locked with the bass line; the off-beats belong to the others." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Vivace" 4 = 98 \mark \default ees1--\mf | % 1
  R1*4/4 | % 2
  ees1-- | % 3
  R1*4/4 | % 4
  ees1-- | % 5
  R1*4/4 | % 6
  bes,1-- | % 7
  ees1-- | % 8
  \break
  \mark \default ees1--\mp | % 9
  R1*4/4 | % 10
  bes,1-- | % 11
  R1*4/4 | % 12
  ees1--\< | % 13
  R1*4/4 | % 14
  ees1-- | % 15
  bes,1--\! | % 16
  \break
  \mark \default ees1--\mf | % 17
  R1*4/4 | % 18
  ees1-- | % 19
  R1*4/4 | % 20
  bes,1--\< | % 21
  R1*4/4 | % 22
  ees1-- | % 23
  bes,1--\! | % 24
  \break
  \mark \default ees1--\f | % 25
  R1*4/4 | % 26
  ees1-- | % 27
  R1*4/4 | % 28
  ees1--\> | % 29
  R1*4/4 | % 30
  bes,1--^\markup { \italic "rit." } | % 31
  ees1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 21" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 21" opus = "Light, short strokes locked with the bass line; the off-beats belong to the others." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Allegretto" 4 = 108 \mark \default c1--\mf | % 1
  R1*4/4 | % 2
  c1-- | % 3
  R1*4/4 | % 4
  c1-- | % 5
  R1*4/4 | % 6
  g,1-- | % 7
  c1-- | % 8
  \break
  \mark \default g,1--\mp | % 9
  R1*4/4 | % 10
  c1-- | % 11
  R1*4/4 | % 12
  g,1--\< | % 13
  R1*4/4 | % 14
  c1-- | % 15
  g,1--\! | % 16
  \break
  \mark \default c1--\mf | % 17
  R1*4/4 | % 18
  c1-- | % 19
  R1*4/4 | % 20
  c1--\< | % 21
  R1*4/4 | % 22
  c1-- | % 23
  g,1--\! | % 24
  \break
  \mark \default c1--\f | % 25
  R1*4/4 | % 26
  c1-- | % 27
  R1*4/4 | % 28
  c1--\> | % 29
  R1*4/4 | % 30
  g,1--^\markup { \italic "rit." } | % 31
  c1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 22" opus = "Long, soft, warm notes on the tonic or dominant, like a heartbeat; let them ring." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Adagio" 4 = 50 \mark \default f,1--\pp | % 1
  R1*4/4 | % 2
  f,1-- | % 3
  R1*4/4 | % 4
  c1-- | % 5
  R1*4/4 | % 6
  c1-- | % 7
  f,1-- | % 8
  \break
  \mark \default f,1--\p | % 9
  R1*4/4 | % 10
  c1-- | % 11
  R1*4/4 | % 12
  f,1--\< | % 13
  R1*4/4 | % 14
  f,1-- | % 15
  c1--\! | % 16
  \break
  \mark \default f,1--\mp | % 17
  R1*4/4 | % 18
  f,1-- | % 19
  R1*4/4 | % 20
  c1--\< | % 21
  R1*4/4 | % 22
  f,1-- | % 23
  c1--\! | % 24
  \break
  \mark \default c1--\p | % 25
  R1*4/4 | % 26
  f,1-- | % 27
  R1*4/4 | % 28
  f,1--\> | % 29
  R1*4/4 | % 30
  c1--^\markup { \italic "rit." } | % 31
  f,1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 23" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 23" opus = "Play the ground bass with the tuba and basses: tonic and dominant, even and warm. You are part of the foundation." } \new Staff { \clef bass \compressMMRests { \time 3/4 \tempo "Moderato" 4 = 66 \mark \default f,2.--\p | % 1
  R1*3/4 | % 2
  f,2.-- | % 3
  R1*3/4 | % 4
  f,2.-- | % 5
  R1*3/4 | % 6
  f,2.-- | % 7
  c2.-- | % 8
  \break
  \mark \default f,2.--\mp | % 9
  R1*3/4 | % 10
  f,2.-- | % 11
  R1*3/4 | % 12
  f,2.--\< | % 13
  R1*3/4 | % 14
  f,2.-- | % 15
  c2.--\! | % 16
  \break
  \mark \default f,2.--\mf | % 17
  R1*3/4 | % 18
  f,2.-- | % 19
  R1*3/4 | % 20
  f,2.--\< | % 21
  R1*3/4 | % 22
  f,2.-- | % 23
  c2.--\! | % 24
  \break
  \mark \default f,2.--\f | % 25
  R1*3/4 | % 26
  f,2.-- | % 27
  R1*3/4 | % 28
  f,2.--\> | % 29
  R1*3/4 | % 30
  c2.--^\markup { \italic "rit." } | % 31
  f,2.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 24" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Andante" 4 = 72 \mark \default g,1--\p | % 1
  R1*4/4 | % 2
  d1-- | % 3
  R1*4/4 | % 4
  g,1-- | % 5
  R1*4/4 | % 6
  d1-- | % 7
  g,1-- | % 8
  \break
  \mark \default g,1--\mp | % 9
  R1*4/4 | % 10
  d1-- | % 11
  R1*4/4 | % 12
  g,1--\< | % 13
  R1*4/4 | % 14
  g,1-- | % 15
  d1--\! | % 16
  \break
  \mark \default g,1--\f | % 17
  R1*4/4 | % 18
  g,1-- | % 19
  R1*4/4 | % 20
  g,1--\< | % 21
  R1*4/4 | % 22
  g,1-- | % 23
  d1--\! | % 24
  \break
  \mark \default g,1--\mf | % 25
  R1*4/4 | % 26
  d1-- | % 27
  R1*4/4 | % 28
  g,1--\> | % 29
  R1*4/4 | % 30
  d1--^\markup { \italic "rit." } | % 31
  g,1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 25" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 25" opus = "Support the bass line with tonic and dominant notes on the strong beats; keep the sound clear so the tune entries are heard." } \new Staff { \clef bass \compressMMRests { \time 2/2 \tempo "Allegro" 4 = 84 \mark \default a,1--\mp | % 1
  R1*2/2 | % 2
  a,1-- | % 3
  R1*2/2 | % 4
  a,1-- | % 5
  R1*2/2 | % 6
  a,1-- | % 7
  e,1-- | % 8
  \break
  \mark \default a,1-- | % 9
  R1*2/2 | % 10
  a,1-- | % 11
  R1*2/2 | % 12
  a,1--\< | % 13
  R1*2/2 | % 14
  a,1-- | % 15
  e,1--\! | % 16
  \break
  \mark \default a,1--\mf | % 17
  R1*2/2 | % 18
  a,1-- | % 19
  R1*2/2 | % 20
  a,1--\< | % 21
  R1*2/2 | % 22
  a,1-- | % 23
  e,1--\! | % 24
  \break
  \mark \default a,1--\f | % 25
  R1*2/2 | % 26
  a,1-- | % 27
  R1*2/2 | % 28
  a,1--\> | % 29
  R1*2/2 | % 30
  e,1--^\markup { \italic "rit." } | % 31
  a,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 26" opus = "Short, dry strokes on the beat, tonic or dominant, doubling the bass line. Damp each note so it does not blur." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Tempo di marcia" 4 = 100 \mark \default ees2-.\mf ees2-. | % 1
  ees2.-. ees4-. | % 2
  bes,2-. bes,2-. | % 3
  ees2-. ees2-. | % 4
  ees2-. ees2-. | % 5
  ees2.-. ees4-. | % 6
  bes,2-. bes,2-. | % 7
  ees2-. ees2-. | % 8
  \break
  \mark \default ees2-.\f ees2-. | % 9
  ees2.-. ees4-. | % 10
  bes,2-. bes,2-. | % 11
  ees2-. ees2-. | % 12
  ees2-.\< ees2-. | % 13
  ees2.-. ees4-. | % 14
  ees2-. ees2-. | % 15
  bes,2-.\! bes,2-. | % 16
  \break
  \mark \default ees2-. ees2-. | % 17
  bes,2.-. bes,4-. | % 18
  ees2-. ees2-. | % 19
  ees2-. ees2-. | % 20
  ees2-.\< ees2-. | % 21
  ees2.-. ees4-. | % 22
  ees2-. ees2-. | % 23
  bes,2-.\! bes,2-. | % 24
  \break
  \mark \default ees2-.\ff ees2-. | % 25
  ees2.-. ees4-. | % 26
  ees2-. ees2-. | % 27
  bes,2-. bes,2-. | % 28
  ees2-.\> ees2-. | % 29
  ees2.-. ees4-. | % 30
  bes,2-.^\markup { \italic "rit." } bes,2-. | % 31
  ees2-.\!\mp ees2-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 27" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 27" opus = "Light, short strokes locked with the bass line; the off-beats belong to the others." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Allegretto" 4 = 96 \mark \default aes,1--\mf | % 1
  R1*4/4 | % 2
  ees1-- | % 3
  R1*4/4 | % 4
  aes,1-- | % 5
  R1*4/4 | % 6
  ees1-- | % 7
  aes,1-- | % 8
  \break
  \mark \default aes,1--\mp | % 9
  R1*4/4 | % 10
  ees1-- | % 11
  R1*4/4 | % 12
  aes,1--\< | % 13
  R1*4/4 | % 14
  aes,1-- | % 15
  ees1--\! | % 16
  \break
  \mark \default aes,1--\mf | % 17
  R1*4/4 | % 18
  aes,1-- | % 19
  R1*4/4 | % 20
  aes,1--\< | % 21
  R1*4/4 | % 22
  aes,1-- | % 23
  ees1--\! | % 24
  \break
  \mark \default aes,1--\f | % 25
  R1*4/4 | % 26
  aes,1-- | % 27
  R1*4/4 | % 28
  aes,1--\> | % 29
  R1*4/4 | % 30
  ees1--^\markup { \italic "rit." } | % 31
  aes,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 28" opus = "Play the ground bass with the tuba and basses: tonic and dominant, even and warm. You are part of the foundation." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Andante" 4 = 66 \mark \default d1--\p | % 1
  R1*4/4 | % 2
  d1-- | % 3
  R1*4/4 | % 4
  d1-- | % 5
  R1*4/4 | % 6
  d1-- | % 7
  a,1-- | % 8
  \break
  \mark \default d1--\mp | % 9
  R1*4/4 | % 10
  d1-- | % 11
  R1*4/4 | % 12
  d1--\< | % 13
  R1*4/4 | % 14
  d1-- | % 15
  a,1--\! | % 16
  \break
  \mark \default d1--\mf | % 17
  R1*4/4 | % 18
  d1-- | % 19
  R1*4/4 | % 20
  d1--\< | % 21
  R1*4/4 | % 22
  d1-- | % 23
  a,1--\! | % 24
  \break
  \mark \default d1--\f | % 25
  R1*4/4 | % 26
  d1-- | % 27
  R1*4/4 | % 28
  d1--\> | % 29
  R1*4/4 | % 30
  a,1--^\markup { \italic "rit." } | % 31
  d1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 29" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 29" opus = "Support the bass line with tonic and dominant notes on the strong beats; keep the sound clear so the tune entries are heard." } \new Staff { \clef bass \compressMMRests { \time 2/2 \tempo "Allegretto" 4 = 92 \mark \default bes,1--\mp | % 1
  R1*2/2 | % 2
  bes,1-- | % 3
  R1*2/2 | % 4
  bes,1-- | % 5
  R1*2/2 | % 6
  bes,1-- | % 7
  bes,1-- | % 8
  \break
  \mark \default bes,1-- | % 9
  R1*2/2 | % 10
  bes,1-- | % 11
  R1*2/2 | % 12
  bes,1--\< | % 13
  R1*2/2 | % 14
  bes,1-- | % 15
  bes,1--\! | % 16
  \break
  \mark \default bes,1--\mf | % 17
  R1*2/2 | % 18
  bes,1-- | % 19
  R1*2/2 | % 20
  bes,1--\< | % 21
  R1*2/2 | % 22
  bes,1-- | % 23
  bes,1--\! | % 24
  \break
  \mark \default bes,1--\f | % 25
  R1*2/2 | % 26
  bes,1-- | % 27
  R1*2/2 | % 28
  bes,1--\> | % 29
  R1*2/2 | % 30
  f,1--^\markup { \italic "rit." } | % 31
  bes,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 30" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Andante" 4 = 76 \mark \default c1--\p | % 1
  R1*4/4 | % 2
  g,1-- | % 3
  R1*4/4 | % 4
  c1-- | % 5
  R1*4/4 | % 6
  g,1-- | % 7
  c1-- | % 8
  \break
  \mark \default g,1--\mp | % 9
  R1*4/4 | % 10
  c1-- | % 11
  R1*4/4 | % 12
  g,1--\< | % 13
  R1*4/4 | % 14
  c1-- | % 15
  g,1--\! | % 16
  \break
  \mark \default c1--\f | % 17
  R1*4/4 | % 18
  g,1-- | % 19
  R1*4/4 | % 20
  c1--\< | % 21
  R1*4/4 | % 22
  c1-- | % 23
  g,1--\! | % 24
  \break
  \mark \default c1--\mf | % 25
  R1*4/4 | % 26
  c1-- | % 27
  R1*4/4 | % 28
  c1--\> | % 29
  R1*4/4 | % 30
  g,1--^\markup { \italic "rit." } | % 31
  c1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 31" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 31" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Andante" 4 = 98 \mark \default a,1--\mf | % 1
  R1*4/4 | % 2
  a,1-- | % 3
  R1*4/4 | % 4
  e,1-- | % 5
  R1*4/4 | % 6
  e,1-- | % 7
  a,1-- | % 8
  \break
  \mark \default e,1--\mp | % 9
  R1*4/4 | % 10
  a,1-- | % 11
  R1*4/4 | % 12
  e,1--\< | % 13
  R1*4/4 | % 14
  a,1-- | % 15
  e,1--\! | % 16
  \break
  \mark \default a,1--\mf | % 17
  R1*4/4 | % 18
  a,1-- | % 19
  R1*4/4 | % 20
  a,1--\< | % 21
  R1*4/4 | % 22
  a,1-- | % 23
  e,1--\! | % 24
  \break
  \mark \default a,1--\f | % 25
  R1*4/4 | % 26
  a,1-- | % 27
  R1*4/4 | % 28
  a,1--\> | % 29
  R1*4/4 | % 30
  e,1--^\markup { \italic "rit." } | % 31
  a,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 32" opus = "Strong strokes on the first note of each bar and a rolled-sounding build into the finish, tonic or dominant. Play with the brass." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Moderato" 2 = 50 \mark \default ees1--\f | % 1
  R1*4/4 | % 2
  ees1-- | % 3
  R1*4/4 | % 4
  ees1-- | % 5
  R1*4/4 | % 6
  bes,1-- | % 7
  ees1-- | % 8
  \break
  \mark \default ees1--\mp | % 9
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
  ees1-- | % 19
  R1*4/4 | % 20
  ees1--\< | % 21
  R1*4/4 | % 22
  ees1-- | % 23
  bes,1--\! | % 24
  \break
  \mark \default ees2-.\ff ees2-. | % 25
  ees2.-. ees4-. | % 26
  ees2-. ees2-. | % 27
  bes,2-. bes,2-. | % 28
  ees2-.\> ees2-. | % 29
  ees2.-. ees4-. | % 30
  bes,2-.^\markup { \italic "rit." } bes,2-. | % 31
  ees2-.\!\mp ees2-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 33" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 33" opus = "Play the ground bass with the tuba and basses: tonic and dominant, even and warm. You are part of the foundation." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Adagio" 4 = 76 \mark \default aes,1--\p | % 1
  R1*4/4 | % 2
  aes,1-- | % 3
  R1*4/4 | % 4
  aes,1-- | % 5
  R1*4/4 | % 6
  aes,1-- | % 7
  ees1-- | % 8
  \break
  \mark \default aes,1--\mp | % 9
  R1*4/4 | % 10
  aes,1-- | % 11
  R1*4/4 | % 12
  aes,1--\< | % 13
  R1*4/4 | % 14
  aes,1-- | % 15
  ees1--\! | % 16
  \break
  \mark \default aes,1--\mf | % 17
  R1*4/4 | % 18
  aes,1-- | % 19
  R1*4/4 | % 20
  aes,1--\< | % 21
  R1*4/4 | % 22
  aes,1-- | % 23
  ees1--\! | % 24
  \break
  \mark \default aes,1--\f | % 25
  R1*4/4 | % 26
  aes,1-- | % 27
  R1*4/4 | % 28
  aes,1--\> | % 29
  R1*4/4 | % 30
  ees1--^\markup { \italic "rit." } | % 31
  aes,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 34" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 3/4 \tempo "Moderato waltz" 4 = 132 \mark \default d4-.\mp r4 r4 | % 1
  a,4-. r4 r4 | % 2
  d4-. r4 d4-. | % 3
  d4-. r4 r4 | % 4
  d4-. r4 r4 | % 5
  a,4-. r4 r4 | % 6
  a,4-. r4 a,4-. | % 7
  d4-. r4 r4 | % 8
  \break
  \mark \default d4-.\mf r4 r4 | % 9
  d4-. r4 r4 | % 10
  a,4-. r4 a,4-. | % 11
  d4-. r4 r4 | % 12
  d4-.\< r4 r4 | % 13
  d4-. r4 r4 | % 14
  d4-. r4 d4-. | % 15
  a,4-.\! r4 r4 | % 16
  \break
  \mark \default d4-.\f r4 r4 | % 17
  a,4-. r4 r4 | % 18
  d4-. r4 d4-. | % 19
  d4-. r4 r4 | % 20
  a,4-.\< r4 r4 | % 21
  d4-. r4 r4 | % 22
  d4-. r4 d4-. | % 23
  a,4-.\! r4 r4 | % 24
  \break
  \mark \default a,2.--\mf | % 25
  R1*3/4 | % 26
  d2.-- | % 27
  R1*3/4 | % 28
  d2.--\> | % 29
  R1*3/4 | % 30
  a,2.--^\markup { \italic "rit." } | % 31
  d2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 35" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 35" opus = "Support the bass line with tonic and dominant notes on the strong beats; keep the sound clear so the tune entries are heard." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Allegretto" 4 = 96 \mark \default bes,1--\mp | % 1
  R1*4/4 | % 2
  bes,1-- | % 3
  R1*4/4 | % 4
  bes,1-- | % 5
  R1*4/4 | % 6
  bes,1-- | % 7
  bes,1-- | % 8
  \break
  \mark \default bes,1-- | % 9
  R1*4/4 | % 10
  bes,1-- | % 11
  R1*4/4 | % 12
  bes,1--\< | % 13
  R1*4/4 | % 14
  bes,1-- | % 15
  bes,1--\! | % 16
  \break
  \mark \default bes,1--\mf | % 17
  R1*4/4 | % 18
  bes,1-- | % 19
  R1*4/4 | % 20
  bes,1--\< | % 21
  R1*4/4 | % 22
  bes,1-- | % 23
  bes,1--\! | % 24
  \break
  \mark \default bes,1--\f | % 25
  R1*4/4 | % 26
  bes,1-- | % 27
  R1*4/4 | % 28
  bes,1--\> | % 29
  R1*4/4 | % 30
  f,1--^\markup { \italic "rit." } | % 31
  bes,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 36" opus = "Light, short strokes locked with the bass line; the off-beats belong to the others." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Allegretto" 4 = 106 \mark \default c1--\mf | % 1
  R1*4/4 | % 2
  c1-- | % 3
  R1*4/4 | % 4
  c1-- | % 5
  R1*4/4 | % 6
  g,1-- | % 7
  c1-- | % 8
  \break
  \mark \default c1--\mp | % 9
  R1*4/4 | % 10
  c1-- | % 11
  R1*4/4 | % 12
  c1--\< | % 13
  R1*4/4 | % 14
  c1-- | % 15
  g,1--\! | % 16
  \break
  \mark \default c1--\mf | % 17
  R1*4/4 | % 18
  g,1-- | % 19
  R1*4/4 | % 20
  g,1--\< | % 21
  R1*4/4 | % 22
  c1-- | % 23
  g,1--\! | % 24
  \break
  \mark \default c1--\f | % 25
  R1*4/4 | % 26
  c1-- | % 27
  R1*4/4 | % 28
  c1--\> | % 29
  R1*4/4 | % 30
  g,1--^\markup { \italic "rit." } | % 31
  c1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 37" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 37" opus = "Long, soft, warm notes on the tonic or dominant, like a heartbeat; let them ring." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Adagio" 4 = 50 \mark \default c1--\pp | % 1
  R1*4/4 | % 2
  c1-- | % 3
  R1*4/4 | % 4
  c1-- | % 5
  R1*4/4 | % 6
  g,1-- | % 7
  c1-- | % 8
  \break
  \mark \default g,1--\p | % 9
  R1*4/4 | % 10
  c1-- | % 11
  R1*4/4 | % 12
  c1--\< | % 13
  R1*4/4 | % 14
  c1-- | % 15
  g,1--\! | % 16
  \break
  \mark \default c1--\mp | % 17
  R1*4/4 | % 18
  g,1-- | % 19
  R1*4/4 | % 20
  c1--\< | % 21
  R1*4/4 | % 22
  c1-- | % 23
  g,1--\! | % 24
  \break
  \mark \default c1--\p | % 25
  R1*4/4 | % 26
  c1-- | % 27
  R1*4/4 | % 28
  c1--\> | % 29
  R1*4/4 | % 30
  g,1--^\markup { \italic "rit." } | % 31
  c1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 38" opus = "Play the ground bass with the tuba and basses: tonic and dominant, even and warm. You are part of the foundation." } \new Staff { \clef bass \compressMMRests { \time 3/4 \tempo "Moderato" 4 = 58 \mark \default f,2.--\p | % 1
  R1*3/4 | % 2
  f,2.-- | % 3
  R1*3/4 | % 4
  f,2.-- | % 5
  R1*3/4 | % 6
  c2.-- | % 7
  c2.-- | % 8
  \break
  \mark \default f,2.--\mp | % 9
  R1*3/4 | % 10
  f,2.-- | % 11
  R1*3/4 | % 12
  f,2.--\< | % 13
  R1*3/4 | % 14
  c2.-- | % 15
  c2.--\! | % 16
  \break
  \mark \default f,2.--\mf | % 17
  R1*3/4 | % 18
  f,2.-- | % 19
  R1*3/4 | % 20
  f,2.--\< | % 21
  R1*3/4 | % 22
  c2.-- | % 23
  c2.--\! | % 24
  \break
  \mark \default f,2.--\f | % 25
  R1*3/4 | % 26
  f,2.-- | % 27
  R1*3/4 | % 28
  f,2.--\> | % 29
  R1*3/4 | % 30
  c2.--^\markup { \italic "rit." } | % 31
  f,2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 39" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 39" opus = "Support the bass line with tonic and dominant notes on the strong beats; keep the sound clear so the tune entries are heard." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Moderato" 4 = 94 \mark \default f,1--\mp | % 1
  R1*4/4 | % 2
  f,1-- | % 3
  R1*4/4 | % 4
  f,1-- | % 5
  R1*4/4 | % 6
  f,1-- | % 7
  c1-- | % 8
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
  \mark \default f,1--\mf | % 17
  R1*4/4 | % 18
  f,1-- | % 19
  R1*4/4 | % 20
  f,1--\< | % 21
  R1*4/4 | % 22
  f,1-- | % 23
  c1--\! | % 24
  \break
  \mark \default f,1--\f | % 25
  R1*4/4 | % 26
  f,1-- | % 27
  R1*4/4 | % 28
  f,1--\> | % 29
  R1*4/4 | % 30
  c1--^\markup { \italic "rit." } | % 31
  f,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 40" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 2/2 \tempo "Adagio" 4 = 64 \mark \default g,1--\p | % 1
  R1*2/2 | % 2
  g,1-- | % 3
  R1*2/2 | % 4
  g,1-- | % 5
  R1*2/2 | % 6
  d1-- | % 7
  g,1-- | % 8
  \break
  \mark \default g,1--\mp | % 9
  R1*2/2 | % 10
  d1-- | % 11
  R1*2/2 | % 12
  g,1--\< | % 13
  R1*2/2 | % 14
  g,1-- | % 15
  d1--\! | % 16
  \break
  \mark \default g,1--\f | % 17
  R1*2/2 | % 18
  g,1-- | % 19
  R1*2/2 | % 20
  d1--\< | % 21
  R1*2/2 | % 22
  g,1-- | % 23
  d1--\! | % 24
  \break
  \mark \default g,1--\mf | % 25
  R1*2/2 | % 26
  d1-- | % 27
  R1*2/2 | % 28
  g,1--\> | % 29
  R1*2/2 | % 30
  d1--^\markup { \italic "rit." } | % 31
  g,1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 41" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 41" opus = "Strong strokes on the first note of each bar and a rolled-sounding build into the finish, tonic or dominant. Play with the brass." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Moderato" 2 = 50 \mark \default bes,1--\f | % 1
  R1*4/4 | % 2
  f,1-- | % 3
  R1*4/4 | % 4
  bes,1-- | % 5
  R1*4/4 | % 6
  f,1-- | % 7
  bes,1-- | % 8
  \break
  \mark \default c1--\mp | % 9
  R1*4/4 | % 10
  f,1-- | % 11
  R1*4/4 | % 12
  f,1--\< | % 13
  R1*4/4 | % 14
  f,1-- | % 15
  f,1--\! | % 16
  \break
  \mark \default bes,1--\f | % 17
  R1*4/4 | % 18
  f,1-- | % 19
  R1*4/4 | % 20
  f,1--\< | % 21
  R1*4/4 | % 22
  bes,1-- | % 23
  f,1--\! | % 24
  \break
  \mark \default bes,2-.\ff bes,2-. | % 25
  bes,2.-. bes,4-. | % 26
  bes,2-. bes,2-. | % 27
  f,2-. f,2-. | % 28
  bes,2-.\> bes,2-. | % 29
  bes,2.-. bes,4-. | % 30
  f,2-.^\markup { \italic "rit." } f,2-. | % 31
  bes,2-.\!\mp bes,2-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 42" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Andante" 4 = 62 \mark \default c1--\p | % 1
  R1*4/4 | % 2
  g,1-- | % 3
  R1*4/4 | % 4
  c1-- | % 5
  R1*4/4 | % 6
  g,1-- | % 7
  c1-- | % 8
  \break
  \mark \default c1--\mp | % 9
  R1*4/4 | % 10
  g,1-- | % 11
  R1*4/4 | % 12
  c1--\< | % 13
  R1*4/4 | % 14
  c1-- | % 15
  g,1--\! | % 16
  \break
  \mark \default c1--\f | % 17
  R1*4/4 | % 18
  g,1-- | % 19
  R1*4/4 | % 20
  g,1--\< | % 21
  R1*4/4 | % 22
  c1-- | % 23
  g,1--\! | % 24
  \break
  \mark \default c1--\mf | % 25
  R1*4/4 | % 26
  g,1-- | % 27
  R1*4/4 | % 28
  c1--\> | % 29
  R1*4/4 | % 30
  g,1--^\markup { \italic "rit." } | % 31
  c1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 43" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 43" opus = "Play the ground bass with the tuba and basses: tonic and dominant, even and warm. You are part of the foundation." } \new Staff { \clef bass \compressMMRests { \time 3/4 \tempo "Andante" 4 = 76 \mark \default c2.--\p | % 1
  R1*3/4 | % 2
  c2.-- | % 3
  R1*3/4 | % 4
  c2.-- | % 5
  R1*3/4 | % 6
  c2.-- | % 7
  g,2.-- | % 8
  \break
  \mark \default c2.--\mp | % 9
  R1*3/4 | % 10
  c2.-- | % 11
  R1*3/4 | % 12
  c2.--\< | % 13
  R1*3/4 | % 14
  c2.-- | % 15
  g,2.--\! | % 16
  \break
  \mark \default c2.--\mf | % 17
  R1*3/4 | % 18
  c2.-- | % 19
  R1*3/4 | % 20
  c2.--\< | % 21
  R1*3/4 | % 22
  c2.-- | % 23
  g,2.--\! | % 24
  \break
  \mark \default c2.--\f | % 25
  R1*3/4 | % 26
  c2.-- | % 27
  R1*3/4 | % 28
  c2.--\> | % 29
  R1*3/4 | % 30
  g,2.--^\markup { \italic "rit." } | % 31
  c2.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 44" opus = "Short, dry strokes on the beat, tonic or dominant, doubling the bass line. Damp each note so it does not blur." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Tempo di marcia" 4 = 112 \mark \default f,2-.\mf f,2-. | % 1
  f,2.-. f,4-. | % 2
  c2-. c2-. | % 3
  f,2-. f,2-. | % 4
  f,2-. f,2-. | % 5
  f,2.-. f,4-. | % 6
  c2-. c2-. | % 7
  f,2-. f,2-. | % 8
  \break
  \mark \default aes,2-.\f aes,2-. | % 9
  aes,2.-. aes,4-. | % 10
  ees2-. ees2-. | % 11
  aes,2-. aes,2-. | % 12
  aes,2-.\< aes,2-. | % 13
  aes,2.-. aes,4-. | % 14
  aes,2-. aes,2-. | % 15
  aes,2-.\! aes,2-. | % 16
  \break
  \mark \default f,2-. f,2-. | % 17
  f,2.-. f,4-. | % 18
  c2-. c2-. | % 19
  f,2-. f,2-. | % 20
  f,2-.\< f,2-. | % 21
  c2.-. c4-. | % 22
  f,2-. f,2-. | % 23
  c2-.\! c2-. | % 24
  \break
  \mark \default c2-.\ff c2-. | % 25
  f,2.-. f,4-. | % 26
  f,2-. f,2-. | % 27
  f,2-. f,2-. | % 28
  f,2-.\> f,2-. | % 29
  f,2.-. f,4-. | % 30
  c2-.^\markup { \italic "rit." } c2-. | % 31
  f,2-.\!\mp f,2-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 45" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 45" opus = "Support the bass line with tonic and dominant notes on the strong beats; keep the sound clear so the tune entries are heard." } \new Staff { \clef bass \compressMMRests { \time 2/2 \tempo "Moderato" 4 = 98 \mark \default f,1--\mp | % 1
  R1*2/2 | % 2
  f,1-- | % 3
  R1*2/2 | % 4
  f,1-- | % 5
  R1*2/2 | % 6
  f,1-- | % 7
  f,1-- | % 8
  \break
  \mark \default f,1-- | % 9
  R1*2/2 | % 10
  f,1-- | % 11
  R1*2/2 | % 12
  f,1--\< | % 13
  R1*2/2 | % 14
  f,1-- | % 15
  f,1--\! | % 16
  \break
  \mark \default f,1--\mf | % 17
  R1*2/2 | % 18
  f,1-- | % 19
  R1*2/2 | % 20
  f,1--\< | % 21
  R1*2/2 | % 22
  f,1-- | % 23
  f,1--\! | % 24
  \break
  \mark \default f,1--\f | % 25
  R1*2/2 | % 26
  f,1-- | % 27
  R1*2/2 | % 28
  f,1--\> | % 29
  R1*2/2 | % 30
  c1--^\markup { \italic "rit." } | % 31
  f,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 46" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 6/8 \tempo "Allegro" 4. = 68 \mark \default g,4.--\mf r4. | % 1
  g,4.-- r4. | % 2
  d4.-- d4.-- | % 3
  g,4.-- r4. | % 4
  g,4.-- r4. | % 5
  g,4.-- r4. | % 6
  d4.-- d4.-- | % 7
  g,4.-- r4. | % 8
  \break
  \mark \default g,2.--\mp | % 9
  R1*6/8 | % 10
  d2.-- | % 11
  R1*6/8 | % 12
  g,2.--\< | % 13
  R1*6/8 | % 14
  g,2.-- | % 15
  d2.--\! | % 16
  \break
  \mark \default g,4.--\f r4. | % 17
  g,4.-- r4. | % 18
  d4.-- d4.-- | % 19
  g,4.-- r4. | % 20
  d4.--\< r4. | % 21
  g,4.-- r4. | % 22
  g,4.-- g,4.-- | % 23
  d4.--\! r4. | % 24
  \break
  \mark \default d4.--\mf r4. | % 25
  g,4.-- r4. | % 26
  g,4.-- g,4.-- | % 27
  g,4.-- r4. | % 28
  g,4.--\> r4. | % 29
  g,4.-- r4. | % 30
  d4.--^\markup { \italic "rit." } d4.-- | % 31
  g,4.--\!\mp r4. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 47" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 47" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo \markup { \bold "Swing!" \concat { "(" \note {8} #UP \note {8} #UP " = " \note {4} #UP \raise #1 \tiny "3" \note {8} #UP ")" } } 4 = 102 \mark \default a,4-.\mf r4 a,4-. r4 | % 1
  a,4-. r8 a,4-. r8 r4 | % 2
  e,4-. r4 e,4-. r4 | % 3
  a,4-. r4 a,4-. r4 | % 4
  a,4-. r4 a,4-. r4 | % 5
  e,4-. r8 e,4-. r8 r4 | % 6
  e,4-. r4 e,4-. r4 | % 7
  a,4-. r4 a,4-. r4 | % 8
  \break
  \mark \default g,4-.\mp r4 g,4-. r4 | % 9
  c4-. r8 c4-. r8 r4 | % 10
  c4-. r4 c4-. r4 | % 11
  g,4-. r4 g,4-. r4 | % 12
  c4-.\< r4 c4-. r4 | % 13
  c4-. r8 c4-. r8 r4 | % 14
  c4-. r4 c4-. r4 | % 15
  c4-.\! r4 c4-. r4 | % 16
  \break
  \mark \default a,4-.\f r4 a,4-. r4 | % 17
  a,4-. r8 a,4-. r8 r4 | % 18
  e,4-. r4 e,4-. r4 | % 19
  a,4-. r4 a,4-. r4 | % 20
  a,4-.\< r4 a,4-. r4 | % 21
  a,4-. r8 a,4-. r8 r4 | % 22
  a,4-. r4 a,4-. r4 | % 23
  e,4-.\! r4 e,4-. r4 | % 24
  \break
  \mark \default a,4-.\mf r4 a,4-. r4 | % 25
  a,4-. r8 a,4-. r8 r4 | % 26
  a,4-. r4 a,4-. r4 | % 27
  e,4-. r4 e,4-. r4 | % 28
  a,4-.\> r4 a,4-. r4 | % 29
  a,4-. r8 a,4-. r8 r4 | % 30
  e,4-.^\markup { \italic "rit." } r4 e,4-. r4 | % 31
  a,4-.\!\mp r4 a,4-. r4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 48" opus = "Play the ground bass with the tuba and basses: tonic and dominant, even and warm. You are part of the foundation." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Adagio" 4 = 62 \mark \default ees1--\p | % 1
  R1*4/4 | % 2
  ees1-- | % 3
  R1*4/4 | % 4
  ees1-- | % 5
  R1*4/4 | % 6
  ees1-- | % 7
  bes,1-- | % 8
  \break
  \mark \default ees1--\mp | % 9
  R1*4/4 | % 10
  ees1-- | % 11
  R1*4/4 | % 12
  ees1--\< | % 13
  R1*4/4 | % 14
  ees1-- | % 15
  bes,1--\! | % 16
  \break
  \mark \default ees1--\mf | % 17
  R1*4/4 | % 18
  ees1-- | % 19
  R1*4/4 | % 20
  ees1--\< | % 21
  R1*4/4 | % 22
  ees1-- | % 23
  bes,1--\! | % 24
  \break
  \mark \default ees1--\f | % 25
  R1*4/4 | % 26
  ees1-- | % 27
  R1*4/4 | % 28
  ees1--\> | % 29
  R1*4/4 | % 30
  bes,1--^\markup { \italic "rit." } | % 31
  ees1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 49" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 49" opus = "Support the bass line with tonic and dominant notes on the strong beats; keep the sound clear so the tune entries are heard." } \new Staff { \clef bass \compressMMRests { \time 2/2 \tempo "Allegro" 4 = 100 \mark \default aes,1--\mp | % 1
  R1*2/2 | % 2
  aes,1-- | % 3
  R1*2/2 | % 4
  aes,1-- | % 5
  R1*2/2 | % 6
  aes,1-- | % 7
  ees1-- | % 8
  \break
  \mark \default aes,1-- | % 9
  R1*2/2 | % 10
  aes,1-- | % 11
  R1*2/2 | % 12
  aes,1--\< | % 13
  R1*2/2 | % 14
  aes,1-- | % 15
  ees1--\! | % 16
  \break
  \mark \default aes,1--\mf | % 17
  R1*2/2 | % 18
  aes,1-- | % 19
  R1*2/2 | % 20
  aes,1--\< | % 21
  R1*2/2 | % 22
  aes,1-- | % 23
  ees1--\! | % 24
  \break
  \mark \default aes,1--\f | % 25
  R1*2/2 | % 26
  aes,1-- | % 27
  R1*2/2 | % 28
  aes,1--\> | % 29
  R1*2/2 | % 30
  ees1--^\markup { \italic "rit." } | % 31
  aes,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 50" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Moderato" 4 = 64 \mark \default d1--\p | % 1
  R1*4/4 | % 2
  a,1-- | % 3
  R1*4/4 | % 4
  d1-- | % 5
  R1*4/4 | % 6
  a,1-- | % 7
  d1-- | % 8
  \break
  \mark \default f,1--\mp | % 9
  R1*4/4 | % 10
  c1-- | % 11
  R1*4/4 | % 12
  f,1--\< | % 13
  R1*4/4 | % 14
  f,1-- | % 15
  f,1--\! | % 16
  \break
  \mark \default d1--\f | % 17
  R1*4/4 | % 18
  a,1-- | % 19
  R1*4/4 | % 20
  a,1--\< | % 21
  R1*4/4 | % 22
  d1-- | % 23
  a,1--\! | % 24
  \break
  \mark \default a,1--\mf | % 25
  R1*4/4 | % 26
  d1-- | % 27
  R1*4/4 | % 28
  d1--\> | % 29
  R1*4/4 | % 30
  a,1--^\markup { \italic "rit." } | % 31
  d1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 51" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 51" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 6/8 \tempo "Jig tempo" 4. = 60 \mark \default f,4.--\mf r4. | % 1
  f,4.-- r4. | % 2
  f,4.-- f,4.-- | % 3
  f,4.-- r4. | % 4
  c4.-- r4. | % 5
  f,4.-- r4. | % 6
  c4.-- c4.-- | % 7
  f,4.-- r4. | % 8
  \break
  \mark \default c2.--\mp | % 9
  R1*6/8 | % 10
  c2.-- | % 11
  R1*6/8 | % 12
  g,2.--\< | % 13
  R1*6/8 | % 14
  c2.-- | % 15
  c2.--\! | % 16
  \break
  \mark \default c4.--\f r4. | % 17
  f,4.-- r4. | % 18
  c4.-- c4.-- | % 19
  c4.-- r4. | % 20
  f,4.--\< r4. | % 21
  f,4.-- r4. | % 22
  f,4.-- f,4.-- | % 23
  c4.--\! r4. | % 24
  \break
  \mark \default f,4.--\mf r4. | % 25
  f,4.-- r4. | % 26
  c4.-- c4.-- | % 27
  f,4.-- r4. | % 28
  f,4.--\> r4. | % 29
  f,4.-- r4. | % 30
  c4.--^\markup { \italic "rit." } c4.-- | % 31
  f,4.--\!\mp r4. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 52" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Easy swing" 4 = 124 \mark \default g,4-.\mf r4 g,4-. r4 | % 1
  d4-. r8 d4-. r8 r4 | % 2
  g,4-. r4 g,4-. r4 | % 3
  g,4-. r4 g,4-. r4 | % 4
  g,4-. r4 g,4-. r4 | % 5
  d4-. r8 d4-. r8 r4 | % 6
  d4-. r4 d4-. r4 | % 7
  g,4-. r4 g,4-. r4 | % 8
  \break
  \mark \default g,4-.\mp r4 g,4-. r4 | % 9
  g,4-. r8 g,4-. r8 r4 | % 10
  g,4-. r4 g,4-. r4 | % 11
  d4-. r4 d4-. r4 | % 12
  g,4-.\< r4 g,4-. r4 | % 13
  g,4-. r8 g,4-. r8 r4 | % 14
  g,4-. r4 g,4-. r4 | % 15
  d4-.\! r4 d4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 133 \mark \default g,4-.\f r4 g,4-. r4 | % 17
  d4-. r8 d4-. r8 r4 | % 18
  g,4-. r4 g,4-. r4 | % 19
  g,4-. r4 g,4-. r4 | % 20
  d4-.\< r4 d4-. r4 | % 21
  g,4-. r8 g,4-. r8 r4 | % 22
  g,4-. r4 g,4-. r4 | % 23
  d4-.\! r4 d4-. r4 | % 24
  \break
  \mark \default g,4-.\mf r4 g,4-. r4 | % 25
  g,4-. r8 g,4-. r8 r4 | % 26
  d4-. r4 d4-. r4 | % 27
  d4-. r4 d4-. r4 | % 28
  g,4-.\> r4 g,4-. r4 | % 29
  g,4-. r8 g,4-. r8 r4 | % 30
  d4-.^\markup { \italic "rit." } r4 d4-. r4 | % 31
  g,4-.\!\mp r4 g,4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 53" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 53" opus = "Play the ground bass with the tuba and basses: tonic and dominant, even and warm. You are part of the foundation." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Moderato" 4 = 72 \mark \default a,1--\p | % 1
  R1*4/4 | % 2
  a,1-- | % 3
  R1*4/4 | % 4
  a,1-- | % 5
  R1*4/4 | % 6
  e,1-- | % 7
  e,1-- | % 8
  \break
  \mark \default a,1--\mp | % 9
  R1*4/4 | % 10
  a,1-- | % 11
  R1*4/4 | % 12
  a,1--\< | % 13
  R1*4/4 | % 14
  e,1-- | % 15
  e,1--\! | % 16
  \break
  \mark \default a,1--\mf | % 17
  R1*4/4 | % 18
  a,1-- | % 19
  R1*4/4 | % 20
  a,1--\< | % 21
  R1*4/4 | % 22
  e,1-- | % 23
  e,1--\! | % 24
  \break
  \mark \default a,1--\f | % 25
  R1*4/4 | % 26
  a,1-- | % 27
  R1*4/4 | % 28
  a,1--\> | % 29
  R1*4/4 | % 30
  e,1--^\markup { \italic "rit." } | % 31
  a,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 54" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 2/4 \tempo "Allegretto" 4 = 86 \mark \default ees,2--\mf | % 1
  R1*2/4 | % 2
  ees,2-- | % 3
  R1*2/4 | % 4
  bes,2-- | % 5
  R1*2/4 | % 6
  bes,2-- | % 7
  ees,2-- | % 8
  \break
  \mark \default bes,2--\mp | % 9
  R1*2/4 | % 10
  bes,2-- | % 11
  R1*2/4 | % 12
  bes,2--\< | % 13
  R1*2/4 | % 14
  bes,2-- | % 15
  bes,2--\! | % 16
  \break
  \tempo "Più mosso" 4 = 92 \mark \default ees,2--\mf | % 17
  R1*2/4 | % 18
  bes,2-- | % 19
  R1*2/4 | % 20
  ees,2--\< | % 21
  R1*2/4 | % 22
  ees,2-- | % 23
  bes,2--\! | % 24
  \break
  \mark \default ees,2--\f | % 25
  R1*2/4 | % 26
  bes,2-- | % 27
  R1*2/4 | % 28
  ees,2--\> | % 29
  R1*2/4 | % 30
  bes,2--^\markup { \italic "rit." } | % 31
  ees,2--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 55" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 55" opus = "Support the bass line with tonic and dominant notes on the strong beats; keep the sound clear so the tune entries are heard." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Allegro" 4 = 82 \mark \default aes,1--\mp | % 1
  R1*4/4 | % 2
  ees,1-- | % 3
  R1*4/4 | % 4
  aes,1-- | % 5
  R1*4/4 | % 6
  ees,1-- | % 7
  aes,1-- | % 8
  \break
  \mark \default aes,1-- | % 9
  R1*4/4 | % 10
  ees,1-- | % 11
  R1*4/4 | % 12
  aes,1--\< | % 13
  R1*4/4 | % 14
  ees,1-- | % 15
  aes,1--\! | % 16
  \break
  \mark \default aes,1--\mf | % 17
  R1*4/4 | % 18
  ees,1-- | % 19
  R1*4/4 | % 20
  aes,1--\< | % 21
  R1*4/4 | % 22
  ees,1-- | % 23
  aes,1--\! | % 24
  \break
  \mark \default aes,1--\f | % 25
  R1*4/4 | % 26
  ees,1-- | % 27
  R1*4/4 | % 28
  aes,1--\> | % 29
  R1*4/4 | % 30
  ees,1--^\markup { \italic "rit." } | % 31
  aes,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 56" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 2/2 \tempo "Moderato" 4 = 60 \mark \default d1--\p | % 1
  R1*2/2 | % 2
  d1-- | % 3
  R1*2/2 | % 4
  d1-- | % 5
  R1*2/2 | % 6
  a,1-- | % 7
  d1-- | % 8
  \break
  \mark \default d1--\mp | % 9
  R1*2/2 | % 10
  d1-- | % 11
  R1*2/2 | % 12
  d1--\< | % 13
  R1*2/2 | % 14
  d1-- | % 15
  a,1--\! | % 16
  \break
  \tempo "Più mosso" 4 = 64 \mark \default d1--\f | % 17
  R1*2/2 | % 18
  a,1-- | % 19
  R1*2/2 | % 20
  d1--\< | % 21
  R1*2/2 | % 22
  d1-- | % 23
  a,1--\! | % 24
  \break
  \mark \default d1--\mf | % 25
  R1*2/2 | % 26
  a,1-- | % 27
  R1*2/2 | % 28
  d1--\> | % 29
  R1*2/2 | % 30
  a,1--^\markup { \italic "rit." } | % 31
  d1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 57" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 57" opus = "Short, dry strokes on the beat, tonic or dominant, doubling the bass line. Damp each note so it does not blur." } \new Staff { \clef bass \compressMMRests { \time 2/2 \tempo "March" 4 = 114 \mark \default bes,2-.\mf bes,2-. | % 1
  f,2.-. f,4-. | % 2
  f,2-. f,2-. | % 3
  bes,2-. bes,2-. | % 4
  bes,2-. bes,2-. | % 5
  f,2.-. f,4-. | % 6
  f,2-. f,2-. | % 7
  bes,2-. bes,2-. | % 8
  \break
  \mark \default f,2-.\f f,2-. | % 9
  f,2.-. f,4-. | % 10
  f,2-. f,2-. | % 11
  c2-. c2-. | % 12
  f,2-.\< f,2-. | % 13
  f,2.-. f,4-. | % 14
  f,2-. f,2-. | % 15
  f,2-.\! f,2-. | % 16
  \break
  \mark \default bes,2-. bes,2-. | % 17
  f,2.-. f,4-. | % 18
  bes,2-. bes,2-. | % 19
  f,2-. f,2-. | % 20
  bes,2-.\< bes,2-. | % 21
  bes,2.-. bes,4-. | % 22
  bes,2-. bes,2-. | % 23
  f,2-.\! f,2-. | % 24
  \break
  \mark \default f,2-.\ff f,2-. | % 25
  bes,2.-. bes,4-. | % 26
  bes,2-. bes,2-. | % 27
  f,2-. f,2-. | % 28
  bes,2-.\> bes,2-. | % 29
  bes,2.-. bes,4-. | % 30
  f,2-.^\markup { \italic "rit." } f,2-. | % 31
  bes,2-.\!\mp bes,2-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 58" opus = "Play the ground bass with the tuba and basses: tonic and dominant, even and warm. You are part of the foundation." } \new Staff { \clef bass \compressMMRests { \time 3/4 \tempo "Andante" 4 = 62 \mark \default c2.--\p | % 1
  R1*3/4 | % 2
  c2.-- | % 3
  R1*3/4 | % 4
  c2.-- | % 5
  R1*3/4 | % 6
  c2.-- | % 7
  g,2.-- | % 8
  \break
  \mark \default c2.--\mp | % 9
  R1*3/4 | % 10
  c2.-- | % 11
  R1*3/4 | % 12
  c2.--\< | % 13
  R1*3/4 | % 14
  c2.-- | % 15
  g,2.--\! | % 16
  \break
  \tempo "Più mosso" 4 = 66 \mark \default c2.--\mf | % 17
  R1*3/4 | % 18
  c2.-- | % 19
  R1*3/4 | % 20
  c2.--\< | % 21
  R1*3/4 | % 22
  c2.-- | % 23
  g,2.--\! | % 24
  \break
  \mark \default c2.--\f | % 25
  R1*3/4 | % 26
  c2.-- | % 27
  R1*3/4 | % 28
  c2.--\> | % 29
  R1*3/4 | % 30
  g,2.--^\markup { \italic "rit." } | % 31
  c2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 59" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 59" opus = "Support the bass line with tonic and dominant notes on the strong beats; keep the sound clear so the tune entries are heard." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Allegretto" 4 = 80 \mark \default c1--\mp | % 1
  R1*4/4 | % 2
  c1-- | % 3
  R1*4/4 | % 4
  c1-- | % 5
  R1*4/4 | % 6
  c1-- | % 7
  g,1-- | % 8
  \break
  \mark \default c1-- | % 9
  R1*4/4 | % 10
  c1-- | % 11
  R1*4/4 | % 12
  c1--\< | % 13
  R1*4/4 | % 14
  c1-- | % 15
  g,1--\! | % 16
  \break
  \mark \default c1--\mf | % 17
  R1*4/4 | % 18
  c1-- | % 19
  R1*4/4 | % 20
  c1--\< | % 21
  R1*4/4 | % 22
  c1-- | % 23
  g,1--\! | % 24
  \break
  \mark \default c1--\f | % 25
  R1*4/4 | % 26
  c1-- | % 27
  R1*4/4 | % 28
  c1--\> | % 29
  R1*4/4 | % 30
  g,1--^\markup { \italic "rit." } | % 31
  c1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 60" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Medium swing" 4 = 106 \mark \default f,4-.\mf r4 f,4-. r4 | % 1
  c4-. r8 c4-. r8 r4 | % 2
  c4-. r4 c4-. r4 | % 3
  f,4-. r4 f,4-. r4 | % 4
  f,4-. r4 f,4-. r4 | % 5
  c4-. r8 c4-. r8 r4 | % 6
  c4-. r4 c4-. r4 | % 7
  f,4-. r4 f,4-. r4 | % 8
  \break
  \mark \default aes,4-.\mp r4 aes,4-. r4 | % 9
  aes,4-. r8 aes,4-. r8 r4 | % 10
  ees,4-. r4 ees,4-. r4 | % 11
  aes,4-. r4 aes,4-. r4 | % 12
  aes,4-.\< r4 aes,4-. r4 | % 13
  aes,4-. r8 aes,4-. r8 r4 | % 14
  aes,4-. r4 aes,4-. r4 | % 15
  aes,4-.\! r4 aes,4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 114 \mark \default f,4-.\f r4 f,4-. r4 | % 17
  c4-. r8 c4-. r8 r4 | % 18
  f,4-. r4 f,4-. r4 | % 19
  f,4-. r4 f,4-. r4 | % 20
  f,4-.\< r4 f,4-. r4 | % 21
  f,4-. r8 f,4-. r8 r4 | % 22
  f,4-. r4 f,4-. r4 | % 23
  c4-.\! r4 c4-. r4 | % 24
  \break
  \mark \default f,4-.\mf r4 f,4-. r4 | % 25
  f,4-. r8 f,4-. r8 r4 | % 26
  c4-. r4 c4-. r4 | % 27
  c4-. r4 c4-. r4 | % 28
  f,4-.\> r4 f,4-. r4 | % 29
  f,4-. r8 f,4-. r8 r4 | % 30
  c4-.^\markup { \italic "rit." } r4 c4-. r4 | % 31
  f,4-.\!\mp r4 f,4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 61" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 61" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 6/8 \tempo "Allegro" 4. = 70 \mark \default aes,4.--\mf r4. | % 1
  ees,4.-- r4. | % 2
  aes,4.-- aes,4.-- | % 3
  aes,4.-- r4. | % 4
  aes,4.-- r4. | % 5
  ees,4.-- r4. | % 6
  ees,4.-- ees,4.-- | % 7
  aes,4.-- r4. | % 8
  \break
  \mark \default aes,2.--\mp | % 9
  R1*6/8 | % 10
  ees,2.-- | % 11
  R1*6/8 | % 12
  aes,2.--\< | % 13
  R1*6/8 | % 14
  aes,2.-- | % 15
  ees,2.--\! | % 16
  \break
  \mark \default aes,4.--\f r4. | % 17
  ees,4.-- r4. | % 18
  aes,4.-- aes,4.-- | % 19
  aes,4.-- r4. | % 20
  ees,4.--\< r4. | % 21
  aes,4.-- r4. | % 22
  aes,4.-- aes,4.-- | % 23
  ees,4.--\! r4. | % 24
  \break
  \mark \default ees,4.--\mf r4. | % 25
  aes,4.-- r4. | % 26
  aes,4.-- aes,4.-- | % 27
  ees,4.-- r4. | % 28
  aes,4.--\> r4. | % 29
  aes,4.-- r4. | % 30
  ees,4.--^\markup { \italic "rit." } ees,4.-- | % 31
  aes,4.--\!\mp r4. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 62" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 3/4 \tempo "Tempo di valse" 4 = 108 \mark \default c4-.\mp r4 r4 | % 1
  c4-. r4 r4 | % 2
  c4-. r4 c4-. | % 3
  g,4-. r4 r4 | % 4
  c4-. r4 r4 | % 5
  c4-. r4 r4 | % 6
  g,4-. r4 g,4-. | % 7
  c4-. r4 r4 | % 8
  \break
  \mark \default c4-.\mf r4 r4 | % 9
  c4-. r4 r4 | % 10
  g,4-. r4 g,4-. | % 11
  g,4-. r4 r4 | % 12
  c4-.\< r4 r4 | % 13
  c4-. r4 r4 | % 14
  c4-. r4 c4-. | % 15
  g,4-.\! r4 r4 | % 16
  \break
  \tempo "Più mosso" 4 = 116 \mark \default c4-.\f r4 r4 | % 17
  c4-. r4 r4 | % 18
  g,4-. r4 g,4-. | % 19
  c4-. r4 r4 | % 20
  c4-.\< r4 r4 | % 21
  g,4-. r4 r4 | % 22
  c4-. r4 c4-. | % 23
  g,4-.\! r4 r4 | % 24
  \break
  \mark \default g,2.--\mf | % 25
  R1*3/4 | % 26
  c2.-- | % 27
  R1*3/4 | % 28
  c2.--\> | % 29
  R1*3/4 | % 30
  g,2.--^\markup { \italic "rit." } | % 31
  c2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 63" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 63" opus = "Play the ground bass with the tuba and basses: tonic and dominant, even and warm. You are part of the foundation." } \new Staff { \clef bass \compressMMRests { \time 3/4 \tempo "Adagio" 4 = 60 \mark \default bes,2.--\p | % 1
  R1*3/4 | % 2
  bes,2.-- | % 3
  R1*3/4 | % 4
  bes,2.-- | % 5
  R1*3/4 | % 6
  bes,2.-- | % 7
  f,2.-- | % 8
  \break
  \mark \default bes,2.--\mp | % 9
  R1*3/4 | % 10
  bes,2.-- | % 11
  R1*3/4 | % 12
  bes,2.--\< | % 13
  R1*3/4 | % 14
  bes,2.-- | % 15
  f,2.--\! | % 16
  \break
  \mark \default bes,2.--\mf | % 17
  R1*3/4 | % 18
  bes,2.-- | % 19
  R1*3/4 | % 20
  bes,2.--\< | % 21
  R1*3/4 | % 22
  bes,2.-- | % 23
  f,2.--\! | % 24
  \break
  \mark \default bes,2.--\f | % 25
  R1*3/4 | % 26
  bes,2.-- | % 27
  R1*3/4 | % 28
  bes,2.--\> | % 29
  R1*3/4 | % 30
  f,2.--^\markup { \italic "rit." } | % 31
  bes,2.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 64" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Bossa nova" 4 = 104 \mark \default c4.--\mf c8-. r2 | % 1
  c4.-- c8-. c4.-- r8 | % 2
  g,4.-- g,8-. r2 | % 3
  c4.-- c8-. c4.-- r8 | % 4
  g,4.-- g,8-. r2 | % 5
  c4.-- c8-. c4.-- r8 | % 6
  g,4.-- g,8-. r2 | % 7
  c4.-- c8-. c4.-- r8 | % 8
  \break
  \mark \default g,4.--\mp g,8-. r2 | % 9
  d4.-- d8-. d4.-- r8 | % 10
  g,4.-- g,8-. r2 | % 11
  g,4.-- g,8-. g,4.-- r8 | % 12
  g,4.--\< g,8-. r2 | % 13
  g,4.-- g,8-. g,4.-- r8 | % 14
  g,4.-- g,8-. r2 | % 15
  g,4.--\! g,8-. g,4.-- r8 | % 16
  \break
  \tempo "Più mosso" 4 = 112 \mark \default c4.--\mf c8-. r2 | % 17
  c4.-- c8-. c4.-- r8 | % 18
  g,4.-- g,8-. r2 | % 19
  c4.-- c8-. c4.-- r8 | % 20
  c4.--\< c8-. r2 | % 21
  g,4.-- g,8-. g,4.-- r8 | % 22
  c4.-- c8-. r2 | % 23
  g,4.--\! g,8-. g,4.-- r8 | % 24
  \break
  \mark \default c4.--\f c8-. r2 | % 25
  c4.-- c8-. c4.-- r8 | % 26
  g,4.-- g,8-. r2 | % 27
  c4.-- c8-. c4.-- r8 | % 28
  c4.--\> c8-. r2 | % 29
  c4.-- c8-. c4.-- r8 | % 30
  g,4.--^\markup { \italic "rit." } g,8-. r2 | % 31
  c4.--\!\mp c8-. c4.-- r8 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 65" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 65" opus = "Support the bass line with tonic and dominant notes on the strong beats; keep the sound clear so the tune entries are heard." } \new Staff { \clef bass \compressMMRests { \time 2/2 \tempo "Allegretto" 4 = 98 \mark \default g,1--\mp | % 1
  R1*2/2 | % 2
  g,1-- | % 3
  R1*2/2 | % 4
  g,1-- | % 5
  R1*2/2 | % 6
  g,1-- | % 7
  d1-- | % 8
  \break
  \mark \default g,1-- | % 9
  R1*2/2 | % 10
  g,1-- | % 11
  R1*2/2 | % 12
  g,1--\< | % 13
  R1*2/2 | % 14
  g,1-- | % 15
  d1--\! | % 16
  \break
  \mark \default g,1--\mf | % 17
  R1*2/2 | % 18
  g,1-- | % 19
  R1*2/2 | % 20
  g,1--\< | % 21
  R1*2/2 | % 22
  g,1-- | % 23
  d1--\! | % 24
  \break
  \mark \default g,1--\f | % 25
  R1*2/2 | % 26
  g,1-- | % 27
  R1*2/2 | % 28
  g,1--\> | % 29
  R1*2/2 | % 30
  d1--^\markup { \italic "rit." } | % 31
  g,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 66" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Medium swing" 4 = 124 \mark \default a,4-.\mf r4 a,4-. r4 | % 1
  e,4-. r8 e,4-. r8 r4 | % 2
  a,4-. r4 a,4-. r4 | % 3
  a,4-. r4 a,4-. r4 | % 4
  a,4-. r4 a,4-. r4 | % 5
  e,4-. r8 e,4-. r8 r4 | % 6
  e,4-. r4 e,4-. r4 | % 7
  a,4-. r4 a,4-. r4 | % 8
  \break
  \mark \default a,4-.\mp r4 a,4-. r4 | % 9
  a,4-. r8 a,4-. r8 r4 | % 10
  e,4-. r4 e,4-. r4 | % 11
  a,4-. r4 a,4-. r4 | % 12
  a,4-.\< r4 a,4-. r4 | % 13
  a,4-. r8 a,4-. r8 r4 | % 14
  a,4-. r4 a,4-. r4 | % 15
  e,4-.\! r4 e,4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 133 \mark \default a,4-.\f r4 a,4-. r4 | % 17
  a,4-. r8 a,4-. r8 r4 | % 18
  e,4-. r4 e,4-. r4 | % 19
  a,4-. r4 a,4-. r4 | % 20
  e,4-.\< r4 e,4-. r4 | % 21
  a,4-. r8 a,4-. r8 r4 | % 22
  a,4-. r4 a,4-. r4 | % 23
  e,4-.\! r4 e,4-. r4 | % 24
  \break
  \mark \default a,4-.\mf r4 a,4-. r4 | % 25
  a,4-. r8 a,4-. r8 r4 | % 26
  e,4-. r4 e,4-. r4 | % 27
  a,4-. r4 a,4-. r4 | % 28
  a,4-.\> r4 a,4-. r4 | % 29
  a,4-. r8 a,4-. r8 r4 | % 30
  e,4-.^\markup { \italic "rit." } r4 e,4-. r4 | % 31
  a,4-.\!\mp r4 a,4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 67" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 67" opus = "Short, dry strokes on the beat, tonic or dominant, doubling the bass line. Damp each note so it does not blur." } \new Staff { \clef bass \compressMMRests { \time 2/4 \tempo "Alla marcia" 4 = 100 \mark \default f,4-.\mf f,4-. | % 1
  f,4.-. f,8-. | % 2
  c4-. c4-. | % 3
  f,4-. f,4-. | % 4
  f,4-. f,4-. | % 5
  f,4.-. f,8-. | % 6
  c4-. c4-. | % 7
  f,4-. f,4-. | % 8
  \break
  \mark \default c4-.\f c4-. | % 9
  c4.-. c8-. | % 10
  c4-. c4-. | % 11
  c4-. c4-. | % 12
  c4-.\< c4-. | % 13
  c4.-. c8-. | % 14
  c4-. c4-. | % 15
  c4-.\! c4-. | % 16
  \break
  \mark \default f,4-. f,4-. | % 17
  f,4.-. f,8-. | % 18
  c4-. c4-. | % 19
  f,4-. f,4-. | % 20
  c4-.\< c4-. | % 21
  f,4.-. f,8-. | % 22
  f,4-. f,4-. | % 23
  c4-.\! c4-. | % 24
  \break
  \mark \default c4-.\ff c4-. | % 25
  c4.-. c8-. | % 26
  f,4-. f,4-. | % 27
  f,4-. f,4-. | % 28
  f,4-.\> f,4-. | % 29
  f,4.-. f,8-. | % 30
  c4-.^\markup { \italic "rit." } c4-. | % 31
  f,4-.\!\mp f,4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 68" opus = "Play the ground bass with the tuba and basses: tonic and dominant, even and warm. You are part of the foundation." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Moderato" 4 = 64 \mark \default g,1--\p | % 1
  R1*4/4 | % 2
  g,1-- | % 3
  R1*4/4 | % 4
  g,1-- | % 5
  R1*4/4 | % 6
  g,1-- | % 7
  d1-- | % 8
  \break
  \mark \default g,1--\mp | % 9
  R1*4/4 | % 10
  g,1-- | % 11
  R1*4/4 | % 12
  g,1--\< | % 13
  R1*4/4 | % 14
  g,1-- | % 15
  d1--\! | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default g,1--\mf | % 17
  R1*4/4 | % 18
  g,1-- | % 19
  R1*4/4 | % 20
  g,1--\< | % 21
  R1*4/4 | % 22
  g,1-- | % 23
  d1--\! | % 24
  \break
  \mark \default g,1--\f | % 25
  R1*4/4 | % 26
  g,1-- | % 27
  R1*4/4 | % 28
  g,1--\> | % 29
  R1*4/4 | % 30
  d1--^\markup { \italic "rit." } | % 31
  g,1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 69" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 69" opus = "Support the bass line with tonic and dominant notes on the strong beats; keep the sound clear so the tune entries are heard." } \new Staff { \clef bass \compressMMRests { \time 2/2 \tempo "Moderato" 4 = 100 \mark \default e,1--\mp | % 1
  R1*2/2 | % 2
  e,1-- | % 3
  R1*2/2 | % 4
  e,1-- | % 5
  R1*2/2 | % 6
  e,1-- | % 7
  b,1-- | % 8
  \break
  \mark \default e,1-- | % 9
  R1*2/2 | % 10
  e,1-- | % 11
  R1*2/2 | % 12
  e,1--\< | % 13
  R1*2/2 | % 14
  e,1-- | % 15
  b,1--\! | % 16
  \break
  \mark \default e,1--\mf | % 17
  R1*2/2 | % 18
  e,1-- | % 19
  R1*2/2 | % 20
  e,1--\< | % 21
  R1*2/2 | % 22
  e,1-- | % 23
  b,1--\! | % 24
  \break
  \mark \default e,1--\f | % 25
  R1*2/2 | % 26
  e,1-- | % 27
  R1*2/2 | % 28
  e,1--\> | % 29
  R1*2/2 | % 30
  b,1--^\markup { \italic "rit." } | % 31
  e,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 70" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 3/4 \tempo "Moderato waltz" 4 = 116 \mark \default ees,4-.\mp r4 r4 | % 1
  ees,4-. r4 r4 | % 2
  ees,4-. r4 ees,4-. | % 3
  ees,4-. r4 r4 | % 4
  ees,4-. r4 r4 | % 5
  ees,4-. r4 r4 | % 6
  bes,4-. r4 bes,4-. | % 7
  ees,4-. r4 r4 | % 8
  \break
  \mark \default bes,4-.\mf r4 r4 | % 9
  bes,4-. r4 r4 | % 10
  bes,4-. r4 bes,4-. | % 11
  f,4-. r4 r4 | % 12
  bes,4-.\< r4 r4 | % 13
  bes,4-. r4 r4 | % 14
  bes,4-. r4 bes,4-. | % 15
  bes,4-.\! r4 r4 | % 16
  \break
  \tempo "Più mosso" 4 = 125 \mark \default ees,4-.\f r4 r4 | % 17
  ees,4-. r4 r4 | % 18
  ees,4-. r4 ees,4-. | % 19
  bes,4-. r4 r4 | % 20
  ees,4-.\< r4 r4 | % 21
  ees,4-. r4 r4 | % 22
  ees,4-. r4 ees,4-. | % 23
  bes,4-.\! r4 r4 | % 24
  \break
  \mark \default ees,2.--\mf | % 25
  R1*3/4 | % 26
  ees,2.-- | % 27
  R1*3/4 | % 28
  ees,2.--\> | % 29
  R1*3/4 | % 30
  bes,2.--^\markup { \italic "rit." } | % 31
  ees,2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 71" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 71" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Rhumba" 4 = 102 \mark \default g,4.--\mf g,8-. r2 | % 1
  g,4.-- g,8-. g,4.-- r8 | % 2
  g,4.-- g,8-. r2 | % 3
  g,4.-- g,8-. g,4.-- r8 | % 4
  d4.-- d8-. r2 | % 5
  g,4.-- g,8-. g,4.-- r8 | % 6
  d4.-- d8-. r2 | % 7
  g,4.-- g,8-. g,4.-- r8 | % 8
  \break
  \mark \default g,4.--\mp g,8-. r2 | % 9
  g,4.-- g,8-. g,4.-- r8 | % 10
  d4.-- d8-. r2 | % 11
  g,4.-- g,8-. g,4.-- r8 | % 12
  g,4.--\< g,8-. r2 | % 13
  g,4.-- g,8-. g,4.-- r8 | % 14
  g,4.-- g,8-. r2 | % 15
  d4.--\! d8-. d4.-- r8 | % 16
  \break
  \mark \default g,4.--\mf g,8-. r2 | % 17
  g,4.-- g,8-. g,4.-- r8 | % 18
  d4.-- d8-. r2 | % 19
  g,4.-- g,8-. g,4.-- r8 | % 20
  d4.--\< d8-. r2 | % 21
  g,4.-- g,8-. g,4.-- r8 | % 22
  g,4.-- g,8-. r2 | % 23
  d4.--\! d8-. d4.-- r8 | % 24
  \break
  \mark \default g,4.--\f g,8-. r2 | % 25
  g,4.-- g,8-. g,4.-- r8 | % 26
  g,4.-- g,8-. r2 | % 27
  g,4.-- g,8-. g,4.-- r8 | % 28
  g,4.--\> g,8-. r2 | % 29
  g,4.-- g,8-. g,4.-- r8 | % 30
  d4.--^\markup { \italic "rit." } d8-. r2 | % 31
  g,4.--\!\mp g,8-. g,4.-- r8 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 72" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Driving rock" 4 = 126 \mark \default e,4-.\mf r4 e,4-. r4 | % 1
  e,4-. r4 e,4-. r4 | % 2
  e,4-. r4 e,4-. r4 | % 3
  b,4-. r4 b,4-. r4 | % 4
  e,4-. r4 e,4-. r4 | % 5
  e,4-. r4 e,4-. r4 | % 6
  b,4-. r4 b,4-. r4 | % 7
  e,4-. r4 e,4-. r4 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 126 \mark \default e,4-.\mp r4 r4 | % 9
  b,4-. r4 r4 | % 10
  e,4-. r4 e,4-. | % 11
  e,4-. r4 r4 | % 12
  b,4-.\< r4 r4 | % 13
  e,4-. r4 r4 | % 14
  e,4-. r4 e,4-. | % 15
  b,4-.\! r4 r4 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 136 \mark \default e,4-.\f r4 e,4-. r4 | % 17
  e,4-. r4 e,4-. r4 | % 18
  b,4-. r4 b,4-. r4 | % 19
  e,4-. r4 e,4-. r4 | % 20
  e,4-.\< r4 e,4-. r4 | % 21
  b,4-. r4 b,4-. r4 | % 22
  e,4-. r4 e,4-. r4 | % 23
  b,4-.\! r4 b,4-. r4 | % 24
  \break
  \mark \default e,4-.\ff r4 e,4-. r4 | % 25
  b,4-. r4 b,4-. r4 | % 26
  e,4-. r4 e,4-. r4 | % 27
  e,4-. r4 e,4-. r4 | % 28
  e,4-.\> r4 e,4-. r4 | % 29
  e,4-. r4 e,4-. r4 | % 30
  b,4-.^\markup { \italic "rit." } r4 b,4-. r4 | % 31
  e,4-.\!\mp r4 e,4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 73" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 73" opus = "Play the ground bass with the tuba and basses: tonic and dominant, even and warm. You are part of the foundation." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Andante" 4 = 62 \mark \default bes,1--\p | % 1
  R1*4/4 | % 2
  bes,1-- | % 3
  R1*4/4 | % 4
  bes,1-- | % 5
  R1*4/4 | % 6
  bes,1-- | % 7
  f,1-- | % 8
  \break
  \mark \default bes,1--\mp | % 9
  R1*4/4 | % 10
  bes,1-- | % 11
  R1*4/4 | % 12
  bes,1--\< | % 13
  R1*4/4 | % 14
  bes,1-- | % 15
  f,1--\! | % 16
  \break
  \mark \default bes,1--\mf | % 17
  R1*4/4 | % 18
  bes,1-- | % 19
  R1*4/4 | % 20
  bes,1--\< | % 21
  R1*4/4 | % 22
  bes,1-- | % 23
  f,1--\! | % 24
  \break
  \mark \default bes,1--\f | % 25
  R1*4/4 | % 26
  bes,1-- | % 27
  R1*4/4 | % 28
  bes,1--\> | % 29
  R1*4/4 | % 30
  f,1--^\markup { \italic "rit." } | % 31
  bes,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 74" opus = "Short, dry strokes on the beat, tonic or dominant, doubling the bass line. Damp each note so it does not blur." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Tempo di marcia" 4 = 112 \mark \default c2-.\mf c2-. | % 1
  c2.-. c4-. | % 2
  c2-. c2-. | % 3
  c2-. c2-. | % 4
  g,2-. g,2-. | % 5
  c2.-. c4-. | % 6
  g,2-. g,2-. | % 7
  c2-. c2-. | % 8
  \break
  \mark \default g,2-.\f g,2-. | % 9
  d2.-. d4-. | % 10
  g,2-. g,2-. | % 11
  g,2-. g,2-. | % 12
  g,2-.\< g,2-. | % 13
  g,2.-. g,4-. | % 14
  g,2-. g,2-. | % 15
  g,2-.\! g,2-. | % 16
  \break
  \tempo "Più mosso" 4 = 120 \mark \default c2-. c2-. | % 17
  c2.-. c4-. | % 18
  g,2-. g,2-. | % 19
  g,2-. g,2-. | % 20
  c2-.\< c2-. | % 21
  g,2.-. g,4-. | % 22
  c2-. c2-. | % 23
  g,2-.\! g,2-. | % 24
  \break
  \mark \default c2-.\ff c2-. | % 25
  c2.-. c4-. | % 26
  c2-. c2-. | % 27
  c2-. c2-. | % 28
  c2-.\> c2-. | % 29
  c2.-. c4-. | % 30
  g,2-.^\markup { \italic "rit." } g,2-. | % 31
  c2-.\!\mp c2-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 75" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 75" opus = "Support the bass line with tonic and dominant notes on the strong beats; keep the sound clear so the tune entries are heard." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Moderato" 4 = 88 \mark \default g,1--\mp | % 1
  R1*4/4 | % 2
  g,1-- | % 3
  R1*4/4 | % 4
  g,1-- | % 5
  R1*4/4 | % 6
  g,1-- | % 7
  d1-- | % 8
  \break
  \mark \default g,1-- | % 9
  R1*4/4 | % 10
  g,1-- | % 11
  R1*4/4 | % 12
  g,1--\< | % 13
  R1*4/4 | % 14
  g,1-- | % 15
  d1--\! | % 16
  \break
  \mark \default g,1--\mf | % 17
  R1*4/4 | % 18
  g,1-- | % 19
  R1*4/4 | % 20
  g,1--\< | % 21
  R1*4/4 | % 22
  g,1-- | % 23
  d1--\! | % 24
  \break
  \mark \default g,1--\f | % 25
  R1*4/4 | % 26
  g,1-- | % 27
  R1*4/4 | % 28
  g,1--\> | % 29
  R1*4/4 | % 30
  d1--^\markup { \italic "rit." } | % 31
  g,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 76" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 3/4 \tempo "Moderato waltz" 4 = 116 \mark \default a,4-.\mp r4 r4 | % 1
  e,4-. r4 r4 | % 2
  a,4-. r4 a,4-. | % 3
  a,4-. r4 r4 | % 4
  a,4-. r4 r4 | % 5
  e,4-. r4 r4 | % 6
  e,4-. r4 e,4-. | % 7
  a,4-. r4 r4 | % 8
  \break
  \mark \default e,4-.\mf r4 r4 | % 9
  a,4-. r4 r4 | % 10
  a,4-. r4 a,4-. | % 11
  e,4-. r4 r4 | % 12
  a,4-.\< r4 r4 | % 13
  a,4-. r4 r4 | % 14
  a,4-. r4 a,4-. | % 15
  e,4-.\! r4 r4 | % 16
  \break
  \tempo "Più mosso" 4 = 125 \mark \default a,4-.\f r4 r4 | % 17
  a,4-. r4 r4 | % 18
  e,4-. r4 e,4-. | % 19
  a,4-. r4 r4 | % 20
  e,4-.\< r4 r4 | % 21
  a,4-. r4 r4 | % 22
  a,4-. r4 a,4-. | % 23
  e,4-.\! r4 r4 | % 24
  \break
  \mark \default a,2.--\mf | % 25
  R1*3/4 | % 26
  a,2.-- | % 27
  R1*3/4 | % 28
  a,2.--\> | % 29
  R1*3/4 | % 30
  e,2.--^\markup { \italic "rit." } | % 31
  a,2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 77" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 77" opus = "Strong strokes on the first note of each bar and a rolled-sounding build into the finish, tonic or dominant. Play with the brass." } \new Staff { \clef bass \compressMMRests { \time 2/2 \tempo "Moderato" 2 = 52 \mark \default ees,1--\f | % 1
  R1*2/2 | % 2
  ees,1-- | % 3
  R1*2/2 | % 4
  ees,1-- | % 5
  R1*2/2 | % 6
  bes,1-- | % 7
  ees,1-- | % 8
  \break
  \mark \default bes,1--\mp | % 9
  R1*2/2 | % 10
  f,1-- | % 11
  R1*2/2 | % 12
  bes,1--\< | % 13
  R1*2/2 | % 14
  bes,1-- | % 15
  bes,1--\! | % 16
  \break
  \mark \default ees,1--\f | % 17
  R1*2/2 | % 18
  bes,1-- | % 19
  R1*2/2 | % 20
  bes,1--\< | % 21
  R1*2/2 | % 22
  ees,1-- | % 23
  bes,1--\! | % 24
  \break
  \mark \default ees,2-.\ff ees,2-. | % 25
  ees,2.-. ees,4-. | % 26
  ees,2-. ees,2-. | % 27
  ees,2-. ees,2-. | % 28
  ees,2-.\> ees,2-. | % 29
  ees,2.-. ees,4-. | % 30
  bes,2-.^\markup { \italic "rit." } bes,2-. | % 31
  ees,2-.\!\mp ees,2-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 78" opus = "Play the ground bass with the tuba and basses: tonic and dominant, even and warm. You are part of the foundation." } \new Staff { \clef bass \compressMMRests { \time 3/4 \tempo "Adagio" 4 = 58 \mark \default aes,2.--\p | % 1
  R1*3/4 | % 2
  aes,2.-- | % 3
  R1*3/4 | % 4
  aes,2.-- | % 5
  R1*3/4 | % 6
  aes,2.-- | % 7
  ees,2.-- | % 8
  \break
  \mark \default aes,2.--\mp | % 9
  R1*3/4 | % 10
  aes,2.-- | % 11
  R1*3/4 | % 12
  aes,2.--\< | % 13
  R1*3/4 | % 14
  aes,2.-- | % 15
  ees,2.--\! | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default aes,2.--\mf | % 17
  R1*3/4 | % 18
  aes,2.-- | % 19
  R1*3/4 | % 20
  aes,2.--\< | % 21
  R1*3/4 | % 22
  aes,2.-- | % 23
  ees,2.--\! | % 24
  \break
  \mark \default aes,2.--\f | % 25
  R1*3/4 | % 26
  aes,2.-- | % 27
  R1*3/4 | % 28
  aes,2.--\> | % 29
  R1*3/4 | % 30
  ees,2.--^\markup { \italic "rit." } | % 31
  aes,2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 79" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 79" opus = "Support the bass line with tonic and dominant notes on the strong beats; keep the sound clear so the tune entries are heard." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Allegro" 4 = 90 \mark \default c1--\mp | % 1
  R1*4/4 | % 2
  c1-- | % 3
  R1*4/4 | % 4
  c1-- | % 5
  R1*4/4 | % 6
  c1-- | % 7
  g,1-- | % 8
  \break
  \mark \default c1-- | % 9
  R1*4/4 | % 10
  c1-- | % 11
  R1*4/4 | % 12
  c1--\< | % 13
  R1*4/4 | % 14
  c1-- | % 15
  g,1--\! | % 16
  \break
  \mark \default c1--\mf | % 17
  R1*4/4 | % 18
  c1-- | % 19
  R1*4/4 | % 20
  c1--\< | % 21
  R1*4/4 | % 22
  c1-- | % 23
  g,1--\! | % 24
  \break
  \mark \default c1--\f | % 25
  R1*4/4 | % 26
  c1-- | % 27
  R1*4/4 | % 28
  c1--\> | % 29
  R1*4/4 | % 30
  g,1--^\markup { \italic "rit." } | % 31
  c1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 80" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Straight eighths" 4 = 126 \mark \default d4-.\mf r4 d4-. r4 | % 1
  a,4-. r4 a,4-. r4 | % 2
  d4-. r4 d4-. r4 | % 3
  d4-. r4 d4-. r4 | % 4
  d4-. r4 d4-. r4 | % 5
  a,4-. r4 a,4-. r4 | % 6
  a,4-. r4 a,4-. r4 | % 7
  d4-. r4 d4-. r4 | % 8
  \break
  \mark \default c4-.\mp r4 c4-. r4 | % 9
  f,4-. r4 f,4-. r4 | % 10
  f,4-. r4 f,4-. r4 | % 11
  c4-. r4 c4-. r4 | % 12
  f,4-.\< r4 f,4-. r4 | % 13
  f,4-. r4 f,4-. r4 | % 14
  f,4-. r4 f,4-. r4 | % 15
  f,4-.\! r4 f,4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 136 \mark \default d4-.\f r4 d4-. r4 | % 17
  d4-. r4 d4-. r4 | % 18
  a,4-. r4 a,4-. r4 | % 19
  d4-. r4 d4-. r4 | % 20
  d4-.\< r4 d4-. r4 | % 21
  d4-. r4 d4-. r4 | % 22
  d4-. r4 d4-. r4 | % 23
  a,4-.\! r4 a,4-. r4 | % 24
  \break
  \mark \default d4-.\ff r4 d4-. r4 | % 25
  d4-. r4 d4-. r4 | % 26
  d4-. r4 d4-. r4 | % 27
  a,4-. r4 a,4-. r4 | % 28
  d4-.\> r4 d4-. r4 | % 29
  d4-. r4 d4-. r4 | % 30
  a,4-.^\markup { \italic "rit." } r4 a,4-. r4 | % 31
  d4-.\!\mp r4 d4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 81" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 81" opus = "Short, dry strokes on the beat, tonic or dominant, doubling the bass line. Damp each note so it does not blur." } \new Staff { \clef bass \compressMMRests { \time 2/2 \tempo "March" 4 = 108 \mark \default c2-.\mf c2-. | % 1
  c2.-. c4-. | % 2
  c2-. c2-. | % 3
  c2-. c2-. | % 4
  g,2-. g,2-. | % 5
  c2.-. c4-. | % 6
  g,2-. g,2-. | % 7
  c2-. c2-. | % 8
  \break
  \mark \default ees,2-.\f ees,2-. | % 9
  ees,2.-. ees,4-. | % 10
  bes,2-. bes,2-. | % 11
  ees,2-. ees,2-. | % 12
  bes,2-.\< bes,2-. | % 13
  ees,2.-. ees,4-. | % 14
  ees,2-. ees,2-. | % 15
  ees,2-.\! ees,2-. | % 16
  \break
  \mark \default g,2-. g,2-. | % 17
  c2.-. c4-. | % 18
  g,2-. g,2-. | % 19
  c2-. c2-. | % 20
  c2-.\< c2-. | % 21
  c2.-. c4-. | % 22
  c2-. c2-. | % 23
  g,2-.\! g,2-. | % 24
  \break
  \mark \default c2-.\ff c2-. | % 25
  g,2.-. g,4-. | % 26
  c2-. c2-. | % 27
  c2-. c2-. | % 28
  c2-.\> c2-. | % 29
  c2.-. c4-. | % 30
  g,2-.^\markup { \italic "rit." } g,2-. | % 31
  c2-.\!\mp c2-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 82" opus = "Light, short strokes locked with the bass line; the off-beats belong to the others." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Allegro moderato" 4 = 100 \mark \default d1--\mf | % 1
  R1*4/4 | % 2
  d1-- | % 3
  R1*4/4 | % 4
  d1-- | % 5
  R1*4/4 | % 6
  a,1-- | % 7
  d1-- | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 100 \mark \default a,4-.\mp r4 r4 | % 9
  d4-. r4 r4 | % 10
  d4-. r4 d4-. | % 11
  a,4-. r4 r4 | % 12
  d4-.\< r4 r4 | % 13
  d4-. r4 r4 | % 14
  d4-. r4 d4-. | % 15
  a,4-.\! r4 r4 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 108 \mark \default d1--\mf | % 17
  R1*4/4 | % 18
  a,1-- | % 19
  R1*4/4 | % 20
  d1--\< | % 21
  R1*4/4 | % 22
  d1-- | % 23
  a,1--\! | % 24
  \break
  \mark \default d1--\f | % 25
  R1*4/4 | % 26
  d1-- | % 27
  R1*4/4 | % 28
  d1--\> | % 29
  R1*4/4 | % 30
  a,1--^\markup { \italic "rit." } | % 31
  d1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 83" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 83" opus = "Play the ground bass with the tuba and basses: tonic and dominant, even and warm. You are part of the foundation." } \new Staff { \clef bass \compressMMRests { \time 3/4 \tempo "Moderato" 4 = 60 \mark \default f,2.--\p | % 1
  R1*3/4 | % 2
  f,2.-- | % 3
  R1*3/4 | % 4
  f,2.-- | % 5
  R1*3/4 | % 6
  f,2.-- | % 7
  c2.-- | % 8
  \break
  \mark \default f,2.--\mp | % 9
  R1*3/4 | % 10
  f,2.-- | % 11
  R1*3/4 | % 12
  f,2.--\< | % 13
  R1*3/4 | % 14
  f,2.-- | % 15
  c2.--\! | % 16
  \break
  \mark \default f,2.--\mf | % 17
  R1*3/4 | % 18
  f,2.-- | % 19
  R1*3/4 | % 20
  f,2.--\< | % 21
  R1*3/4 | % 22
  f,2.-- | % 23
  c2.--\! | % 24
  \break
  \mark \default f,2.--\f | % 25
  R1*3/4 | % 26
  f,2.-- | % 27
  R1*3/4 | % 28
  f,2.--\> | % 29
  R1*3/4 | % 30
  c2.--^\markup { \italic "rit." } | % 31
  f,2.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 84" opus = "Strong strokes on the first note of each bar and a rolled-sounding build into the finish, tonic or dominant. Play with the brass." } \new Staff { \clef bass \compressMMRests { \time 2/2 \tempo "Maestoso" 2 = 52 \mark \default d,1--\f | % 1
  R1*2/2 | % 2
  d,1-- | % 3
  R1*2/2 | % 4
  d,1-- | % 5
  R1*2/2 | % 6
  a,1-- | % 7
  d,1-- | % 8
  \break
  \mark \default a,1--\mp | % 9
  R1*2/2 | % 10
  a,1-- | % 11
  R1*2/2 | % 12
  a,1--\< | % 13
  R1*2/2 | % 14
  a,1-- | % 15
  a,1--\! | % 16
  \break
  \tempo "Più mosso" 2 = 56 \mark \default d,1--\f | % 17
  R1*2/2 | % 18
  d,1-- | % 19
  R1*2/2 | % 20
  a,1--\< | % 21
  R1*2/2 | % 22
  d,1-- | % 23
  a,1--\! | % 24
  \break
  \mark \default d,2-.\ff d,2-. | % 25
  d,2.-. d,4-. | % 26
  d,2-. d,2-. | % 27
  a,2-. a,2-. | % 28
  d,2-.\> d,2-. | % 29
  d,2.-. d,4-. | % 30
  a,2-.^\markup { \italic "rit." } a,2-. | % 31
  d,2-.\!\mp d,2-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 85" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 85" opus = "Support the bass line with tonic and dominant notes on the strong beats; keep the sound clear so the tune entries are heard." } \new Staff { \clef bass \compressMMRests { \time 2/2 \tempo "Allegro" 4 = 92 \mark \default e,1--\mp | % 1
  R1*2/2 | % 2
  e,1-- | % 3
  R1*2/2 | % 4
  e,1-- | % 5
  R1*2/2 | % 6
  e,1-- | % 7
  b,1-- | % 8
  \break
  \mark \default e,1-- | % 9
  R1*2/2 | % 10
  e,1-- | % 11
  R1*2/2 | % 12
  e,1--\< | % 13
  R1*2/2 | % 14
  e,1-- | % 15
  b,1--\! | % 16
  \break
  \mark \default e,1--\mf | % 17
  R1*2/2 | % 18
  e,1-- | % 19
  R1*2/2 | % 20
  e,1--\< | % 21
  R1*2/2 | % 22
  e,1-- | % 23
  b,1--\! | % 24
  \break
  \mark \default e,1--\f | % 25
  R1*2/2 | % 26
  e,1-- | % 27
  R1*2/2 | % 28
  e,1--\> | % 29
  R1*2/2 | % 30
  b,1--^\markup { \italic "rit." } | % 31
  e,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 86" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Rhumba" 4 = 114 \mark \default bes,4.--\mf bes,8-. r2 | % 1
  bes,4.-- bes,8-. bes,4.-- r8 | % 2
  f,4.-- f,8-. r2 | % 3
  f,4.-- f,8-. f,4.-- r8 | % 4
  bes,4.-- bes,8-. r2 | % 5
  bes,4.-- bes,8-. bes,4.-- r8 | % 6
  f,4.-- f,8-. r2 | % 7
  bes,4.-- bes,8-. bes,4.-- r8 | % 8
  \break
  \mark \default bes,4.--\mp bes,8-. r2 | % 9
  f,4.-- f,8-. f,4.-- r8 | % 10
  bes,4.-- bes,8-. r2 | % 11
  bes,4.-- bes,8-. bes,4.-- r8 | % 12
  f,4.--\< f,8-. r2 | % 13
  bes,4.-- bes,8-. bes,4.-- r8 | % 14
  bes,4.-- bes,8-. r2 | % 15
  f,4.--\! f,8-. f,4.-- r8 | % 16
  \break
  \tempo "Più mosso" 4 = 123 \mark \default bes,4.--\mf bes,8-. r2 | % 17
  bes,4.-- bes,8-. bes,4.-- r8 | % 18
  f,4.-- f,8-. r2 | % 19
  f,4.-- f,8-. f,4.-- r8 | % 20
  bes,4.--\< bes,8-. r2 | % 21
  bes,4.-- bes,8-. bes,4.-- r8 | % 22
  bes,4.-- bes,8-. r2 | % 23
  f,4.--\! f,8-. f,4.-- r8 | % 24
  \break
  \mark \default bes,4.--\f bes,8-. r2 | % 25
  bes,4.-- bes,8-. bes,4.-- r8 | % 26
  f,4.-- f,8-. r2 | % 27
  bes,4.-- bes,8-. bes,4.-- r8 | % 28
  bes,4.--\> bes,8-. r2 | % 29
  bes,4.-- bes,8-. bes,4.-- r8 | % 30
  f,4.--^\markup { \italic "rit." } f,8-. r2 | % 31
  bes,4.--\!\mp bes,8-. bes,4.-- r8 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 87" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 87" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Driving rock" 4 = 112 \mark \default c4-.\mf r4 c4-. r4 | % 1
  c4-. r4 c4-. r4 | % 2
  c4-. r4 c4-. r4 | % 3
  g,4-. r4 g,4-. r4 | % 4
  c4-. r4 c4-. r4 | % 5
  c4-. r4 c4-. r4 | % 6
  g,4-. r4 g,4-. r4 | % 7
  c4-. r4 c4-. r4 | % 8
  \break
  \mark \default d,4-.\mp r4 d,4-. r4 | % 9
  g,4-. r4 g,4-. r4 | % 10
  g,4-. r4 g,4-. r4 | % 11
  g,4-. r4 g,4-. r4 | % 12
  g,4-.\< r4 g,4-. r4 | % 13
  g,4-. r4 g,4-. r4 | % 14
  g,4-. r4 g,4-. r4 | % 15
  g,4-.\! r4 g,4-. r4 | % 16
  \break
  \mark \default c4-.\f r4 c4-. r4 | % 17
  c4-. r4 c4-. r4 | % 18
  g,4-. r4 g,4-. r4 | % 19
  c4-. r4 c4-. r4 | % 20
  c4-.\< r4 c4-. r4 | % 21
  g,4-. r4 g,4-. r4 | % 22
  c4-. r4 c4-. r4 | % 23
  g,4-.\! r4 g,4-. r4 | % 24
  \break
  \mark \default g,4-.\ff r4 g,4-. r4 | % 25
  c4-. r4 c4-. r4 | % 26
  c4-. r4 c4-. r4 | % 27
  c4-. r4 c4-. r4 | % 28
  c4-.\> r4 c4-. r4 | % 29
  c4-. r4 c4-. r4 | % 30
  g,4-.^\markup { \italic "rit." } r4 g,4-. r4 | % 31
  c4-.\!\mp r4 c4-. r4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 88" opus = "Play the ground bass with the tuba and basses: tonic and dominant, even and warm. You are part of the foundation." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Andante" 4 = 66 \mark \default g,1--\p | % 1
  R1*4/4 | % 2
  g,1-- | % 3
  R1*4/4 | % 4
  g,1-- | % 5
  R1*4/4 | % 6
  d,1-- | % 7
  d,1-- | % 8
  \break
  \mark \default g,1--\mp | % 9
  R1*4/4 | % 10
  g,1-- | % 11
  R1*4/4 | % 12
  g,1--\< | % 13
  R1*4/4 | % 14
  d,1-- | % 15
  d,1--\! | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default g,1--\mf | % 17
  R1*4/4 | % 18
  g,1-- | % 19
  R1*4/4 | % 20
  g,1--\< | % 21
  R1*4/4 | % 22
  d,1-- | % 23
  d,1--\! | % 24
  \break
  \mark \default g,1--\f | % 25
  R1*4/4 | % 26
  g,1-- | % 27
  R1*4/4 | % 28
  g,1--\> | % 29
  R1*4/4 | % 30
  d,1--^\markup { \italic "rit." } | % 31
  g,1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 89" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 89" opus = "Support the bass line with tonic and dominant notes on the strong beats; keep the sound clear so the tune entries are heard." } \new Staff { \clef bass \compressMMRests { \time 2/2 \tempo "Allegretto" 4 = 86 \mark \default b,1--\mp | % 1
  R1*2/2 | % 2
  b,1-- | % 3
  R1*2/2 | % 4
  b,1-- | % 5
  R1*2/2 | % 6
  b,1-- | % 7
  fis,1-- | % 8
  \break
  \mark \default b,1-- | % 9
  R1*2/2 | % 10
  b,1-- | % 11
  R1*2/2 | % 12
  b,1--\< | % 13
  R1*2/2 | % 14
  b,1-- | % 15
  fis,1--\! | % 16
  \break
  \mark \default b,1--\mf | % 17
  R1*2/2 | % 18
  b,1-- | % 19
  R1*2/2 | % 20
  b,1--\< | % 21
  R1*2/2 | % 22
  b,1-- | % 23
  fis,1--\! | % 24
  \break
  \mark \default b,1--\f | % 25
  R1*2/2 | % 26
  b,1-- | % 27
  R1*2/2 | % 28
  b,1--\> | % 29
  R1*2/2 | % 30
  fis,1--^\markup { \italic "rit." } | % 31
  b,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 90" opus = "Light, short strokes locked with the bass line; the off-beats belong to the others." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Allegretto" 4 = 106 \mark \default ees,1--\mf | % 1
  R1*4/4 | % 2
  ees,1-- | % 3
  R1*4/4 | % 4
  ees,1-- | % 5
  R1*4/4 | % 6
  bes,1-- | % 7
  ees,1-- | % 8
  \break
  \mark \default f,1--\mp | % 9
  R1*4/4 | % 10
  bes,1-- | % 11
  R1*4/4 | % 12
  bes,1--\< | % 13
  R1*4/4 | % 14
  bes,1-- | % 15
  bes,1--\! | % 16
  \break
  \tempo "Più mosso" 4 = 114 \mark \default ees,1--\mf | % 17
  R1*4/4 | % 18
  bes,1-- | % 19
  R1*4/4 | % 20
  ees,1--\< | % 21
  R1*4/4 | % 22
  ees,1-- | % 23
  bes,1--\! | % 24
  \break
  \mark \default bes,1--\f | % 25
  R1*4/4 | % 26
  ees,1-- | % 27
  R1*4/4 | % 28
  ees,1--\> | % 29
  R1*4/4 | % 30
  bes,1--^\markup { \italic "rit." } | % 31
  ees,1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 91" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 91" opus = "Short, dry strokes on the beat, tonic or dominant, doubling the bass line. Damp each note so it does not blur." } \new Staff { \clef bass \compressMMRests { \time 2/4 \tempo "Alla marcia" 4 = 106 \mark \default e,4-.\mf e,4-. | % 1
  e,4.-. e,8-. | % 2
  e,4-. e,4-. | % 3
  e,4-. e,4-. | % 4
  b,4-. b,4-. | % 5
  e,4.-. e,8-. | % 6
  b,4-. b,4-. | % 7
  e,4-. e,4-. | % 8
  \break
  \mark \default d,4-.\f d,4-. | % 9
  g,4.-. g,8-. | % 10
  g,4-. g,4-. | % 11
  g,4-. g,4-. | % 12
  g,4-.\< g,4-. | % 13
  g,4.-. g,8-. | % 14
  g,4-. g,4-. | % 15
  g,4-.\! g,4-. | % 16
  \break
  \mark \default e,4-. e,4-. | % 17
  b,4.-. b,8-. | % 18
  e,4-. e,4-. | % 19
  b,4-. b,4-. | % 20
  e,4-.\< e,4-. | % 21
  e,4.-. e,8-. | % 22
  e,4-. e,4-. | % 23
  b,4-.\! b,4-. | % 24
  \break
  \mark \default e,4-.\ff e,4-. | % 25
  e,4.-. e,8-. | % 26
  b,4-. b,4-. | % 27
  e,4-. e,4-. | % 28
  e,4-.\> e,4-. | % 29
  e,4.-. e,8-. | % 30
  b,4-.^\markup { \italic "rit." } b,4-. | % 31
  e,4-.\!\mp e,4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 92" opus = "Light, short strokes locked with the bass line; the off-beats belong to the others." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Vivace" 4 = 110 \mark \default a,1--\mf | % 1
  R1*4/4 | % 2
  a,1-- | % 3
  R1*4/4 | % 4
  a,1-- | % 5
  R1*4/4 | % 6
  e,1-- | % 7
  a,1-- | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 110 \mark \default e,4-.\mp r4 r4 | % 9
  a,4-. r4 r4 | % 10
  a,4-. r4 a,4-. | % 11
  a,4-. r4 r4 | % 12
  e,4-.\< r4 r4 | % 13
  a,4-. r4 r4 | % 14
  a,4-. r4 a,4-. | % 15
  e,4-.\! r4 r4 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 118 \mark \default a,1--\mf | % 17
  R1*4/4 | % 18
  a,1-- | % 19
  R1*4/4 | % 20
  a,1--\< | % 21
  R1*4/4 | % 22
  a,1-- | % 23
  e,1--\! | % 24
  \break
  \mark \default a,1--\f | % 25
  R1*4/4 | % 26
  a,1-- | % 27
  R1*4/4 | % 28
  a,1--\> | % 29
  R1*4/4 | % 30
  e,1--^\markup { \italic "rit." } | % 31
  a,1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 93" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 93" opus = "Play the ground bass with the tuba and basses: tonic and dominant, even and warm. You are part of the foundation." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Adagio" 4 = 62 \mark \default f,1--\p | % 1
  R1*4/4 | % 2
  f,1-- | % 3
  R1*4/4 | % 4
  f,1-- | % 5
  R1*4/4 | % 6
  f,1-- | % 7
  c1-- | % 8
  \break
  \mark \default f,1--\mp | % 9
  R1*4/4 | % 10
  f,1-- | % 11
  R1*4/4 | % 12
  f,1--\< | % 13
  R1*4/4 | % 14
  f,1-- | % 15
  c1--\! | % 16
  \break
  \mark \default f,1--\mf | % 17
  R1*4/4 | % 18
  f,1-- | % 19
  R1*4/4 | % 20
  f,1--\< | % 21
  R1*4/4 | % 22
  f,1-- | % 23
  c1--\! | % 24
  \break
  \mark \default f,1--\f | % 25
  R1*4/4 | % 26
  f,1-- | % 27
  R1*4/4 | % 28
  f,1--\> | % 29
  R1*4/4 | % 30
  c1--^\markup { \italic "rit." } | % 31
  f,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 94" opus = "Strong strokes on the first note of each bar and a rolled-sounding build into the finish, tonic or dominant. Play with the brass." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Allegro maestoso" 2 = 50 \mark \default d,1--\f | % 1
  R1*4/4 | % 2
  d,1-- | % 3
  R1*4/4 | % 4
  d,1-- | % 5
  R1*4/4 | % 6
  a,1-- | % 7
  d,1-- | % 8
  \break
  \mark \default e,1--\mp | % 9
  R1*4/4 | % 10
  a,1-- | % 11
  R1*4/4 | % 12
  e,1--\< | % 13
  R1*4/4 | % 14
  a,1-- | % 15
  a,1--\! | % 16
  \break
  \tempo "Più mosso" 2 = 54 \mark \default d,1--\f | % 17
  R1*4/4 | % 18
  a,1-- | % 19
  R1*4/4 | % 20
  d,1--\< | % 21
  R1*4/4 | % 22
  d,1-- | % 23
  a,1--\! | % 24
  \break
  \mark \default d,2-.\ff d,2-. | % 25
  d,2.-. d,4-. | % 26
  d,2-. d,2-. | % 27
  a,2-. a,2-. | % 28
  d,2-.\> d,2-. | % 29
  d,2.-. d,4-. | % 30
  a,2-.^\markup { \italic "rit." } a,2-. | % 31
  d,2-.\!\mp d,2-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 95" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 95" opus = "Support the bass line with tonic and dominant notes on the strong beats; keep the sound clear so the tune entries are heard." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Allegretto" 4 = 84 \mark \default e,1--\mp | % 1
  R1*4/4 | % 2
  e,1-- | % 3
  R1*4/4 | % 4
  e,1-- | % 5
  R1*4/4 | % 6
  e,1-- | % 7
  b,1-- | % 8
  \break
  \mark \default e,1-- | % 9
  R1*4/4 | % 10
  e,1-- | % 11
  R1*4/4 | % 12
  e,1--\< | % 13
  R1*4/4 | % 14
  e,1-- | % 15
  b,1--\! | % 16
  \break
  \mark \default e,1--\mf | % 17
  R1*4/4 | % 18
  e,1-- | % 19
  R1*4/4 | % 20
  e,1--\< | % 21
  R1*4/4 | % 22
  e,1-- | % 23
  b,1--\! | % 24
  \break
  \mark \default e,1--\f | % 25
  R1*4/4 | % 26
  e,1-- | % 27
  R1*4/4 | % 28
  e,1--\> | % 29
  R1*4/4 | % 30
  b,1--^\markup { \italic "rit." } | % 31
  e,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 96" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 2/2 \tempo "Andante" 4 = 70 \mark \default a,1--\p | % 1
  R1*2/2 | % 2
  a,1-- | % 3
  R1*2/2 | % 4
  a,1-- | % 5
  R1*2/2 | % 6
  e,1-- | % 7
  a,1-- | % 8
  \break
  \mark \default a,1--\mp | % 9
  R1*2/2 | % 10
  a,1-- | % 11
  R1*2/2 | % 12
  a,1--\< | % 13
  R1*2/2 | % 14
  a,1-- | % 15
  e,1--\! | % 16
  \break
  \tempo "Più mosso" 4 = 75 \mark \default a,1--\f | % 17
  R1*2/2 | % 18
  a,1-- | % 19
  R1*2/2 | % 20
  a,1--\< | % 21
  R1*2/2 | % 22
  a,1-- | % 23
  e,1--\! | % 24
  \break
  \mark \default e,1--\mf | % 25
  R1*2/2 | % 26
  a,1-- | % 27
  R1*2/2 | % 28
  a,1--\> | % 29
  R1*2/2 | % 30
  e,1--^\markup { \italic "rit." } | % 31
  a,1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 97" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 97" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Bossa nova" 4 = 108 \mark \default f,4.--\mf f,8-. r2 | % 1
  f,4.-- f,8-. f,4.-- r8 | % 2
  f,4.-- f,8-. r2 | % 3
  c4.-- c8-. c4.-- r8 | % 4
  f,4.-- f,8-. r2 | % 5
  f,4.-- f,8-. f,4.-- r8 | % 6
  c4.-- c8-. r2 | % 7
  f,4.-- f,8-. f,4.-- r8 | % 8
  \break
  \mark \default c4.--\mp c8-. r2 | % 9
  c4.-- c8-. c4.-- r8 | % 10
  c4.-- c8-. r2 | % 11
  g,4.-- g,8-. g,4.-- r8 | % 12
  c4.--\< c8-. r2 | % 13
  c4.-- c8-. c4.-- r8 | % 14
  c4.-- c8-. r2 | % 15
  c4.--\! c8-. c4.-- r8 | % 16
  \break
  \mark \default f,4.--\mf f,8-. r2 | % 17
  f,4.-- f,8-. f,4.-- r8 | % 18
  f,4.-- f,8-. r2 | % 19
  f,4.-- f,8-. f,4.-- r8 | % 20
  c4.--\< c8-. r2 | % 21
  c4.-- c8-. c4.-- r8 | % 22
  f,4.-- f,8-. r2 | % 23
  c4.--\! c8-. c4.-- r8 | % 24
  \break
  \mark \default f,4.--\f f,8-. r2 | % 25
  f,4.-- f,8-. f,4.-- r8 | % 26
  f,4.-- f,8-. r2 | % 27
  c4.-- c8-. c4.-- r8 | % 28
  f,4.--\> f,8-. r2 | % 29
  f,4.-- f,8-. f,4.-- r8 | % 30
  c4.--^\markup { \italic "rit." } c8-. r2 | % 31
  f,4.--\!\mp f,8-. f,4.-- r8 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 98" opus = "Play the ground bass with the tuba and basses: tonic and dominant, even and warm. You are part of the foundation." } \new Staff { \clef bass \compressMMRests { \time 3/4 \tempo "Moderato" 4 = 60 \mark \default d,2.--\p | % 1
  R1*3/4 | % 2
  d,2.-- | % 3
  R1*3/4 | % 4
  d,2.-- | % 5
  R1*3/4 | % 6
  d,2.-- | % 7
  a,2.-- | % 8
  \break
  \mark \default d,2.--\mp | % 9
  R1*3/4 | % 10
  d,2.-- | % 11
  R1*3/4 | % 12
  d,2.--\< | % 13
  R1*3/4 | % 14
  d,2.-- | % 15
  a,2.--\! | % 16
  \break
  \tempo "Più mosso" 4 = 64 \mark \default d,2.--\mf | % 17
  R1*3/4 | % 18
  d,2.-- | % 19
  R1*3/4 | % 20
  d,2.--\< | % 21
  R1*3/4 | % 22
  d,2.-- | % 23
  a,2.--\! | % 24
  \break
  \mark \default d,2.--\f | % 25
  R1*3/4 | % 26
  d,2.-- | % 27
  R1*3/4 | % 28
  d,2.--\> | % 29
  R1*3/4 | % 30
  a,2.--^\markup { \italic "rit." } | % 31
  d,2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 99" instrument = \markup { Timpani — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 99" opus = "Support the bass line with tonic and dominant notes on the strong beats; keep the sound clear so the tune entries are heard." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Moderato" 4 = 88 \mark \default e,1--\mp | % 1
  R1*4/4 | % 2
  e,1-- | % 3
  R1*4/4 | % 4
  e,1-- | % 5
  R1*4/4 | % 6
  e,1-- | % 7
  b,1-- | % 8
  \break
  \mark \default e,1-- | % 9
  R1*4/4 | % 10
  e,1-- | % 11
  R1*4/4 | % 12
  e,1--\< | % 13
  R1*4/4 | % 14
  e,1-- | % 15
  b,1--\! | % 16
  \break
  \mark \default e,1--\mf | % 17
  R1*4/4 | % 18
  e,1-- | % 19
  R1*4/4 | % 20
  e,1--\< | % 21
  R1*4/4 | % 22
  e,1-- | % 23
  b,1--\! | % 24
  \break
  \mark \default e,1--\f | % 25
  R1*4/4 | % 26
  e,1-- | % 27
  R1*4/4 | % 28
  e,1--\> | % 29
  R1*4/4 | % 30
  b,1--^\markup { \italic "rit." } | % 31
  e,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 100" opus = "Short, dry strokes on the beat, tonic or dominant, doubling the bass line. Damp each note so it does not blur." } \new Staff { \clef bass \compressMMRests { \time 2/4 \tempo "Alla marcia" 4 = 116 \mark \default a,4-.\mf a,4-. | % 1
  a,4.-. a,8-. | % 2
  a,4-. a,4-. | % 3
  a,4-. a,4-. | % 4
  a,4-. a,4-. | % 5
  a,4.-. a,8-. | % 6
  e,4-. e,4-. | % 7
  a,4-. a,4-. | % 8
  \break
  \mark \default g,4-.\f g,4-. | % 9
  c4.-. c8-. | % 10
  c4-. c4-. | % 11
  c4-. c4-. | % 12
  c4-.\< c4-. | % 13
  c4.-. c8-. | % 14
  c4-. c4-. | % 15
  c4-.\! c4-. | % 16
  \break
  \tempo "Più mosso" 4 = 125 \mark \default a,4-. a,4-. | % 17
  a,4.-. a,8-. | % 18
  e,4-. e,4-. | % 19
  e,4-. e,4-. | % 20
  a,4-.\< a,4-. | % 21
  a,4.-. a,8-. | % 22
  a,4-. a,4-. | % 23
  e,4-.\! e,4-. | % 24
  \break
  \mark \default a,4-.\ff a,4-. | % 25
  a,4.-. a,8-. | % 26
  e,4-. e,4-. | % 27
  a,4-. a,4-. | % 28
  a,4-.\> a,4-. | % 29
  a,4.-. a,8-. | % 30
  e,4-.^\markup { \italic "rit." } e,4-. | % 31
  a,4-.\!\mp a,4-. | % 32
 \bar "|." } }
 } }

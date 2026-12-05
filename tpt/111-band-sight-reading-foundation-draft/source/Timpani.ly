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

\bookpart { \header { title = "No. 1" instrument = \markup { Timpani — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests \time 4/4 \tempo "Andante" 4 = 66 \mark \default bes,1--\p | % 1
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
 \bar "|." }
 }
\score { \header { piece = "No. 2" opus = "Play the ground bass with the tuba and basses: tonic and dominant, even and warm. You are part of the foundation." } \new Staff { \clef bass \compressMMRests \time 4/4 \tempo "Adagio" 4 = 58 \mark \default ees1--\p | % 1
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
 \bar "|." }
 } }

\bookpart { \header { title = "No. 3" instrument = \markup { Timpani — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 3" opus = "Support the bass line with tonic and dominant notes on the strong beats; keep the sound clear so the tune entries are heard." } \new Staff { \clef bass \compressMMRests \time 4/4 \tempo "Moderato" 4 = 84 \mark \default f,1--\mp | % 1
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
 \bar "|." }
 }
\score { \header { piece = "No. 4" opus = "Short, dry strokes on the beat, tonic or dominant, doubling the bass line. Damp each note so it does not blur." } \new Staff { \clef bass \compressMMRests \time 2/2 \tempo "March" 2 = 54 \mark \default bes,2-.\mf bes,2-. | % 1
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
 \bar "|." }
 } }

\bookpart { \header { title = "No. 5" instrument = \markup { Timpani — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 5" opus = "Play the ground bass with the tuba and basses: tonic and dominant, even and warm. You are part of the foundation." } \new Staff { \clef bass \compressMMRests \time 4/4 \tempo "Andante" 4 = 76 \mark \default f,1--\p | % 1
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
 \bar "|." }
 }
\score { \header { piece = "No. 6" opus = "Light, short strokes locked with the bass line; the off-beats belong to the others." } \new Staff { \clef bass \compressMMRests \time 4/4 \tempo "Allegretto" 4 = 104 \mark \default ees1--\mf | % 1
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
 \bar "|." }
 } }

\bookpart { \header { title = "No. 7" instrument = \markup { Timpani — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 7" opus = "Long, soft, warm notes on the tonic or dominant, like a heartbeat; let them ring." } \new Staff { \clef bass \compressMMRests \time 4/4 \tempo "Lento" 4 = 54 \mark \default f,1--\pp | % 1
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
 \bar "|." }
 }
\score { \header { piece = "No. 8" opus = "Strong strokes on the first note of each bar and a rolled-sounding build into the finish, tonic or dominant. Play with the brass." } \new Staff { \clef bass \compressMMRests \time 2/2 \tempo "Maestoso" 2 = 50 \mark \default ees1--\f | % 1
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
 \bar "|." }
 } }

\bookpart { \header { title = "No. 9" instrument = \markup { Timpani — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 9" opus = "Support the bass line with tonic and dominant notes on the strong beats; keep the sound clear so the tune entries are heard." } \new Staff { \clef bass \compressMMRests \time 2/2 \tempo "Allegro" 2 = 58 \mark \default bes,1--\mf | % 1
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
 \bar "|." }
 }
\score { \header { piece = "No. 10" opus = "Support the bass line and add weight to every phrase; the last phrase is the loudest. Tonic and dominant only." } \new Staff { \clef bass \compressMMRests \time 4/4 \tempo "Moderato" 4 = 92 \mark \default f,1--\mf | % 1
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
 \bar "|." }
 } }

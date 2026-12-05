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

\bookpart { \header { title = "No. 1" instrument = \markup { Timpani — Year 1 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests \time 4/4 \tempo "Andante" 4 = 72 \mark \default bes,1--\mp | % 1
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
 }
\score { \header { piece = "No. 25" opus = "Support the bass drum on beat 1 with short, tuned strokes (tonic or dominant, whichever fits the chord). In the slow middle section play only the long notes written and let them ring. Check your tuning at each key change." } \new Staff { \clef bass \compressMMRests \time 3/4 \tempo "Moderato waltz" 4 = 120 \mark \default f,4-.\mf r2 | % 1
  f,4-. r2 | % 2
  c4-. r4 c4-. | % 3
  f,4-. r2 | % 4
  f,4-. r2 | % 5
  f,4-. r2 | % 6
  c4-. r4 c4-. | % 7
  f,4-. r2 | % 8
  \break
  \mark \default f,4-.\f r2 | % 9
  f,4-. r2 | % 10
  c4-. r4 c4-. | % 11
  f,4-. r2 | % 12
  f,4-. r2 | % 13
  f,4-. r2 | % 14
  c4-. r4 c4-. | % 15
  f,4-. r2 | % 16
  \break
  \tempo "Più calmo" 4 = 108 \mark \default bes,2.--\p^\markup { \italic "dolce" } | % 17
  R1*3/4 | % 18
  bes,2.-- | % 19
  R1*3/4 | % 20
  bes,2.--\< | % 21
  R1*3/4 | % 22
  f,2.--\! | % 23
  bes,2.-- | % 24
  \break
  \tempo "A tempo" 4 = 120 \mark \default f,4-.\mf r2 | % 25
  f,4-. r2 | % 26
  c4-. r4 c4-. | % 27
  f,4-. r2 | % 28
  f,4-.\< r2 | % 29
  f,4-. r2 | % 30
  c4-.\! r4 c4-. | % 31
  f,4-.\f r2 | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 50" instrument = \markup { Timpani — Year 1 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 50" opus = "Double the bass line with short, dry strokes on 1 and 2, on the tonic or dominant. Damp each note so it does not blur, and re-tune for the trio's new key." } \new Staff { \clef bass \compressMMRests \time 2/4 \tempo "March" 4 = 116 \mark \default ees4-.\f ees4-. | % 1
  ees4.-. ees8-. | % 2
  bes,4-. bes,4-. | % 3
  bes,4-. bes,4-. | % 4
  \mark \default ees4-.\mf ees4-. | % 5
  ees4.-. ees8-. | % 6
  ees4-. ees4-. | % 7
  ees4-. ees4-. | % 8
  \break
  bes,4-. bes,4-. | % 9
  ees4.-. ees8-. | % 10
  bes,4-. bes,4-. | % 11
  ees4-. ees4-. | % 12
  \mark \default ees4-.\f ees4-. | % 13
  ees4.-. ees8-. | % 14
  bes,4-. bes,4-. | % 15
  ees4-. ees4-. | % 16
  \break
  ees4-. ees4-. | % 17
  ees4.-. ees8-. | % 18
  bes,4-. bes,4-. | % 19
  ees4-. ees4-. | % 20
  \tempo "Trio" 4 = 108 \mark \default aes,4-.\p^\markup { \italic "legato" } aes,4-. | % 21
  aes,4.-. aes,8-. | % 22
  aes,4-. aes,4-. | % 23
  ees4-. ees4-. | % 24
  \break
  aes,4-. aes,4-. | % 25
  aes,4.-. aes,8-. | % 26
  ees4-. ees4-. | % 27
  aes,4-. aes,4-. | % 28
  \tempo "Più mosso" 4 = 126 \mark \default bes,4-.\ff^\markup { \italic "grandioso" } bes,4-. | % 29
  ees4.-. ees8-. | % 30
  bes,4-. bes,4-. | % 31
  ees4-. ees4-. | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 75" opus = "Keep the timpani soft and short, like a walking bass: tonic or dominant on 1 and 3. Listen to the bass line and match its note length." } \new Staff { \clef bass \compressMMRests \time 4/4 \tempo "Medium swing" 4 = 108 \mark \default c4-.\mf^\markup { \italic "swing eighths" } r4 c4-. r4 | % 1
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
  \mark \default ees4-.\mp^\markup { \italic "bridge" } r4 ees4-. r4 | % 17
  ees4-. r8 ees4-. r4. | % 18
  ees4-. r4 ees4-. r4 | % 19
  bes,4-. r4 bes,4-. r4 | % 20
  ees4-.\< r4 ees4-. r4 | % 21
  bes,4-. r8 bes,4-. r4. | % 22
  ees4-. r4 ees4-. r4 | % 23
  ees4-.\! r4 ees4-. r4 | % 24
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
 } }

\bookpart { \header { title = "No. 100" instrument = \markup { Timpani — Year 1 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 100" opus = "Retune with the key: the jig, hymn and maestoso are all in different keys, so mark your tuning at each section. Play the jig strokes short, the hymn notes long and warm, and the maestoso strokes broad and firm." } \new Staff { \clef bass \compressMMRests \time 6/8 \tempo "Jig tempo" 4. = 84 \mark \default f,4.--\mf^\markup { \italic "dancing" } r4. | % 1
  f,4.-- r4. | % 2
  f,4.-- f,4.-- | % 3
  f,4.-- r4. | % 4
  c4.-- r4. | % 5
  f,4.-- r4. | % 6
  c4.-- c4.-- | % 7
  f,4.-- r4. | % 8
  \break
  \tempo "Lyrical" 4. = 72 \mark \default aes,2.--\p^\markup { \italic "legato" } | % 9
  R1*6/8 | % 10
  aes,2.-- | % 11
  R1*6/8 | % 12
  aes,2.--\< | % 13
  R1*6/8 | % 14
  aes,4.-- r4. | % 15
  aes,2.--\! | % 16
  \break
  \time 2/2 \tempo "Maestoso" 2 = 80 \mark \default ees2-.\f ees2-. | % 17
  ees2.-. ees4-. | % 18
  bes,2-. bes,2-. | % 19
  ees2-. ees2-. | % 20
  ees2-. ees2-. | % 21
  ees2.-. ees4-. | % 22
  bes,2-. bes,2-. | % 23
  ees2-. ees2-. | % 24
  \break
  \time 6/8 \tempo "Più mosso" 4. = 96 \mark \default f,4.-- r4. | % 25
  f,4.-- r4. | % 26
  f,4.-- f,4.-- | % 27
  f,4.-- r4. | % 28
  c4.--\< r4. | % 29
  f,4.-- r4. | % 30
  c4.--\! c4.-- | % 31
  f,4.--\ff r4. | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 60" instrument = \markup { Timpani — Year 2 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 60" opus = "Match the bass line's long-short rhythm: a long note on 1 and a short push on the 'and' of 2, tonic or dominant. Keep the strokes dry and warm, never loud." } \new Staff { \clef bass \compressMMRests \time 4/4 \tempo "Latin groove" 4 = 112 \mark \default d,4.--\mf^\markup { \italic "light and bouncy" } d,8-. r2 | % 1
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
 } }

\bookpart { \header { title = "No. 80" instrument = \markup { Timpani — Year 3 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 80" opus = "Double the bass line on 1 and 3 with short, tight strokes on the tonic or dominant, like a heavy low drum rather than a classical timpani part. Retune for the key change." } \new Staff { \clef bass \compressMMRests \time 4/4 \tempo "Driving rock" 4 = 126 \mark \default e,4-.\mf^\markup { \italic "straight eighths" } r4 e,4-. r4 | % 1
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
 } }

\bookpart { \header { title = "No. 100" instrument = \markup { Timpani — Year 4 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 100" opus = "Strike the first note of each group in the 7/8 (2+2+3), tuned to the tonic or dominant, and retune for the finale's key before you reach it. Keep the strokes tight in the 7/8 and long and warm in the 5/4." } \new Staff { \clef bass \compressMMRests \time 2,2,3 7/8 \tempo "Driving" 4 = 96 \mark \default c4->\mf^\markup { \italic "2 + 2 + 3" } c4-> c4-> r8 | % 1
  c4-> c4-> c4-> r8 | % 2
  c4-> c4-> c4-> r8 | % 3
  c4-> c4-> c4-> r8 | % 4
  c4-> c4-> c4-> r8 | % 5
  g,4-> g,4-> g,4-> r8 | % 6
  g,4-> g,4-> g,4-> r8 | % 7
  c4-> c4-> c4-> r8 | % 8
  \break
  \time 3,2 5/4 \tempo "Lyrical" 4 = 72 \mark \default g,1--\p^\markup { \italic "legato" } r4 | % 9
  R1*5/4 | % 10
  g,1-- r4 | % 11
  R1*5/4 | % 12
  g,1--\< r4 | % 13
  R1*5/4 | % 14
  d,1-- r4 | % 15
  g,1--\! r4 | % 16
  \break
  \time 2,2,3 7/8 \tempo "Tempo I" 4 = 96 \mark \default c4->\f c4-> c4-> r8 | % 17
  c4-> c4-> c4-> r8 | % 18
  c4-> c4-> c4-> r8 | % 19
  c4-> c4-> c4-> r8 | % 20
  c4-> c4-> c4-> r8 | % 21
  g,4-> g,4-> g,4-> r8 | % 22
  g,4-> g,4-> g,4-> r8 | % 23
  c4-> c4-> c4-> r8 | % 24
  \break
  \time 4/4 \tempo "Maestoso" 4 = 76 \mark \default b,2-. b,2-. | % 25
  b,2.-. b,4-. | % 26
  fis,2-. fis,2-. | % 27
  b,2-. b,2-. | % 28
  b,2-.\< b,2-. | % 29
  b,2.-. b,4-. | % 30
  fis,2-. fis,2-. | % 31
  b,2-.\!\ff b,2-. | % 32
 \bar "|." }
 } }

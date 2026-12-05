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

\bookpart { \header { title = "No. 1" instrument = \markup { Timpani — Year 1 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Breathe together and keep every long note full and connected, with a steady half-note pulse. Listen across the band so the chords balance." } \new Staff { \clef bass \compressMMRests \time 4/4 \tempo "Andante" 4 = 72 \mark \default bes,1--\mp | % 1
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
\score { \header { piece = "No. 25" opus = "Feel one beat to the bar: a gentle 'one', then two light pulses. Sing the slower middle section softly, then return to the first tempo." } \new Staff { \clef bass \compressMMRests \time 3/4 \tempo "Moderato waltz" 4 = 120 \mark \default f,4-.\mf r2 | % 1
  f,4-. r2 | % 2
  c4-. r2 | % 3
  f,4-. r2 | % 4
  f,4-. r2 | % 5
  f,4-. r2 | % 6
  c4-. r2 | % 7
  f,4-. r2 | % 8
  \break
  \mark \default f,4-.\f r2 | % 9
  f,4-. r2 | % 10
  c4-. r2 | % 11
  f,4-. r2 | % 12
  f,4-. r2 | % 13
  f,4-. r2 | % 14
  c4-. r2 | % 15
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
  c4-. r2 | % 27
  f,4-. r2 | % 28
  f,4-.\< r2 | % 29
  f,4-. r2 | % 30
  c4-.\! r2 | % 31
  f,4-.\f r2 | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 50" instrument = \markup { Timpani — Year 1 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 50" opus = "Play the eighths short and the accents strong, and keep the march tempo steady. Make the trio smooth and legato, then drive into the finish." } \new Staff { \clef bass \compressMMRests \time 2/4 \tempo "March" 4 = 116 \mark \default ees4-.\f ees4-. | % 1
  ees4-. ees4-. | % 2
  bes,4-. bes,4-. | % 3
  bes,4-. bes,4-. | % 4
  \mark \default ees4-.\mf ees4-. | % 5
  ees4-. ees4-. | % 6
  ees4-. ees4-. | % 7
  ees4-. ees4-. | % 8
  \break
  bes,4-. bes,4-. | % 9
  ees4-. ees4-. | % 10
  bes,4-. bes,4-. | % 11
  ees4-. ees4-. | % 12
  \mark \default ees4-.\f ees4-. | % 13
  ees4-. ees4-. | % 14
  bes,4-. bes,4-. | % 15
  ees4-. ees4-. | % 16
  \break
  ees4-. ees4-. | % 17
  ees4-. ees4-. | % 18
  bes,4-. bes,4-. | % 19
  ees4-. ees4-. | % 20
  \tempo "Trio" 4 = 108 \mark \default aes,4-.\p^\markup { \italic "legato" } aes,4-. | % 21
  aes,4-. aes,4-. | % 22
  aes,4-. aes,4-. | % 23
  ees4-. ees4-. | % 24
  \break
  aes,4-. aes,4-. | % 25
  aes,4-. aes,4-. | % 26
  ees4-. ees4-. | % 27
  aes,4-. aes,4-. | % 28
  \tempo "Più mosso" 4 = 126 \mark \default bes,4-.\ff^\markup { \italic "grandioso" } bes,4-. | % 29
  ees4-. ees4-. | % 30
  bes,4-. bes,4-. | % 31
  ees4-. ees4-. | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 75" opus = "Swing the eighth notes, long then short, over a relaxed, steady quarter-note pulse. Phrase the bridge softly and build into the last section." } \new Staff { \clef bass \compressMMRests \time 4/4 \tempo "Medium swing" 4 = 108 \mark \default c4-.\mf^\markup { \italic "swing eighths" } r4 c4-. r4 | % 1
  c4-. r4 c4-. r4 | % 2
  c4-. r4 c4-. r4 | % 3
  c4-. r4 c4-. r4 | % 4
  c4-. r4 c4-. r4 | % 5
  g,4-. r4 g,4-. r4 | % 6
  c4-. r4 c4-. r4 | % 7
  g,4-. r4 g,4-. r4 | % 8
  \break
  \mark \default c4-. r4 c4-. r4 | % 9
  c4-. r4 c4-. r4 | % 10
  c4-. r4 c4-. r4 | % 11
  c4-. r4 c4-. r4 | % 12
  c4-. r4 c4-. r4 | % 13
  g,4-. r4 g,4-. r4 | % 14
  c4-. r4 c4-. r4 | % 15
  g,4-. r4 g,4-. r4 | % 16
  \break
  \mark \default ees4-.\mp^\markup { \italic "bridge" } r4 ees4-. r4 | % 17
  ees4-. r4 ees4-. r4 | % 18
  ees4-. r4 ees4-. r4 | % 19
  bes,4-. r4 bes,4-. r4 | % 20
  ees4-.\< r4 ees4-. r4 | % 21
  bes,4-. r4 bes,4-. r4 | % 22
  ees4-. r4 ees4-. r4 | % 23
  ees4-.\! r4 ees4-. r4 | % 24
  \break
  \mark \default c4-.\f r4 c4-. r4 | % 25
  c4-. r4 c4-. r4 | % 26
  c4-. r4 c4-. r4 | % 27
  c4-. r4 c4-. r4 | % 28
  c4-. r4 c4-. r4 | % 29
  g,4-. r4 g,4-. r4 | % 30
  g,4-.^\markup { \italic "rit." } r4 g,4-. r4 | % 31
  c4-.\mf r4 c4-. r4 | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 100" instrument = \markup { Timpani — Year 1 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 100" opus = "The tempo and key change at nearly every rehearsal letter, so read each key signature and tempo mark before you play and keep the beat steady through every change." } \new Staff { \clef bass \compressMMRests \time 6/8 \tempo "Jig tempo" 4. = 84 \mark \default f,4.--\mf^\markup { \italic "dancing" } f,4.-- | % 1
  f,4.-- f,4.-- | % 2
  f,4.-- f,4.-- | % 3
  f,4.-- f,4.-- | % 4
  c4.-- c4.-- | % 5
  f,4.-- f,4.-- | % 6
  c4.-- c4.-- | % 7
  f,4.-- f,4.-- | % 8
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
  ees2-. ees2-. | % 18
  bes,2-. bes,2-. | % 19
  ees2-. ees2-. | % 20
  ees2-. ees2-. | % 21
  ees2-. ees2-. | % 22
  bes,2-. bes,2-. | % 23
  ees2-. ees2-. | % 24
  \break
  \time 6/8 \tempo "Più mosso" 4. = 96 \mark \default f,4.-- f,4.-- | % 25
  f,4.-- f,4.-- | % 26
  f,4.-- f,4.-- | % 27
  f,4.-- f,4.-- | % 28
  c4.--\< c4.-- | % 29
  f,4.-- f,4.-- | % 30
  c4.--\! c4.-- | % 31
  f,4.--\ff f,4.-- | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 100" instrument = \markup { Timpani — Year 4 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 100" opus = "Count 7/8 as 2+2+3 and 5/4 as 3+2, keeping the eighth note constant. Read the new key signature at the finale before you play it." } \new Staff { \clef bass \compressMMRests \time 2,2,3 7/8 \tempo "Driving" 4 = 96 \mark \default c4->\mf^\markup { \italic "2 + 2 + 3" } c4-> c4-> r8 | % 1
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
  b,2-. b,2-. | % 26
  fis,2-. fis,2-. | % 27
  b,2-. b,2-. | % 28
  b,2-.\< b,2-. | % 29
  b,2-. b,2-. | % 30
  fis,2-. fis,2-. | % 31
  b,2-.\!\ff b,2-. | % 32
 \bar "|." }
 } }

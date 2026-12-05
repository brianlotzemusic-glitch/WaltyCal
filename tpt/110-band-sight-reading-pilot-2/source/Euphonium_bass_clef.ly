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

\bookpart { \header { title = "No. 1" instrument = \markup { Euphonium (bass clef) — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Breathe together and keep every long note full and connected, with a steady half-note pulse. Listen across the band so the chords balance." } \new Staff { \clef bass \compressMMRests \time 4/4 \key bes \major \tempo "Andante" 4 = 72 \mark \default bes4\mp bes4 bes2 | % 1
  g4 g4 g2 \breathe | % 2
  g2 f2 | % 3
  a4 a4 a2 \breathe | % 4
  bes4 bes4 bes2 | % 5
  bes4 bes4 bes2 \breathe | % 6
  g4 g4 a4 a4 | % 7
  bes1 \breathe | % 8
  \break
  \mark \default bes4\mf bes4 bes4 bes4 | % 9
  g4 g4 g4 g4 \breathe | % 10
  g2 f4 f4 | % 11
  a4 a4 a2 \breathe | % 12
  bes4 bes4 bes4 bes4 | % 13
  bes4 bes4 bes4 bes4 \breathe | % 14
  g4 g4 a4 a4 | % 15
  bes1 \breathe | % 16
  \break
  \key g \minor \mark \default bes4\p^\markup { \italic "dolce" } bes4 bes2 | % 17
  g4 g4 g4 g4 \breathe | % 18
  g2 g2 | % 19
  a4 a4 a2 \breathe | % 20
  bes4\< bes4 bes2 | % 21
  bes2 bes2 \breathe | % 22
  g4 g4 g2 | % 23
  f1\! \breathe | % 24
  \break
  \key bes \major \mark \default bes,4\f bes,4 bes,4 bes,4 | % 25
  bes,4 bes,4 bes,4 bes,4 \breathe | % 26
  c2 c4 c4 | % 27
  a,4 a,4 a,2 \breathe | % 28
  bes,2 bes,4 bes,4 | % 29
  bes,2 bes,2 \breathe | % 30
  c4^\markup { \italic "rit." } c4 a,4 a,4 | % 31
  bes,1\mf | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 100" opus = "Lock your eighth notes to the rhythm section and keep the anticipations (the 'and' of 2 and 4) light and short. The last section turns to major, so let it shine." } \new Staff { \clef bass \compressMMRests \time 4/4 \key d \minor \tempo "Latin groove" 4 = 112 \mark \default r8 f8-.\mf^\markup { \italic "light and bouncy" } r8 f8-. r8 f8-. r8 f8-. | % 1
  r8 f8-. r8 f8-. r4 f4-. | % 2
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 3
  r8 g8-. r8 g8-. r4 g4-. | % 4
  r8 f8-. r8 f8-. r8 f8-. r8 f8-. | % 5
  r8 f8-. r8 f8-. r4 f4-. | % 6
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 7
  r8 g8-. r8 g8-. r4 g4-. | % 8
  \break
  \key f \major \mark \default r8 c8-.\mp^\markup { \italic "sing" } r8 c8-. r8 c8-. r8 c8-. | % 9
  r8 d8-. r8 d8-. r4 d4-. | % 10
  r8 e8-. r8 e8-. r8 e8-. r8 e8-. | % 11
  r8 f8-. r8 f8-. r4 f4-. | % 12
  r8 f8-.\< r8 f8-. r8 f8-. r8 f8-. | % 13
  r8 g8-. r8 g8-. r4 g4-. | % 14
  r8 e8-. r8 e8-. r8 e8-. r8 e8-. | % 15
  r8 f8-.\! r8 f8-. r4 f4-. | % 16
  \break
  \key d \minor \mark \default r8 f8-.\f r8 f8-. r8 f8-. r8 f8-. | % 17
  r8 f8-. r8 f8-. r4 f4-. | % 18
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 19
  r8 g8-. r8 g8-. r4 g4-. | % 20
  r8 f8-. r8 f8-. r8 f8-. r8 f8-. | % 21
  r8 f8-. r8 f8-. r4 f4-. | % 22
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 23
  r8 g8-. r8 g8-. r4 g4-. | % 24
  \break
  \key d \major \mark \default r8 fis8-.^\markup { \italic "brighter" } r8 fis8-. r8 fis8-. r8 fis8-. | % 25
  r8 fis8-. r8 fis8-. r4 fis4-. | % 26
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 27
  r8 g8-. r8 g8-. r4 g4-. | % 28
  r8 fis8-. r8 fis8-. r8 fis8-. r8 fis8-. | % 29
  r8 g8-. r8 g8-. r4 g4-. | % 30
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 31
  r8 fis8-.\ff r8 fis8-. r4 fis4-. | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 1" instrument = \markup { Euphonium (bass clef) — Band Sight-Reading: Book 1 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Swing the eighth notes, long then short, over a relaxed, steady quarter-note pulse. Phrase the bridge softly and build into the last section." } \new Staff { \clef bass \compressMMRests \time 4/4 \key c \minor \tempo "Medium swing" 4 = 108 \mark \default r4 g4-.\mf^\markup { \italic "swing eighths" } r4 g4-. | % 1
  g4.-- g8-. r2 | % 2
  r4 aes4-. r4 aes4-. | % 3
  g4.-- g8-. r2 | % 4
  r4 aes4-. r4 aes4-. | % 5
  f4.-- f8-. r2 | % 6
  r4 ees4-. r4 ees4-. | % 7
  f4.-- f8-. r2 | % 8
  \break
  \mark \default r4 g4-. r4 g4-. | % 9
  g4.-- g8-. r2 | % 10
  r4 aes4-. r4 aes4-. | % 11
  g4.-- g8-. r2 | % 12
  r4 aes4-. r4 aes4-. | % 13
  f4.-- f8-. r2 | % 14
  r4 ees4-. r4 ees4-. | % 15
  f4.-- f8-. r2 | % 16
  \break
  \key ees \major \mark \default r4 ees4-.\mp^\markup { \italic "bridge" } r4 ees4-. | % 17
  r4 ees4-. r4 ees4-. | % 18
  r4 ees4-. r4 ees4-. | % 19
  r4 d4-. r4 d4-. | % 20
  r4 c4-.\< r4 c4-. | % 21
  r4 d4-. r4 d4-. | % 22
  r4 ees4-. r4 ees4-. | % 23
  r4 f4-.\! r4 f4-. | % 24
  \break
  \key c \minor \mark \default r4 g4-.\f r4 g4-. | % 25
  g4.-- g8-. r2 | % 26
  r4 aes4-. r4 aes4-. | % 27
  g4.-- g8-. r2 | % 28
  r4 aes4-. r4 aes4-. | % 29
  f4.-- f8-. r2 | % 30
  r4 f4-.^\markup { \italic "rit." } r4 f4-. | % 31
  ees4.--\mf ees8-. r2 | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 100" opus = "Count 7/8 as 2+2+3 and 5/4 as 3+2, keeping the eighth note constant. Read the new key signature at the finale before you play it." } \new Staff { \clef bass \compressMMRests \time 2,2,3 7/8 \key c \minor \tempo "Driving" 4 = 96 \mark \default g4->\mf^\markup { \italic "2 + 2 + 3" } g4-> g4.-> | % 1
  g4-> g4-> g4.-> | % 2
  aes4-> aes4-> aes4.-> | % 3
  c'4-> c'4-> c'4.-> | % 4
  c'4-> c'4-> c'4.-> \breathe | % 5
  b4-> b4-> b4.-> | % 6
  g4-> g4-> g4.-> | % 7
  g4-> g4-> g4.-> | % 8
  \break
  \time 3,2 5/4 \key g \minor \tempo "Lyrical" 4 = 72 \mark \default g2\p^\markup { \italic "legato" } g4 g2 \breathe | % 9
  fis2 fis4 fis2 | % 10
  g2 g4 g2 | % 11
  g2 g4 g2 \breathe | % 12
  bes2\< bes4 bes2 | % 13
  c'2 c'4 c'2 | % 14
  c'4 c'4 c'4 c'2 \breathe | % 15
  bes1~\! bes4 | % 16
  \break
  \time 2,2,3 7/8 \key c \minor \tempo "Tempo I" 4 = 96 \mark \default g4->\f g4-> g4.-> | % 17
  g4-> g4-> g4.-> | % 18
  aes4-> aes4-> aes4.-> \breathe | % 19
  c'4-> c'4-> c'4.-> | % 20
  c'4-> c'4-> c'4.-> | % 21
  b4-> b4-> b4.-> | % 22
  g4-> g4-> g4.-> | % 23
  g4-> g4-> g4.-> | % 24
  \break
  \time 4/4 \key b \major \tempo "Maestoso" 4 = 76 \mark \default r4 b4-. r4 b4-. | % 25
  r4 b4-. r4 b4-. | % 26
  r4 ais4-. r4 ais4-. | % 27
  r4 b4-. r4 b4-. | % 28
  r4 b4-.\< r4 b4-. | % 29
  r4 gis4-. r4 gis4-. | % 30
  r4 fis4-. r4 fis4-. | % 31
  r4 fis4-.\!\ff r4 fis4-. | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 50" instrument = \markup { Euphonium (bass clef) — Band Sight-Reading: Book 2 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 50" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4. Play the accents sharply, make the chorus bigger than the verse, and let the key change lift the whole band." } \new Staff { \clef bass \compressMMRests \time 4/4 \key e \minor \tempo "Driving rock" 4 = 126 \mark \default r4 g4->\mf^\markup { \italic "straight eighths" } r4 g4-> | % 1
  r4 g4-> r4 g4-> | % 2
  r4 g4-> r4 g4-> | % 3
  r4 fis4-> r4 fis8-> fis8-> | % 4
  r4 e4-> r4 e4-> | % 5
  r4 e4-> r4 e4-> | % 6
  r4 e4-> r4 e4-> | % 7
  r4 dis4-> r4 dis8-> dis8-> | % 8
  \break
  \key g \major \mark \default r4 b4->\f^\markup { \italic "chorus: open up" } r4 b4-> | % 9
  r4 a4-> r4 a4-> | % 10
  r4 g4-> r4 g4-> | % 11
  r4 g4-> r4 g8-> g8-> | % 12
  r4 g4->\< r4 g4-> | % 13
  r4 fis4-> r4 fis4-> | % 14
  r4 g4-> r4 g4-> | % 15
  r4 fis4->\! r4 fis8-> fis8-> | % 16
  \break
  \key e \minor \mark \default r4 g4->\mp r4 g4-> | % 17
  r4 g4-> r4 g4-> | % 18
  r4 g4-> r4 g4-> | % 19
  r4 fis4-> r4 fis8-> fis8-> | % 20
  r4 e4->\< r4 e4-> | % 21
  r4 e4-> r4 e4-> | % 22
  r4 c4-> r4 c4-> | % 23
  r4 b,4->\! r4 b,8-> b,8-> | % 24
  \break
  \key a \major \mark \default r4 a4->\ff^\markup { \italic "key change: lift" } r4 a4-> | % 25
  r4 gis4-> r4 gis4-> | % 26
  r4 fis4-> r4 fis4-> | % 27
  r4 fis4-> r4 fis8-> fis8-> | % 28
  r4 cis4-> r4 cis4-> | % 29
  r4 e4-> r4 e4-> | % 30
  r4 fis4-> r4 fis4-> | % 31
  r4 e4-> r4 e8-> e8-> | % 32
 \bar "|." }
 } }

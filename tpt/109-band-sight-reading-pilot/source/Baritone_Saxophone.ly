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

\bookpart { \header { title = "No. 1" instrument = \markup { Baritone Saxophone — Year 1 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Breathe together and keep every long note full and connected, with a steady half-note pulse. Listen across the band so the chords balance." } \new Staff { \clef treble \compressMMRests \time 4/4 \key g \major \tempo "Andante" 4 = 72 \mark \default g'4\mp g'4 g'2 | % 1
  c'4 c'4 c'2 \breathe | % 2
  a'2 d'2 | % 3
  d'4 d'4 d'2 \breathe | % 4
  g'4 g'4 g'2 | % 5
  e'4 e'4 e'2 \breathe | % 6
  a'4 a'4 d'4 d'4 | % 7
  g'1 \breathe | % 8
  \break
  \mark \default g'4\mf g'4 g'4 g'4 | % 9
  c'4 c'4 c'4 c'4 \breathe | % 10
  a'2 d'4 d'4 | % 11
  d'4 d'4 d'2 \breathe | % 12
  g'4 g'4 g'4 g'4 | % 13
  e'4 e'4 e'4 e'4 \breathe | % 14
  a'4 a'4 d'4 d'4 | % 15
  g'1 \breathe | % 16
  \break
  \key e \minor \mark \default e'4\p^\markup { \italic "dolce" } e'4 e'2 | % 17
  c'4 c'4 c'4 c'4 \breathe | % 18
  a'2 a'2 | % 19
  b4 b4 b2 \breathe | % 20
  e'4\< e'4 e'2 | % 21
  g'2 g'2 \breathe | % 22
  c'4 c'4 c'2 | % 23
  d'1\! \breathe | % 24
  \break
  \key g \major \mark \default g'4\f g'4 g'4 g'4 | % 25
  c'4 c'4 c'4 c'4 \breathe | % 26
  a'2 d'4 d'4 | % 27
  d'4 d'4 d'2 \breathe | % 28
  g'2 g'4 g'4 | % 29
  c'2 c'2 \breathe | % 30
  a'4^\markup { \italic "rit." } a'4 d'4 d'4 | % 31
  g'1\mf | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 25" opus = "Feel one beat to the bar: a gentle 'one', then two light pulses. Sing the slower middle section softly, then return to the first tempo." } \new Staff { \clef treble \compressMMRests \time 3/4 \key d \major \tempo "Moderato waltz" 4 = 120 \mark \default d'4--\mf r2 | % 1
  a'4-- r2 | % 2
  a'4-- r2 | % 3
  a'4-- r2 | % 4
  g'4-- r2 | % 5
  b4-- r2 | % 6
  a'4-- r2 | % 7
  a'4-- r2 | % 8
  \break
  \mark \default d'4--\f r2 | % 9
  a'4-- r2 | % 10
  a'4-- r2 | % 11
  a'4-- r2 | % 12
  g'4-- r2 | % 13
  b4-- r2 | % 14
  a'4-- r2 | % 15
  a'4-- r2 | % 16
  \break
  \key g \major \tempo "Più calmo" 4 = 108 \mark \default g'2\p^\markup { \italic "dolce" } g'4 | % 17
  c'2 c'4 | % 18
  g'2 g'4 | % 19
  d'2 \breathe d'4 | % 20
  g'2\< g'4 | % 21
  a'2 a'4 | % 22
  d'4\! d'4 d'4 | % 23
  g'2. \breathe | % 24
  \break
  \key d \major \tempo "A tempo" 4 = 120 \mark \default d'4--\mf r2 | % 25
  a'4-- r2 | % 26
  a'4-- r2 | % 27
  a'4-- r2 | % 28
  g'4--\< r2 | % 29
  b4-- r2 | % 30
  a'4--\! r2 | % 31
  a'4--\f r2 | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 50" instrument = \markup { Baritone Saxophone — Year 1 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 50" opus = "Play the eighths short and the accents strong, and keep the march tempo steady. Make the trio smooth and legato, then drive into the finish." } \new Staff { \clef treble \compressMMRests \time 2/4 \key c \major \tempo "March" 4 = 116 \mark \default c'8-.\f r8 g'8-. r8 | % 1
  c'8-. r8 g'8-. r8 | % 2
  g'8-. r8 d'8-. r8 | % 3
  g'8-. r8 d'8-. r8 | % 4
  \mark \default c'8-.\mf r8 g'8-. r8 | % 5
  c'8-. r8 g'8-. r8 | % 6
  f'8-. r8 c'8-. r8 | % 7
  c'8-. r8 g'8-. r8 | % 8
  \break
  g'8-. r8 d'8-. r8 | % 9
  c'8-. r8 g'8-. r8 | % 10
  g'8-. r8 d'8-. r8 | % 11
  c'8-. r8 g'8-. r8 | % 12
  \mark \default a'8-.\f r8 e'8-. r8 | % 13
  d'8-. r8 a'8-. r8 | % 14
  g'8-. r8 d'8-. r8 | % 15
  c'8-. r8 g'8-. r8 | % 16
  \break
  a'8-. r8 e'8-. r8 | % 17
  d'8-. r8 a'8-. r8 | % 18
  g'8-. r8 d'8-. r8 | % 19
  c'8-. r8 g'8-. r8 | % 20
  \key f \major \tempo "Trio" 4 = 108 \mark \default f'8-.\p^\markup { \italic "legato" } r8 c'8-. r8 | % 21
  bes8-. r8 f'8-. r8 | % 22
  f'8-. r8 c'8-. r8 | % 23
  c'8-. r8 g'8-. r8 | % 24
  \break
  f'8-. r8 c'8-. r8 | % 25
  g'8-. r8 d'8-. r8 | % 26
  c'8-. r8 g'8-. r8 | % 27
  f'8-. r8 c'8-. r8 | % 28
  \key c \major \tempo "Più mosso" 4 = 126 \mark \default g'8-.\ff^\markup { \italic "grandioso" } r8 d'8-. r8 | % 29
  c'8-. r8 g'8-. r8 | % 30
  g'8-. r8 d'8-. r8 | % 31
  c'8-. r8 g'8-. r8 | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 75" opus = "Swing the eighth notes, long then short, over a relaxed, steady quarter-note pulse. Phrase the bridge softly and build into the last section." } \new Staff { \clef treble \compressMMRests \time 4/4 \key a \minor \tempo "Medium swing" 4 = 108 \mark \default a'4--\mf^\markup { \italic "swing eighths" } c'4-- e'4-- a'4-- | % 1
  a'4-- e'4-- a'4-- a'4-- | % 2
  d'4-- f'4-- a'4-- e'4-- \breathe | % 3
  a'4-- e'4-- a'4-- a'4-- | % 4
  f'4-- a'4-- c'4-- g'4-- | % 5
  e'4-- b4-- e'4-- f'4-- \breathe | % 6
  a'4-- c'4-- e'4-- a'4-- | % 7
  e'4-- b4-- e'4-- b4-- | % 8
  \break
  \mark \default a'4-- c'4-- e'4-- a'4-- \breathe | % 9
  a'4-- e'4-- a'4-- a'4-- | % 10
  d'4-- f'4-- a'4-- e'4-- | % 11
  a'4-- e'4-- a'4-- a'4-- \breathe | % 12
  f'4-- a'4-- c'4-- g'4-- | % 13
  e'4-- b4-- e'4-- f'4-- | % 14
  a'4-- c'4-- e'4-- a'4-- \breathe | % 15
  e'4-- b4-- e'4-- b4-- | % 16
  \break
  \key c \major \mark \default c'4--\mp^\markup { \italic "bridge" } e'4-- g'4-- d'4-- | % 17
  f'4-- c'4-- f'4-- g'4-- \breathe | % 18
  c'4-- e'4-- g'4-- d'4-- | % 19
  g'4-- d'4-- g'4-- a'4-- | % 20
  d'4--\< f'4-- a'4-- e'4-- \breathe | % 21
  g'4-- d'4-- g'4-- a'4-- | % 22
  c'4-- e'4-- g'4-- d'4-- | % 23
  e'4--\! b4-- e'4-- b4-- \breathe | % 24
  \break
  \key a \minor \mark \default a'4--\f c'4-- e'4-- a'4-- | % 25
  a'4-- e'4-- a'4-- a'4-- | % 26
  d'4-- f'4-- a'4-- e'4-- \breathe | % 27
  a'4-- e'4-- a'4-- a'4-- | % 28
  f'4-- a'4-- c'4-- g'4-- | % 29
  e'4-- b4-- e'4-- f'4-- \breathe | % 30
  e'4--^\markup { \italic "rit." } gis'4-- b4-- f'4-- | % 31
  a'4--\mf e'4-- a'4-- e'4-- | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 100" instrument = \markup { Baritone Saxophone — Year 1 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 100" opus = "The tempo and key change at nearly every rehearsal letter, so read each key signature and tempo mark before you play and keep the beat steady through every change." } \new Staff { \clef treble \compressMMRests \time 6/8 \key d \minor \tempo "Jig tempo" 4. = 84 \mark \default d'4.--\mf^\markup { \italic "dancing" } a'4.-- | % 1
  d'4.-- a'4.-- | % 2
  g'4.-- d'4.-- | % 3
  d'4.-- a'4.-- | % 4
  a'4.-- e'4.-- \breathe | % 5
  d'4.-- a'4.-- | % 6
  a'4.-- e'4.-- | % 7
  d'4.-- a'4.-- | % 8
  \break
  \key f \major \tempo "Lyrical" 4. = 72 \mark \default f'4.\p^\markup { \italic "legato" } f'4. | % 9
  d'4. d'4. \breathe | % 10
  d'4. d'4. | % 11
  c'4. c'4. | % 12
  f'4.\< f'4. | % 13
  d'4. d'4. \breathe | % 14
  g'4. c'4. | % 15
  f'2.\! | % 16
  \break
  \time 2/2 \key c \major \tempo "Maestoso" 2 = 80 \mark \default c'4-.\f r4 g'4-. r4 | % 17
  f'4-. r4 c'4-. r4 | % 18
  g'4-. r4 d'4-. r4 | % 19
  c'4-. r4 g'4-. r4 | % 20
  c'4-. r4 g'4-. r4 | % 21
  f'4-. r4 c'4-. r4 | % 22
  g'4-. r4 d'4-. r4 | % 23
  c'4-. r4 g'4-. r4 | % 24
  \break
  \time 6/8 \key d \minor \tempo "Più mosso" 4. = 96 \mark \default d'4.-- a'4.-- | % 25
  d'4.-- a'4.-- | % 26
  g'4.-- d'4.-- | % 27
  d'4.-- a'4.-- | % 28
  a'4.--\< e'4.-- \breathe | % 29
  d'4.-- a'4.-- | % 30
  a'4.--\! e'4.-- | % 31
  d'4.--\ff a'4.-- | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 60" instrument = \markup { Baritone Saxophone — Year 2 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 60" opus = "Lock your eighth notes to the rhythm section and keep the anticipations (the 'and' of 2 and 4) light and short. The last section turns to major, so let it shine." } \new Staff { \clef treble \compressMMRests \time 4/4 \key b \minor \tempo "Latin groove" 4 = 112 \mark \default b4.--\mf^\markup { \italic "light and bouncy" } fis'8-. b4.-- cis'8-. | % 1
  b4.-- fis'8-. b4-- cis'4-- | % 2
  e'4.-- b8-. e'4.-- fis'8-. | % 3
  fis'4.-- cis'8-. fis'4-- g'4-- \breathe | % 4
  b4.-- fis'8-. b4.-- cis'8-. | % 5
  g'4.-- d'8-. g'4-- a'4-- | % 6
  e'4.-- b8-. e'4.-- fis'8-. | % 7
  fis'4.-- cis'8-. fis'4-- g'4-- \breathe | % 8
  \break
  \key d \major \mark \default d''4.--\mp^\markup { \italic "sing" } a'8-. d''4.-- e''8-. | % 9
  g''4.-- d''8-. g''4-- a''4-- | % 10
  a'4.-- e''8-. a'4.-- b'8-. | % 11
  d''4.-- a'8-. d''4-- e''4-- \breathe | % 12
  b'4.--\< fis''8-. b'4.-- cis''8-. | % 13
  e''4.-- b'8-. e''4-- fis''4-- | % 14
  a''4.-- e''8-. a''4.-- a''8-. | % 15
  d''4.--\! a'8-. d''4-- e''4-- \breathe | % 16
  \break
  \key b \minor \mark \default b4.--\f fis'8-. b4.-- cis'8-. | % 17
  b4.-- fis'8-. b4-- cis'4-- | % 18
  e'4.-- b8-. e'4.-- fis'8-. | % 19
  fis'4.-- cis'8-. fis'4-- g'4-- \breathe | % 20
  b4.-- fis'8-. b4.-- cis'8-. | % 21
  g'4.-- d'8-. g'4-- a'4-- | % 22
  e'4.-- b8-. e'4.-- fis'8-. | % 23
  fis'4.-- cis'8-. fis'4-- g'4-- \breathe | % 24
  \break
  \key b \major \mark \default b4.--^\markup { \italic "brighter" } fis'8-. b4.-- cis'8-. | % 25
  gis'4.-- dis'8-. gis'4-- ais'4-- | % 26
  e'4.-- b8-. e'4.-- fis'8-. | % 27
  fis'4.-- cis'8-. fis'4-- gis'4-- \breathe | % 28
  b4.-- fis'8-. b4.-- cis'8-. | % 29
  cis'4.-- gis'8-. cis'4-- dis'4-- | % 30
  fis'4.-- cis'8-. fis'4.-- gis'8-. | % 31
  b4.--\ff fis'8-. b4-- cis'4-- | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 80" instrument = \markup { Baritone Saxophone — Year 3 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 80" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4. Play the accents sharply, make the chorus bigger than the verse, and let the key change lift the whole band." } \new Staff { \clef treble \compressMMRests \time 4/4 \key cis \minor \tempo "Driving rock" 4 = 126 \mark \default cis''8->\mf^\markup { \italic "straight eighths" } cis''8-. cis''8-. cis''8-. cis''8-> cis''8-. gis''8-. dis''8-. | % 1
  a'8-> a'8-. a'8-. a''8-. a'8-> e''8-. a'8-. b'8-. | % 2
  e''8-> e''8-. e''8-. e''8-. e''8-> e''8-. b'8-. fis''8-. | % 3
  b'8-> b'8-. b'8-. b''8-. b'8-> fis''8-. b'8-. cis''8-. | % 4
  cis''8-> cis''8-. cis''8-. cis''8-. cis''8-> cis''8-. gis''8-. dis''8-. \breathe | % 5
  a''8-> a''8-. a''8-. a''8-. a''8-> e''8-. a''8-. b''8-. | % 6
  fis''8-> fis''8-. fis''8-. fis''8-. fis''8-> fis''8-. cis''8-. gis''8-. | % 7
  gis''8-> gis''8-. gis''8-. gis''8-. gis''8-> dis''8-. gis''8-. a''8-. | % 8
  \break
  \key e \major \mark \default e''8->\f^\markup { \italic "chorus: open up" } e''8-. e''8-. e''8-. e''8-> e''8-. b'8-. fis''8-. | % 9
  b'8-> b'8-. b'8-. b''8-. b'8-> fis''8-. b'8-. cis''8-. \breathe | % 10
  cis''8-> cis''8-. cis''8-. cis''8-. cis''8-> cis''8-. gis''8-. dis''8-. | % 11
  a'8-> a'8-. a'8-. a''8-. a'8-> e''8-. a'8-. b'8-. | % 12
  e''8->\< e''8-. e''8-. e''8-. e''8-> e''8-. b'8-. fis''8-. | % 13
  b''8-> b''8-. b''8-. b''8-. b''8-> fis''8-. b''8-. b''8-. | % 14
  a''8-> a''8-. a''8-. a''8-. a''8-> a''8-. e''8-. b''8-. \breathe | % 15
  b'8->\! b'8-. b'8-. b''8-. b'8-> fis''8-. b'8-. cis''8-. | % 16
  \break
  \key cis \minor \mark \default cis''8->\mp cis''8-. cis''8-. cis''8-. cis''8-> cis''8-. gis''8-. dis''8-. | % 17
  a'8-> a'8-. a'8-. a''8-. a'8-> e''8-. a'8-. b'8-. | % 18
  e''8-> e''8-. e''8-. e''8-. e''8-> e''8-. b'8-. fis''8-. | % 19
  b'8-> b'8-. b'8-. b''8-. b'8-> fis''8-. b'8-. cis''8-. \breathe | % 20
  cis''8->\< cis''8-. cis''8-. cis''8-. cis''8-> cis''8-. gis''8-. dis''8-. | % 21
  a''8-> a''8-. a''8-. a''8-. a''8-> e''8-. a''8-. b''8-. | % 22
  fis''8-> fis''8-. fis''8-. fis''8-. fis''8-> fis''8-. cis''8-. gis''8-. | % 23
  cis''8->\! cis''8-. cis''8-. cis''8-. cis''8-> gis''8-. cis''8-. dis''8-. | % 24
  \break
  \key fis \major \mark \default fis'8->\ff^\markup { \italic "key change: lift" } fis'8-. fis'8-. fis'8-. fis'8-> fis'8-. cis'8-. gis'8-. \breathe | % 25
  cis'8-> cis'8-. cis'8-. cis'8-. cis'8-> gis'8-. cis'8-. dis'8-. | % 26
  dis'8-> dis'8-. dis'8-. dis'8-. dis'8-> dis'8-. ais8-. eis'8-. | % 27
  b8-> b8-. b8-. b'8-. b8-> fis'8-. b8-. cis'8-. | % 28
  fis'8-> fis'8-. fis'8-. fis'8-. fis'8-> fis'8-. cis'8-. gis'8-. | % 29
  cis'8-> cis'8-. cis'8-. cis'8-. cis'8-> gis'8-. cis'8-. dis'8-. \breathe | % 30
  b'8-> b'8-. b'8-. b'8-. b'8-> b'8-. fis'8-. b'8-. | % 31
  cis'8-> cis'8-. cis'8-. cis'8-. cis'8-> gis'8-. cis'8-. dis'8-. | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 100" instrument = \markup { Baritone Saxophone — Year 4 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 100" opus = "Count 7/8 as 2+2+3 and 5/4 as 3+2, keeping the eighth note constant. Read the new key signature at the finale before you play it." } \new Staff { \clef treble \compressMMRests \time 2,2,3 7/8 \key a \minor \tempo "Driving" 4 = 96 \mark \default a'8->\mf^\markup { \italic "2 + 2 + 3" } a'8-. a'8-> a'8-. a'8-> a'8-. e'8-. | % 1
  a'8-> a'8-. a'8-> a'8-. a'8-> a'8-. e'8-. | % 2
  d''8-> d''8-. d''8-> d''8-. d''8-> d''8-. a'8-. | % 3
  a'8-> a'8-. a'8-> a'8-. a'8-> a'8-. e'8-. | % 4
  f'8-> f'8-. f'8-> f'8-. f'8-> f'8-. c''8-. \breathe | % 5
  e'8-> e'8-. e'8-> e'8-. e'8-> e'8-. b'8-. | % 6
  e'8-> e'8-. e'8-> e'8-. e'8-> e'8-. b'8-. | % 7
  a'8-> a'8-. a'8-> a'8-. a'8-> a'8-. e'8-. | % 8
  \break
  \time 3,2 5/4 \key e \minor \tempo "Lyrical" 4 = 72 \mark \default e''2\p^\markup { \italic "legato" } e''4 e''2 \breathe | % 9
  b''2 b''4 b''2 | % 10
  c''2 c''4 c''2 | % 11
  a'2 a'4 a'2 \breathe | % 12
  e''2\< e''4 e''2 | % 13
  a'2 a'4 a'2 | % 14
  b'4 b'4 b'4 b'2 \breathe | % 15
  e''1~\! e''4 | % 16
  \break
  \time 2,2,3 7/8 \key a \minor \tempo "Tempo I" 4 = 96 \mark \default a'8->\f a'8-. a'8-> a'8-. a'8-> a'8-. e'8-. | % 17
  a'8-> a'8-. a'8-> a'8-. a'8-> a'8-. e'8-. | % 18
  d''8-> d''8-. d''8-> d''8-. d''8-> d''8-. a'8-. \breathe | % 19
  a'8-> a'8-. a'8-> a'8-. a'8-> a'8-. e'8-. | % 20
  f'8-> f'8-. f'8-> f'8-. f'8-> f'8-. c''8-. | % 21
  e'8-> e'8-. e'8-> e'8-. e'8-> e'8-. b'8-. | % 22
  e'8-> e'8-. e'8-> e'8-. e'8-> e'8-. b'8-. | % 23
  a'8-> a'8-. a'8-> a'8-. a'8-> a'8-. e'8-. \breathe | % 24
  \break
  \time 4/4 \key aes \major \tempo "Maestoso" 4 = 76 \mark \default aes'4-. r4 ees'4-. r4 | % 25
  des''4-. r4 aes'4-. r4 | % 26
  ees''4-. r4 bes'4-. r4 | % 27
  aes'4-. r4 ees'4-. r4 | % 28
  aes'4-.\< r4 ees'4-. r4 | % 29
  des''4-. r4 aes'4-. r4 | % 30
  ees''4-. r4 bes'4-. r4 | % 31
  aes''4-.\!\ff r4 ees''4-. r4 | % 32
 \bar "|." }
 } }

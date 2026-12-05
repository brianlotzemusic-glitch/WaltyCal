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

\bookpart { \header { title = "No. 1" instrument = \markup { Flute — Year 1 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Breathe together and keep every long note full and connected, with a steady half-note pulse. Listen across the band so the chords balance." } \new Staff { \clef treble \compressMMRests \time 4/4 \key bes \major \tempo "Andante" 4 = 72 \mark \default f'4\mp f'4 bes'2 | % 1
  g'4 g'4 bes'2 \breathe | % 2
  c''2 a'2 | % 3
  c''4 bes'4 a'2 \breathe | % 4
  f'4 f'4 bes'2 | % 5
  bes'4 bes'4 d''2 \breathe | % 6
  ees''4 d''4 c''4 a'4 | % 7
  bes'1 \breathe | % 8
  \break
  \mark \default f'4\mf f'4 bes'4 d''4 | % 9
  g'4 g'4 bes'4 ees''4 \breathe | % 10
  c''2 a'4 c''4 | % 11
  c''4 bes'4 a'2 \breathe | % 12
  f'4 f'4 bes'4 d''4 | % 13
  bes'4 bes'4 d''4 ees''4 \breathe | % 14
  ees''4 d''4 c''4 a'4 | % 15
  d''1 \breathe | % 16
  \break
  \key g \minor \mark \default d'4\p^\markup { \italic "dolce" } g'4 bes'2 | % 17
  bes'4 a'4 g'4 bes'4 \breathe | % 18
  c''2 g'2 | % 19
  a'4 fis'4 d'2 \breathe | % 20
  d'4\< g'4 bes'2 | % 21
  bes'2 d''2 \breathe | % 22
  c''4 ees''4 c''2 | % 23
  a'1\! \breathe | % 24
  \break
  \key bes \major \mark \default f'4\f f'4 bes'4 d''4 | % 25
  g'4 g'4 bes'4 ees''4 \breathe | % 26
  c''2 a'4 c''4 | % 27
  c''4 bes'4 a'2 \breathe | % 28
  d''2 bes'4 d''4 | % 29
  ees''2 bes'2 \breathe | % 30
  ees''4^\markup { \italic "rit." } d''4 c''4 a'4 | % 31
  bes'1\mf | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 25" opus = "Feel one beat to the bar: a gentle 'one', then two light pulses. Sing the slower middle section softly, then return to the first tempo." } \new Staff { \clef treble \compressMMRests \time 3/4 \key f \major \tempo "Moderato waltz" 4 = 120 \mark \default a'4\mf c''4 a'4 | % 1
  c''2 a'4 | % 2
  g'4 bes'4 g'4 | % 3
  a'2. \breathe | % 4
  bes'4 d''4 bes'4 | % 5
  d''4. bes'8 g'4 | % 6
  c''4 g'4 bes'4 | % 7
  f'2. \breathe | % 8
  \break
  \mark \default a'4\f c''8 d''8 c''4 | % 9
  c''4. a'8 f'4 | % 10
  g'4 bes'4 c''4 | % 11
  a'2. \breathe | % 12
  bes'4 d''8 bes'8 d''4 | % 13
  d''4. bes'8 g'4 | % 14
  c''4 bes'8 g'8 c'4 | % 15
  a'2. \breathe | % 16
  \break
  \key bes \major \tempo "Più calmo" 4 = 108 \mark \default d''2\p^\markup { \italic "dolce" } c''4 | % 17
  bes'2 g'4 | % 18
  f'2 a'4 | % 19
  a'2 \breathe f'4 | % 20
  g'2\< bes'4 | % 21
  c''2 bes'4 | % 22
  a'4\! bes'4 c''4 | % 23
  bes'2. \breathe | % 24
  \break
  \key f \major \tempo "A tempo" 4 = 120 \mark \default a'4\mf c''4 a'4 | % 25
  c''2 a'4 | % 26
  g'4 bes'4 g'4 | % 27
  a'2. \breathe | % 28
  bes'4\< d''4 bes'4 | % 29
  d''4. bes'8 g'4 | % 30
  c''4\! g'4 bes'4 | % 31
  f'2.\f | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 50" instrument = \markup { Flute — Year 1 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 50" opus = "Play the eighths short and the accents strong, and keep the march tempo steady. Make the trio smooth and legato, then drive into the finish." } \new Staff { \clef treble \compressMMRests \time 2/4 \key ees \major \tempo "March" 4 = 116 \mark \default ees'8-.\f ees'8-. g'8-. bes'8-. | % 1
  ees''4-> bes'4-> | % 2
  bes'8-. bes'8-. d''8-. bes'8-. | % 3
  bes'2-> | % 4
  \mark \default g'8-.\mf bes'8-. ees''4-> | % 5
  bes'8-. g'8-. ees'4-> \breathe | % 6
  aes'8-. c''8-. ees''4-> | % 7
  bes'4 g'4 | % 8
  \break
  d''8-. bes'8-. aes'8-. f'8-. | % 9
  g'4 ees'4 | % 10
  d''8-. bes'8-. aes'8-. f'8-. | % 11
  ees'2-> \breathe | % 12
  \mark \default c''4\f bes'4 | % 13
  aes'4 c''4 | % 14
  d''4 bes'4 | % 15
  ees''4 bes'4 | % 16
  \break
  c''4 bes'4 | % 17
  aes'4 c''4 \breathe | % 18
  d''8-. bes'8-. aes'8-. f'8-. | % 19
  ees'2-> | % 20
  \key aes \major \tempo "Trio" 4 = 108 \mark \default c''4(\p^\markup { \italic "legato" } ees''4) | % 21
  des''4( aes'4) | % 22
  ees''4.( c''8) | % 23
  bes'4( g'4) \breathe | % 24
  \break
  aes'4( c''4) | % 25
  bes'4( des''4) | % 26
  ees''8 des''8 bes'8 g'8 | % 27
  aes'2 | % 28
  \key ees \major \tempo "Più mosso" 4 = 126 \mark \default bes'8-.\ff^\markup { \italic "grandioso" } d''8-. bes'8-. aes'8-. | % 29
  ees''4-> bes'4-> \breathe | % 30
  d''4-> bes'4-> | % 31
  ees''2-> | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 75" opus = "Swing the eighth notes, long then short, over a relaxed, steady quarter-note pulse. Phrase the bridge softly and build into the last section." } \new Staff { \clef treble \compressMMRests \time 4/4 \key c \minor \tempo "Medium swing" 4 = 108 \mark \default c'4\mf^\markup { \italic "swing eighths" } ees'8 f'8 g'2 | % 1
  g'4 aes'8 g'8 ees'2 | % 2
  f'4 aes'8 c''8 aes'4 f'4 \breathe | % 3
  ees'2 g'4 r4 | % 4
  aes'4 c''8 ees''8 c''2 | % 5
  d''4 c''8 b'8 g'2 | % 6
  ees'4 g'4 c''2 \breathe | % 7
  b'4 g'4 d'2 | % 8
  \break
  \mark \default c'4 ees'8 f'8 g'2 | % 9
  g'4 aes'8 g'8 ees'2 \breathe | % 10
  f'4 aes'8 c''8 aes'4 f'4 | % 11
  ees'2 g'4 r4 | % 12
  aes'4 c''8 ees''8 c''2 | % 13
  d''4 c''8 b'8 g'2 | % 14
  ees'4 g'4 c''2 \breathe | % 15
  b'4 g'4 d'2 | % 16
  \break
  \key ees \major \mark \default g'4\mp^\markup { \italic "bridge" } bes'4 ees''2 | % 17
  aes'4 c''4 ees''2 \breathe | % 18
  bes'4 g'4 ees'2 | % 19
  f'4 aes'4 bes'2 | % 20
  f'4\< aes'4 c''2 \breathe | % 21
  bes'4 aes'4 f'2 | % 22
  g'4 bes'4 ees''4 bes'4 | % 23
  g'4\! b'4 d''2 \breathe | % 24
  \break
  \key c \minor \mark \default c'4\f ees'8 f'8 g'2 | % 25
  g'4 aes'8 g'8 ees'2 | % 26
  f'4 aes'8 c''8 aes'4 f'4 \breathe | % 27
  ees'2 g'4 r4 | % 28
  aes'4 c''8 ees''8 c''2 | % 29
  d''4 c''8 b'8 g'2 | % 30
  b'4^\markup { \italic "rit." } g'4 f'4 d'4 \breathe | % 31
  c'2\mf r2 | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 100" instrument = \markup { Flute — Year 1 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 100" opus = "The tempo and key change at nearly every rehearsal letter, so read each key signature and tempo mark before you play and keep the beat steady through every change." } \new Staff { \clef treble \compressMMRests \time 6/8 \key f \minor \tempo "Jig tempo" 4. = 84 \mark \default c''4.\mf^\markup { \italic "dancing" } aes'8 f'8 aes'8 | % 1
  c''8 des''8 c''8 aes'4. | % 2
  bes'4. des''8 bes'8 f'8 | % 3
  aes'4. f'4. | % 4
  g'4. e'4. \breathe | % 5
  c'8 f'8 aes'8 c''4. | % 6
  c''4. g'4. | % 7
  f'4. r4. | % 8
  \break
  \key aes \major \tempo "Lyrical" 4. = 72 \mark \default c''4.(\p^\markup { \italic "legato" } aes'4.) | % 9
  f'4.( aes'4.) | % 10
  des''4.( aes'4.) | % 11
  ees''4.( bes'4.) \breathe | % 12
  c''4.(\< ees''4.) | % 13
  c''4.( aes'4.) | % 14
  des''4.( bes'4.) | % 15
  aes'2.\! \breathe | % 16
  \break
  \time 2/2 \key ees \major \tempo "Maestoso" 2 = 80 \mark \default ees'2\f g'4 bes'4 | % 17
  aes'2 c''4 ees''4 | % 18
  bes'2 d''4 bes'4 | % 19
  ees''1 \breathe | % 20
  ees'4 g'4 bes'4 g'4 | % 21
  aes'4 c''4 ees''2 | % 22
  d''4 bes'4 aes'4 f'4 | % 23
  bes'2 g'2 \breathe | % 24
  \break
  \time 6/8 \key f \minor \tempo "Più mosso" 4. = 96 \mark \default c''4. aes'8 f'8 aes'8 | % 25
  c''8 des''8 c''8 aes'4. | % 26
  bes'4. des''8 bes'8 f'8 | % 27
  aes'4. f'4. | % 28
  g'4.\< e'4. \breathe | % 29
  c'8 f'8 aes'8 c''4. | % 30
  c''8\! g'8 c'8 e'8 g'8 c''8 | % 31
  f'2.\ff | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 60" instrument = \markup { Flute — Year 2 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 60" opus = "Lock your eighth notes to the rhythm section and keep the anticipations (the 'and' of 2 and 4) light and short. The last section turns to major, so let it shine." } \new Staff { \clef treble \compressMMRests \time 4/4 \key d \minor \tempo "Latin groove" 4 = 112 \mark \default d'4.\mf^\markup { \italic "light and bouncy" } f'8 a'4 f'4 | % 1
  a'4. bes'8 a'4 f'4 | % 2
  g'4. bes'8 d''4 bes'4 | % 3
  a'4. cis''8 a'2 \breathe | % 4
  d'4. f'8 a'4 d''4 | % 5
  bes'4. a'8 f'4 d'4 | % 6
  g'4. e'8 g'4 a'4 | % 7
  a'2 \breathe cis''4 a'4 | % 8
  \break
  \key f \major \mark \default a'4.\mp^\markup { \italic "sing" } c''8 a'4 f'4 | % 9
  bes'4. d''8 bes'4 g'4 | % 10
  c''4. e''8 c''4 g'4 \breathe | % 11
  f'2 a'2 | % 12
  d''4.\< c''8 a'4 f'4 | % 13
  bes'4. a'8 g'4 bes'4 | % 14
  c''4. e''8 g''4 c''4 \breathe | % 15
  f''2\! c''4 a'4 | % 16
  \break
  \key d \minor \mark \default d'4.\f f'8 a'4 f'4 | % 17
  a'4. bes'8 a'4 f'4 | % 18
  g'4. bes'8 d''4 bes'4 \breathe | % 19
  a'4. cis''8 a'2 | % 20
  d'4. f'8 a'4 d''4 | % 21
  bes'4. a'8 f'4 d'4 | % 22
  g'4. e'8 g'4 a'4 \breathe | % 23
  a'2 cis''4 a'4 | % 24
  \break
  \key d \major \mark \default d'4.^\markup { \italic "brighter" } fis'8 a'4 d''4 | % 25
  b'4. a'8 fis'4 d'4 | % 26
  g'4. b'8 d''4 g'4 \breathe | % 27
  a'4. cis''8 a'2 | % 28
  d'4. fis'8 a'4 d''4 | % 29
  e''4. d''8 b'4 g'4 | % 30
  a'4. cis''8 a'4 e'4 \breathe | % 31
  d''1\ff | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 80" instrument = \markup { Flute — Year 3 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 80" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4. Play the accents sharply, make the chorus bigger than the verse, and let the key change lift the whole band." } \new Staff { \clef treble \compressMMRests \time 4/4 \key e \minor \tempo "Driving rock" 4 = 126 \mark \default b'4.\mf^\markup { \italic "straight eighths" } g'8 e'4 g'4 | % 1
  c''4. b'8 g'4 e'4 | % 2
  g'4. b'8 d''4 b'4 | % 3
  d''4. b'8 fis'4 a'4 | % 4
  e''4. d''8 b'4 g'4 \breathe | % 5
  c''4. b'8 g'4 b'4 | % 6
  a'4. c''8 e''4 c''4 | % 7
  b'2 dis''4 b'4 | % 8
  \break
  \key g \major \mark \default g'4.\f^\markup { \italic "chorus: open up" } b'8 d''2 | % 9
  d''4. fis''8 d''4 a'4 \breathe | % 10
  e''4. d''8 b'4 g'4 | % 11
  c''4. e''8 g''4 e''4 | % 12
  g'4.\< b'8 d''4 g''4 | % 13
  a''4. g''8 fis''4 d''4 | % 14
  c''4. b'8 c''4 e''4 \breathe | % 15
  d''1\! | % 16
  \break
  \key e \minor \mark \default b'4.\mp g'8 e'4 g'4 | % 17
  c''4. b'8 g'4 e'4 | % 18
  g'4. b'8 d''4 b'4 | % 19
  d''4. b'8 fis'4 a'4 \breathe | % 20
  e''4.\< d''8 b'4 g'4 | % 21
  c''4. b'8 g'4 b'4 | % 22
  a'4. c''8 e''4 c''4 | % 23
  e'1\! | % 24
  \break
  \key a \major \mark \default a'4.\ff^\markup { \italic "key change: lift" } cis''8 e''2 \breathe | % 25
  e''4. gis''8 e''4 b'4 | % 26
  fis''4. e''8 cis''4 a'4 | % 27
  d''4. fis''8 a''4 fis''4 | % 28
  a'4. cis''8 e''4 a''4 | % 29
  e''4. a''8 gis''4 e''4 \breathe | % 30
  d''4. cis''8 d''4 fis''4 | % 31
  e''1 | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 100" instrument = \markup { Flute — Year 4 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 100" opus = "Count 7/8 as 2+2+3 and 5/4 as 3+2, keeping the eighth note constant. Read the new key signature at the finale before you play it." } \new Staff { \clef treble \compressMMRests \time 2,2,3 7/8 \key c \minor \tempo "Driving" 4 = 96 \mark \default c'4\mf^\markup { \italic "2 + 2 + 3" } ees'4 g'4. | % 1
  g'4 f'4 ees'4. | % 2
  f'4 aes'4 c''4. | % 3
  g'4 ees'4 c'4. | % 4
  aes'4 c''4 ees''4. \breathe | % 5
  d''4 f''4 g''4. | % 6
  b'4 g'4 d''4. | % 7
  c''2. r8 | % 8
  \break
  \time 3,2 5/4 \key g \minor \tempo "Lyrical" 4 = 72 \mark \default d''2\p^\markup { \italic "legato" } bes'4 g'2 \breathe | % 9
  a'2 c''4 d''2 | % 10
  bes'2 g''4 ees''2 | % 11
  c''2 ees''4 c''2 \breathe | % 12
  d''2\< bes'4 d''2 | % 13
  g''2 ees''4 c''2 | % 14
  a'4 c''4 fis''4 d''2 \breathe | % 15
  g'1\! r4 | % 16
  \break
  \time 2,2,3 7/8 \key c \minor \tempo "Tempo I" 4 = 96 \mark \default c'4\f ees'4 g'4. | % 17
  g'4 f'4 ees'4. | % 18
  f'4 aes'4 c''4. | % 19
  g'4 ees'4 c'4. | % 20
  aes'4 c''4 ees''4. \breathe | % 21
  d''4 f''4 g''4. | % 22
  b'4 g'4 d''4. | % 23
  c''2. r8 | % 24
  \break
  \time 4/4 \key b \major \tempo "Maestoso" 4 = 76 \mark \default b'4 b'8 cis''8 dis''4 fis''4 | % 25
  gis''4 fis''4 e''2 \breathe | % 26
  fis''4 ais''8 fis''8 cis''2 | % 27
  b''1 | % 28
  dis''4\< fis''4 b''4 dis'''4 | % 29
  e'''4 dis'''4 cis'''4 b''4 \breathe | % 30
  ais''4 fis''4 e''4 cis''4 | % 31
  b''2\!\ff b'2 | % 32
 \bar "|." }
 } }

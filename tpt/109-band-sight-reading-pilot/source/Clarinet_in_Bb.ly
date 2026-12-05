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

\bookpart { \header { title = "No. 1" instrument = \markup { Clarinet in B\flat — Year 1 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Breathe together and keep every long note full and connected, with a steady half-note pulse. Listen across the band so the chords balance." } \new Staff { \clef treble \compressMMRests \time 4/4 \key c \major \tempo "Andante" 4 = 72 \mark \default g'4\mp g'4 c''2 | % 1
  a'4 a'4 c''2 \breathe | % 2
  d''2 b'2 | % 3
  d''4 c''4 b'2 \breathe | % 4
  g'4 g'4 c''2 | % 5
  c''4 c''4 e''2 \breathe | % 6
  f''4 e''4 d''4 b'4 | % 7
  c''1 \breathe | % 8
  \break
  \mark \default g'4\mf g'4 c''4 e''4 | % 9
  a'4 a'4 c''4 f''4 \breathe | % 10
  d''2 b'4 d''4 | % 11
  d''4 c''4 b'2 \breathe | % 12
  g'4 g'4 c''4 e''4 | % 13
  c''4 c''4 e''4 f''4 \breathe | % 14
  f''4 e''4 d''4 b'4 | % 15
  e''1 \breathe | % 16
  \break
  \key a \minor \mark \default e'4\p^\markup { \italic "dolce" } a'4 c''2 | % 17
  c''4 b'4 a'4 c''4 \breathe | % 18
  d''2 a'2 | % 19
  b'4 gis'4 e'2 \breathe | % 20
  e'4\< a'4 c''2 | % 21
  c''2 e''2 \breathe | % 22
  d''4 f''4 d''2 | % 23
  b'1\! \breathe | % 24
  \break
  \key c \major \mark \default g'4\f g'4 c''4 e''4 | % 25
  a'4 a'4 c''4 f''4 \breathe | % 26
  d''2 b'4 d''4 | % 27
  d''4 c''4 b'2 \breathe | % 28
  e''2 c''4 e''4 | % 29
  f''2 c''2 \breathe | % 30
  f''4^\markup { \italic "rit." } e''4 d''4 b'4 | % 31
  c''1\mf | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 25" opus = "Feel one beat to the bar: a gentle 'one', then two light pulses. Sing the slower middle section softly, then return to the first tempo." } \new Staff { \clef treble \compressMMRests \time 3/4 \key g \major \tempo "Moderato waltz" 4 = 120 \mark \default b'4\mf d''4 b'4 | % 1
  d''2 b'4 | % 2
  a'4 c''4 a'4 | % 3
  b'2. \breathe | % 4
  c''4 e''4 c''4 | % 5
  e''4. c''8 a'4 | % 6
  d''4 a'4 c''4 | % 7
  g'2. \breathe | % 8
  \break
  \mark \default b'4\f d''8 e''8 d''4 | % 9
  d''4. b'8 g'4 | % 10
  a'4 c''4 d''4 | % 11
  b'2. \breathe | % 12
  c''4 e''8 c''8 e''4 | % 13
  e''4. c''8 a'4 | % 14
  d''4 c''8 a'8 d'4 | % 15
  b'2. \breathe | % 16
  \break
  \key c \major \tempo "Più calmo" 4 = 108 \mark \default e''2\p^\markup { \italic "dolce" } d''4 | % 17
  c''2 a'4 | % 18
  g'2 b'4 | % 19
  b'2 \breathe g'4 | % 20
  a'2\< c''4 | % 21
  d''2 c''4 | % 22
  b'4\! c''4 d''4 | % 23
  c''2. \breathe | % 24
  \break
  \key g \major \tempo "A tempo" 4 = 120 \mark \default b'4\mf d''4 b'4 | % 25
  d''2 b'4 | % 26
  a'4 c''4 a'4 | % 27
  b'2. \breathe | % 28
  c''4\< e''4 c''4 | % 29
  e''4. c''8 a'4 | % 30
  d''4\! a'4 c''4 | % 31
  g'2.\f | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 50" instrument = \markup { Clarinet in B\flat — Year 1 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 50" opus = "Play the eighths short and the accents strong, and keep the march tempo steady. Make the trio smooth and legato, then drive into the finish." } \new Staff { \clef treble \compressMMRests \time 2/4 \key f \major \tempo "March" 4 = 116 \mark \default f'8-.\f f'8-. a'8-. c''8-. | % 1
  f''4-> c''4-> | % 2
  c''8-. c''8-. e''8-. c''8-. | % 3
  c''2-> | % 4
  \mark \default a'8-.\mf c''8-. f''4-> | % 5
  c''8-. a'8-. f'4-> \breathe | % 6
  bes'8-. d''8-. f''4-> | % 7
  c''4 a'4 | % 8
  \break
  e''8-. c''8-. bes'8-. g'8-. | % 9
  a'4 f'4 | % 10
  e''8-. c''8-. bes'8-. g'8-. | % 11
  f'2-> \breathe | % 12
  \mark \default d''4\f c''4 | % 13
  bes'4 d''4 | % 14
  e''4 c''4 | % 15
  f''4 c''4 | % 16
  \break
  d''4 c''4 | % 17
  bes'4 d''4 \breathe | % 18
  e''8-. c''8-. bes'8-. g'8-. | % 19
  f'2-> | % 20
  \key bes \major \tempo "Trio" 4 = 108 \mark \default d''4(\p^\markup { \italic "legato" } f''4) | % 21
  ees''4( bes'4) | % 22
  f''4.( d''8) | % 23
  c''4( a'4) \breathe | % 24
  \break
  bes'4( d''4) | % 25
  c''4( ees''4) | % 26
  f''8 ees''8 c''8 a'8 | % 27
  bes'2 | % 28
  \key f \major \tempo "Più mosso" 4 = 126 \mark \default c''8-.\ff^\markup { \italic "grandioso" } e''8-. c''8-. bes'8-. | % 29
  f''4-> c''4-> \breathe | % 30
  e''4-> c''4-> | % 31
  f''2-> | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 75" opus = "Swing the eighth notes, long then short, over a relaxed, steady quarter-note pulse. Phrase the bridge softly and build into the last section." } \new Staff { \clef treble \compressMMRests \time 4/4 \key d \minor \tempo "Medium swing" 4 = 108 \mark \default d'4\mf^\markup { \italic "swing eighths" } f'8 g'8 a'2 | % 1
  a'4 bes'8 a'8 f'2 | % 2
  g'4 bes'8 d''8 bes'4 g'4 \breathe | % 3
  f'2 a'4 r4 | % 4
  bes'4 d''8 f''8 d''2 | % 5
  e''4 d''8 cis''8 a'2 | % 6
  f'4 a'4 d''2 \breathe | % 7
  cis''4 a'4 e'2 | % 8
  \break
  \mark \default d'4 f'8 g'8 a'2 | % 9
  a'4 bes'8 a'8 f'2 \breathe | % 10
  g'4 bes'8 d''8 bes'4 g'4 | % 11
  f'2 a'4 r4 | % 12
  bes'4 d''8 f''8 d''2 | % 13
  e''4 d''8 cis''8 a'2 | % 14
  f'4 a'4 d''2 \breathe | % 15
  cis''4 a'4 e'2 | % 16
  \break
  \key f \major \mark \default a'4\mp^\markup { \italic "bridge" } c''4 f''2 | % 17
  bes'4 d''4 f''2 \breathe | % 18
  c''4 a'4 f'2 | % 19
  g'4 bes'4 c''2 | % 20
  g'4\< bes'4 d''2 \breathe | % 21
  c''4 bes'4 g'2 | % 22
  a'4 c''4 f''4 c''4 | % 23
  a'4\! cis''4 e''2 \breathe | % 24
  \break
  \key d \minor \mark \default d'4\f f'8 g'8 a'2 | % 25
  a'4 bes'8 a'8 f'2 | % 26
  g'4 bes'8 d''8 bes'4 g'4 \breathe | % 27
  f'2 a'4 r4 | % 28
  bes'4 d''8 f''8 d''2 | % 29
  e''4 d''8 cis''8 a'2 | % 30
  cis''4^\markup { \italic "rit." } a'4 g'4 e'4 \breathe | % 31
  d'2\mf r2 | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 100" instrument = \markup { Clarinet in B\flat — Year 1 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 100" opus = "The tempo and key change at nearly every rehearsal letter, so read each key signature and tempo mark before you play and keep the beat steady through every change." } \new Staff { \clef treble \compressMMRests \time 6/8 \key g \minor \tempo "Jig tempo" 4. = 84 \mark \default d''4.\mf^\markup { \italic "dancing" } bes'8 g'8 bes'8 | % 1
  d''8 ees''8 d''8 bes'4. | % 2
  c''4. ees''8 c''8 g'8 | % 3
  bes'4. g'4. | % 4
  a'4. fis'4. \breathe | % 5
  d'8 g'8 bes'8 d''4. | % 6
  d''4. a'4. | % 7
  g'4. r4. | % 8
  \break
  \key bes \major \tempo "Lyrical" 4. = 72 \mark \default d''4.(\p^\markup { \italic "legato" } bes'4.) | % 9
  g'4.( bes'4.) | % 10
  ees''4.( bes'4.) | % 11
  f''4.( c''4.) \breathe | % 12
  d''4.(\< f''4.) | % 13
  d''4.( bes'4.) | % 14
  ees''4.( c''4.) | % 15
  bes'2.\! \breathe | % 16
  \break
  \time 2/2 \key f \major \tempo "Maestoso" 2 = 80 \mark \default f'2\f a'4 c''4 | % 17
  bes'2 d''4 f''4 | % 18
  c''2 e''4 c''4 | % 19
  f''1 \breathe | % 20
  f'4 a'4 c''4 a'4 | % 21
  bes'4 d''4 f''2 | % 22
  e''4 c''4 bes'4 g'4 | % 23
  c''2 a'2 \breathe | % 24
  \break
  \time 6/8 \key g \minor \tempo "Più mosso" 4. = 96 \mark \default d''4. bes'8 g'8 bes'8 | % 25
  d''8 ees''8 d''8 bes'4. | % 26
  c''4. ees''8 c''8 g'8 | % 27
  bes'4. g'4. | % 28
  a'4.\< fis'4. \breathe | % 29
  d'8 g'8 bes'8 d''4. | % 30
  d''8\! a'8 d'8 fis'8 a'8 d''8 | % 31
  g'2.\ff | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 60" instrument = \markup { Clarinet in B\flat — Year 2 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 60" opus = "Lock your eighth notes to the rhythm section and keep the anticipations (the 'and' of 2 and 4) light and short. The last section turns to major, so let it shine." } \new Staff { \clef treble \compressMMRests \time 4/4 \key e \minor \tempo "Latin groove" 4 = 112 \mark \default e'4.\mf^\markup { \italic "light and bouncy" } g'8 b'4 g'4 | % 1
  b'4. c''8 b'4 g'4 | % 2
  a'4. c''8 e''4 c''4 | % 3
  b'4. dis''8 b'2 \breathe | % 4
  e'4. g'8 b'4 e''4 | % 5
  c''4. b'8 g'4 e'4 | % 6
  a'4. fis'8 a'4 b'4 | % 7
  b'2 \breathe dis''4 b'4 | % 8
  \break
  \key g \major \mark \default b'4.\mp^\markup { \italic "sing" } d''8 b'4 g'4 | % 9
  c''4. e''8 c''4 a'4 | % 10
  d''4. fis''8 d''4 a'4 \breathe | % 11
  g'2 b'2 | % 12
  e''4.\< d''8 b'4 g'4 | % 13
  c''4. b'8 a'4 c''4 | % 14
  d''4. fis''8 a''4 d''4 \breathe | % 15
  g''2\! d''4 b'4 | % 16
  \break
  \key e \minor \mark \default e'4.\f g'8 b'4 g'4 | % 17
  b'4. c''8 b'4 g'4 | % 18
  a'4. c''8 e''4 c''4 \breathe | % 19
  b'4. dis''8 b'2 | % 20
  e'4. g'8 b'4 e''4 | % 21
  c''4. b'8 g'4 e'4 | % 22
  a'4. fis'8 a'4 b'4 \breathe | % 23
  b'2 dis''4 b'4 | % 24
  \break
  \key e \major \mark \default e'4.^\markup { \italic "brighter" } gis'8 b'4 e''4 | % 25
  cis''4. b'8 gis'4 e'4 | % 26
  a'4. cis''8 e''4 a'4 \breathe | % 27
  b'4. dis''8 b'2 | % 28
  e'4. gis'8 b'4 e''4 | % 29
  fis''4. e''8 cis''4 a'4 | % 30
  b'4. dis''8 b'4 fis'4 \breathe | % 31
  e''1\ff | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 80" instrument = \markup { Clarinet in B\flat — Year 3 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 80" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4. Play the accents sharply, make the chorus bigger than the verse, and let the key change lift the whole band." } \new Staff { \clef treble \compressMMRests \time 4/4 \key fis \minor \tempo "Driving rock" 4 = 126 \mark \default cis''4.\mf^\markup { \italic "straight eighths" } a'8 fis'4 a'4 | % 1
  d''4. cis''8 a'4 fis'4 | % 2
  a'4. cis''8 e''4 cis''4 | % 3
  e''4. cis''8 gis'4 b'4 | % 4
  fis''4. e''8 cis''4 a'4 \breathe | % 5
  d''4. cis''8 a'4 cis''4 | % 6
  b'4. d''8 fis''4 d''4 | % 7
  cis''2 eis''4 cis''4 | % 8
  \break
  \key a \major \mark \default a'4.\f^\markup { \italic "chorus: open up" } cis''8 e''2 | % 9
  e''4. gis''8 e''4 b'4 \breathe | % 10
  fis''4. e''8 cis''4 a'4 | % 11
  d''4. fis''8 a''4 fis''4 | % 12
  a'4.\< cis''8 e''4 a''4 | % 13
  b''4. a''8 gis''4 e''4 | % 14
  d''4. cis''8 d''4 fis''4 \breathe | % 15
  e''1\! | % 16
  \break
  \key fis \minor \mark \default cis''4.\mp a'8 fis'4 a'4 | % 17
  d''4. cis''8 a'4 fis'4 | % 18
  a'4. cis''8 e''4 cis''4 | % 19
  e''4. cis''8 gis'4 b'4 \breathe | % 20
  fis''4.\< e''8 cis''4 a'4 | % 21
  d''4. cis''8 a'4 cis''4 | % 22
  b'4. d''8 fis''4 d''4 | % 23
  fis'1\! | % 24
  \break
  \key b \major \mark \default b'4.\ff^\markup { \italic "key change: lift" } dis''8 fis''2 \breathe | % 25
  fis''4. ais''8 fis''4 cis''4 | % 26
  gis''4. fis''8 dis''4 b'4 | % 27
  e''4. gis''8 b''4 gis''4 | % 28
  b'4. dis''8 fis''4 b''4 | % 29
  fis''4. b''8 ais''4 fis''4 \breathe | % 30
  e''4. dis''8 e''4 gis''4 | % 31
  fis''1 | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 100" instrument = \markup { Clarinet in B\flat — Year 4 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 100" opus = "Count 7/8 as 2+2+3 and 5/4 as 3+2, keeping the eighth note constant. Read the new key signature at the finale before you play it." } \new Staff { \clef treble \compressMMRests \time 2,2,3 7/8 \key d \minor \tempo "Driving" 4 = 96 \mark \default d'4\mf^\markup { \italic "2 + 2 + 3" } f'4 a'4. | % 1
  a'4 g'4 f'4. | % 2
  g'4 bes'4 d''4. | % 3
  a'4 f'4 d'4. | % 4
  bes'4 d''4 f''4. \breathe | % 5
  e''4 g''4 a''4. | % 6
  cis''4 a'4 e''4. | % 7
  d''2. r8 | % 8
  \break
  \time 3,2 5/4 \key a \minor \tempo "Lyrical" 4 = 72 \mark \default e''2\p^\markup { \italic "legato" } c''4 a'2 \breathe | % 9
  b'2 d''4 e''2 | % 10
  c''2 a''4 f''2 | % 11
  d''2 f''4 d''2 \breathe | % 12
  e''2\< c''4 e''2 | % 13
  a''2 f''4 d''2 | % 14
  b'4 d''4 gis''4 e''2 \breathe | % 15
  a'1\! r4 | % 16
  \break
  \time 2,2,3 7/8 \key d \minor \tempo "Tempo I" 4 = 96 \mark \default d'4\f f'4 a'4. | % 17
  a'4 g'4 f'4. | % 18
  g'4 bes'4 d''4. | % 19
  a'4 f'4 d'4. | % 20
  bes'4 d''4 f''4. \breathe | % 21
  e''4 g''4 a''4. | % 22
  cis''4 a'4 e''4. | % 23
  d''2. r8 | % 24
  \break
  \time 4/4 \key cis \major \tempo "Maestoso" 4 = 76 \mark \default cis'4 cis'8 dis'8 eis'4 gis'4 | % 25
  ais'4 gis'4 fis'2 \breathe | % 26
  gis'4 bis'8 gis'8 dis'2 | % 27
  cis''1 | % 28
  eis'4\< gis'4 cis''4 eis''4 | % 29
  fis''4 eis''4 dis''4 cis''4 \breathe | % 30
  bis'4 gis'4 fis'4 dis'4 | % 31
  cis''2\!\ff cis'2 | % 32
 \bar "|." }
 } }

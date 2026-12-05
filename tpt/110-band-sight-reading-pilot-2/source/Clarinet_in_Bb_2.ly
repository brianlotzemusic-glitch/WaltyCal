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

\bookpart { \header { title = "No. 1" instrument = \markup { Clarinet in B\flat 2 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Breathe together and keep every long note full and connected, with a steady half-note pulse. Listen across the band so the chords balance." } \new Staff { \clef treble \compressMMRests \time 4/4 \key c \major \tempo "Andante" 4 = 72 \mark \default e''4\mp e''4 e''2 | % 1
  f''4 f''4 f''2 \breathe | % 2
  f''2 d''2 | % 3
  b'4 b'4 b'2 \breathe | % 4
  e''4 e''4 e''2 | % 5
  e''4 e''4 e''2 \breathe | % 6
  d''4 d''4 d''4 d''4 | % 7
  e''1 \breathe | % 8
  \break
  \mark \default e''4\mf e''4 e''4 e''4 | % 9
  f''4 f''4 f''4 f''4 \breathe | % 10
  f''2 d''4 d''4 | % 11
  b'4 b'4 b'2 \breathe | % 12
  e''4 e''4 e''4 e''4 | % 13
  e''4 e''4 e''4 e''4 \breathe | % 14
  d''4 d''4 b'4 b'4 | % 15
  c''1 \breathe | % 16
  \break
  \key a \minor \mark \default c''4\p^\markup { \italic "dolce" } c''4 c''2 | % 17
  a'4 a'4 a'4 a'4 \breathe | % 18
  a'2 a'2 | % 19
  gis'4 gis'4 gis'2 \breathe | % 20
  c''4\< c''4 c''2 | % 21
  c''2 c''2 \breathe | % 22
  a'4 a'4 a'2 | % 23
  g'1\! \breathe | % 24
  \break
  \key c \major \mark \default e''4\f e''4 e''4 e''4 | % 25
  f''4 f''4 f''4 f''4 \breathe | % 26
  f''2 d''4 d''4 | % 27
  b'4 b'4 b'2 \breathe | % 28
  c''2 c''4 c''4 | % 29
  c''2 c''2 \breathe | % 30
  d''4^\markup { \italic "rit." } d''4 d''4 d''4 | % 31
  e''1\mf | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 100" opus = "Lock your eighth notes to the rhythm section and keep the anticipations (the 'and' of 2 and 4) light and short. The last section turns to major, so let it shine." } \new Staff { \clef treble \compressMMRests \time 4/4 \key e \minor \tempo "Latin groove" 4 = 112 \mark \default r8 b'8-.\mf^\markup { \italic "light and bouncy" } r8 b'8-. r8 b'8-. r8 b'8-. | % 1
  r8 b'8-. r8 b'8-. r4 b'4-. | % 2
  r8 c''8-. r8 c''8-. r8 c''8-. r8 c''8-. | % 3
  r8 dis''8-. r8 dis''8-. r4 dis''4-. | % 4
  r8 e''8-. r8 e''8-. r8 e''8-. r8 e''8-. | % 5
  r8 e''8-. r8 e''8-. r4 e''4-. | % 6
  r8 c''8-. r8 c''8-. r8 c''8-. r8 c''8-. | % 7
  r8 dis''8-. r8 dis''8-. r4 dis''4-. | % 8
  \break
  \key g \major \mark \default r8 d''8-.\mp^\markup { \italic "sing" } r8 d''8-. r8 d''8-. r8 d''8-. | % 9
  r8 c''8-. r8 c''8-. r4 c''4-. | % 10
  r8 c''8-. r8 c''8-. r8 c''8-. r8 c''8-. | % 11
  r8 b'8-. r8 b'8-. r4 b'4-. | % 12
  r8 b'8-.\< r8 b'8-. r8 b'8-. r8 b'8-. | % 13
  r8 c''8-. r8 c''8-. r4 c''4-. | % 14
  r8 c''8-. r8 c''8-. r8 c''8-. r8 c''8-. | % 15
  r8 b'8-.\! r8 b'8-. r4 b'4-. | % 16
  \break
  \key e \minor \mark \default r8 g'8-.\f r8 g'8-. r8 g'8-. r8 g'8-. | % 17
  r8 g'8-. r8 g'8-. r4 g'4-. | % 18
  r8 a'8-. r8 a'8-. r8 a'8-. r8 a'8-. | % 19
  r8 a'8-. r8 a'8-. r4 a'4-. | % 20
  r8 g'8-. r8 g'8-. r8 g'8-. r8 g'8-. | % 21
  r8 g'8-. r8 g'8-. r4 g'4-. | % 22
  r8 a'8-. r8 a'8-. r8 a'8-. r8 a'8-. | % 23
  r8 a'8-. r8 a'8-. r4 a'4-. | % 24
  \break
  \key e \major \mark \default r8 e''8-.^\markup { \italic "brighter" } r8 e''8-. r8 e''8-. r8 e''8-. | % 25
  r8 e''8-. r8 e''8-. r4 e''4-. | % 26
  r8 cis''8-. r8 cis''8-. r8 cis''8-. r8 cis''8-. | % 27
  r8 dis''8-. r8 dis''8-. r4 dis''4-. | % 28
  r8 e''8-. r8 e''8-. r8 e''8-. r8 e''8-. | % 29
  r8 cis''8-. r8 cis''8-. r4 cis''4-. | % 30
  r8 dis''8-. r8 dis''8-. r8 dis''8-. r8 dis''8-. | % 31
  r8 e''8-.\ff r8 e''8-. r4 e''4-. | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 1" instrument = \markup { Clarinet in B\flat 2 — Band Sight-Reading: Book 1 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Swing the eighth notes, long then short, over a relaxed, steady quarter-note pulse. Phrase the bridge softly and build into the last section." } \new Staff { \clef treble \compressMMRests \time 4/4 \key d \minor \tempo "Medium swing" 4 = 108 \mark \default r4 f''4-.\mf^\markup { \italic "swing eighths" } r4 f''4-. | % 1
  f''4.-- f''8-. r2 | % 2
  r4 d''4-. r4 d''4-. | % 3
  d''4.-- d''8-. r2 | % 4
  r4 d''4-. r4 d''4-. | % 5
  cis''4.-- cis''8-. r2 | % 6
  r4 d''4-. r4 d''4-. | % 7
  e''4.-- e''8-. r2 | % 8
  \break
  \mark \default r4 f''4-. r4 f''4-. | % 9
  f''4.-- f''8-. r2 | % 10
  r4 d''4-. r4 d''4-. | % 11
  d''4.-- d''8-. r2 | % 12
  r4 d''4-. r4 d''4-. | % 13
  cis''4.-- cis''8-. r2 | % 14
  r4 d''4-. r4 d''4-. | % 15
  e''4.-- e''8-. r2 | % 16
  \break
  \key f \major \mark \default r4 f'4-.\mp^\markup { \italic "bridge" } r4 f'4-. | % 17
  r4 f'4-. r4 f'4-. | % 18
  r4 f'4-. r4 f'4-. | % 19
  r4 e'4-. r4 e'4-. | % 20
  r4 d'4-.\< r4 d'4-. | % 21
  r4 e'4-. r4 e'4-. | % 22
  r4 f'4-. r4 f'4-. | % 23
  r4 g'4-.\! r4 g'4-. | % 24
  \break
  \key d \minor \mark \default r4 f''4-.\f r4 f''4-. | % 25
  f''4.-- f''8-. r2 | % 26
  r4 d''4-. r4 d''4-. | % 27
  d''4.-- d''8-. r2 | % 28
  r4 d''4-. r4 d''4-. | % 29
  cis''4.-- cis''8-. r2 | % 30
  r4 e''4-.^\markup { \italic "rit." } r4 e''4-. | % 31
  f''4.--\mf f''8-. r2 | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 100" opus = "Count 7/8 as 2+2+3 and 5/4 as 3+2, keeping the eighth note constant. Read the new key signature at the finale before you play it." } \new Staff { \clef treble \compressMMRests \time 2,2,3 7/8 \key d \minor \tempo "Driving" 4 = 96 \mark \default f'4->\mf^\markup { \italic "2 + 2 + 3" } f'4-> f'4.-> | % 1
  f'4-> f'4-> f'4.-> | % 2
  g'4-> g'4-> g'4.-> | % 3
  f'4-> f'4-> f'4.-> | % 4
  f'4-> f'4-> f'4.-> \breathe | % 5
  g'4-> g'4-> g'4.-> | % 6
  g'4-> g'4-> g'4.-> | % 7
  f'4-> f'4-> f'4.-> | % 8
  \break
  \time 3,2 5/4 \key a \minor \tempo "Lyrical" 4 = 72 \mark \default a'2\p^\markup { \italic "legato" } a'4 a'2 \breathe | % 9
  gis'2 gis'4 gis'2 | % 10
  a'2 a'4 a'2 | % 11
  a'2 a'4 a'2 \breathe | % 12
  c''2\< c''4 c''2 | % 13
  d''2 d''4 d''2 | % 14
  d''4 d''4 d''4 d''2 \breathe | % 15
  c''1~\! c''4 | % 16
  \break
  \time 2,2,3 7/8 \key d \minor \tempo "Tempo I" 4 = 96 \mark \default f'4->\f f'4-> f'4.-> | % 17
  f'4-> f'4-> f'4.-> | % 18
  g'4-> g'4-> g'4.-> \breathe | % 19
  f'4-> f'4-> f'4.-> | % 20
  f'4-> f'4-> f'4.-> | % 21
  g'4-> g'4-> g'4.-> | % 22
  g'4-> g'4-> g'4.-> | % 23
  f'4-> f'4-> f'4.-> | % 24
  \break
  \time 4/4 \key cis \major \tempo "Maestoso" 4 = 76 \mark \default r4 eis'4-. r4 eis'4-. | % 25
  r4 fis'4-. r4 fis'4-. | % 26
  r4 fis'4-. r4 fis'4-. | % 27
  r4 eis'4-. r4 eis'4-. | % 28
  r4 gis'4-.\< r4 gis'4-. | % 29
  r4 fis'4-. r4 fis'4-. | % 30
  r4 fis'4-. r4 fis'4-. | % 31
  r4 eis'4-.\!\ff r4 eis'4-. | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 50" instrument = \markup { Clarinet in B\flat 2 — Band Sight-Reading: Book 2 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 50" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4. Play the accents sharply, make the chorus bigger than the verse, and let the key change lift the whole band." } \new Staff { \clef treble \compressMMRests \time 4/4 \key fis \minor \tempo "Driving rock" 4 = 126 \mark \default r4 fis''4->\mf^\markup { \italic "straight eighths" } r4 fis''4-> | % 1
  r4 fis''4-> r4 fis''4-> | % 2
  r4 cis''4-> r4 cis''4-> | % 3
  r4 b'4-> r4 b'8-> b'8-> | % 4
  r4 a'4-> r4 a'4-> | % 5
  r4 d''4-> r4 d''4-> | % 6
  r4 d''4-> r4 d''4-> | % 7
  r4 cis''4-> r4 cis''8-> cis''8-> | % 8
  \break
  \key a \major \mark \default r4 a'4->\f^\markup { \italic "chorus: open up" } r4 a'4-> | % 9
  r4 gis'4-> r4 gis'4-> | % 10
  r4 fis'4-> r4 fis'4-> | % 11
  r4 fis'4-> r4 fis'8-> fis'8-> | % 12
  r4 cis'4->\< r4 cis'4-> | % 13
  r4 e'4-> r4 e'4-> | % 14
  r4 fis'4-> r4 fis'4-> | % 15
  r4 e'4->\! r4 e'8-> e'8-> | % 16
  \break
  \key fis \minor \mark \default r4 a'4->\mp r4 a'4-> | % 17
  r4 a'4-> r4 a'4-> | % 18
  r4 a'4-> r4 a'4-> | % 19
  r4 gis'4-> r4 gis'8-> gis'8-> | % 20
  r4 fis'4->\< r4 fis'4-> | % 21
  r4 fis'4-> r4 fis'4-> | % 22
  r4 d'4-> r4 d'4-> | % 23
  r4 cis'4->\! r4 cis'8-> cis'8-> | % 24
  \break
  \key b \major \mark \default r4 dis''4->\ff^\markup { \italic "key change: lift" } r4 dis''4-> | % 25
  r4 cis''4-> r4 cis''4-> | % 26
  r4 b'4-> r4 b'4-> | % 27
  r4 b'4-> r4 b'8-> b'8-> | % 28
  r4 b'4-> r4 b'4-> | % 29
  r4 ais'4-> r4 ais'4-> | % 30
  r4 b'4-> r4 b'4-> | % 31
  r4 ais'4-> r4 ais'8-> ais'8-> | % 32
 \bar "|." }
 } }

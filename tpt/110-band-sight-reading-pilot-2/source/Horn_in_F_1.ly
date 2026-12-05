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

\bookpart { \header { title = "No. 1" instrument = \markup { Horn in F 1 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Breathe together and keep every long note full and connected, with a steady half-note pulse. Listen across the band so the chords balance." } \new Staff { \clef treble \compressMMRests \time 4/4 \key f \major \tempo "Andante" 4 = 72 \mark \default a'4\mp a'4 a'2 | % 1
  bes'4 bes'4 bes'2 \breathe | % 2
  bes'2 g'2 | % 3
  g'4 g'4 g'2 \breathe | % 4
  a'4 a'4 a'2 | % 5
  a'4 a'4 a'2 \breathe | % 6
  g'4 g'4 g'4 g'4 | % 7
  a'1 \breathe | % 8
  \break
  \mark \default a'4\mf a'4 a'4 a'4 | % 9
  bes'4 bes'4 bes'4 bes'4 \breathe | % 10
  bes'2 g'4 g'4 | % 11
  g'4 g'4 g'2 \breathe | % 12
  a'4 a'4 a'4 a'4 | % 13
  a'4 a'4 a'4 a'4 \breathe | % 14
  g'4 g'4 c''4 c''4 | % 15
  c''1 \breathe | % 16
  \break
  \key d \minor \mark \default f'4\p^\markup { \italic "dolce" } f'4 f'2 | % 17
  d'4 d'4 d'4 d'4 \breathe | % 18
  d'2 d'2 | % 19
  e'4 e'4 e'2 \breathe | % 20
  f'4\< f'4 f'2 | % 21
  f'2 f'2 \breathe | % 22
  d'4 d'4 d'2 | % 23
  c'1\! \breathe | % 24
  \break
  \key f \major \mark \default a'4\f a'4 a'4 a'4 | % 25
  bes'4 bes'4 bes'4 bes'4 \breathe | % 26
  d''2 c''4 c''4 | % 27
  c''4 c''4 c''2 \breathe | % 28
  c''2 c''4 c''4 | % 29
  d''2 d''2 \breathe | % 30
  d''4^\markup { \italic "rit." } d''4 c''4 c''4 | % 31
  a'1\mf | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 100" opus = "Lock your eighth notes to the rhythm section and keep the anticipations (the 'and' of 2 and 4) light and short. The last section turns to major, so let it shine." } \new Staff { \clef treble \compressMMRests \time 4/4 \key a \minor \tempo "Latin groove" 4 = 112 \mark \default r8 e'8-.\mf^\markup { \italic "light and bouncy" } r8 e'8-. r8 e'8-. r8 e'8-. | % 1
  r8 e'8-. r8 e'8-. r4 e'4-. | % 2
  r8 f'8-. r8 f'8-. r8 f'8-. r8 f'8-. | % 3
  r8 gis'8-. r8 gis'8-. r4 gis'4-. | % 4
  r8 a'8-. r8 a'8-. r8 a'8-. r8 a'8-. | % 5
  r8 a'8-. r8 a'8-. r4 a'4-. | % 6
  r8 f'8-. r8 f'8-. r8 f'8-. r8 f'8-. | % 7
  r8 gis'8-. r8 gis'8-. r4 gis'4-. | % 8
  \break
  \key c \major \mark \default r8 g'8-.\mp^\markup { \italic "sing" } r8 g'8-. r8 g'8-. r8 g'8-. | % 9
  r8 f'8-. r8 f'8-. r4 f'4-. | % 10
  r8 f'8-. r8 f'8-. r8 f'8-. r8 f'8-. | % 11
  r8 e'8-. r8 e'8-. r4 e'4-. | % 12
  r8 e'8-.\< r8 e'8-. r8 e'8-. r8 e'8-. | % 13
  r8 f'8-. r8 f'8-. r4 f'4-. | % 14
  r8 f'8-. r8 f'8-. r8 f'8-. r8 f'8-. | % 15
  r8 e'8-.\! r8 e'8-. r4 e'4-. | % 16
  \break
  \key a \minor \mark \default r8 c''8-.\f r8 c''8-. r8 c''8-. r8 c''8-. | % 17
  r8 c''8-. r8 c''8-. r4 c''4-. | % 18
  r8 d''8-. r8 d''8-. r8 d''8-. r8 d''8-. | % 19
  r8 d''8-. r8 d''8-. r4 d''4-. | % 20
  r8 c''8-. r8 c''8-. r8 c''8-. r8 c''8-. | % 21
  r8 c''8-. r8 c''8-. r4 c''4-. | % 22
  r8 d''8-. r8 d''8-. r8 d''8-. r8 d''8-. | % 23
  r8 d''8-. r8 d''8-. r4 d''4-. | % 24
  \break
  \key a \major \mark \default r8 a'8-.^\markup { \italic "brighter" } r8 a'8-. r8 a'8-. r8 a'8-. | % 25
  r8 a'8-. r8 a'8-. r4 a'4-. | % 26
  r8 fis'8-. r8 fis'8-. r8 fis'8-. r8 fis'8-. | % 27
  r8 gis'8-. r8 gis'8-. r4 gis'4-. | % 28
  r8 a'8-. r8 a'8-. r8 a'8-. r8 a'8-. | % 29
  r8 fis'8-. r8 fis'8-. r4 fis'4-. | % 30
  r8 gis'8-. r8 gis'8-. r8 gis'8-. r8 gis'8-. | % 31
  r8 a'8-.\ff r8 a'8-. r4 a'4-. | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 1" instrument = \markup { Horn in F 1 — Band Sight-Reading: Book 1 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Swing the eighth notes, long then short, over a relaxed, steady quarter-note pulse. Phrase the bridge softly and build into the last section." } \new Staff { \clef treble \compressMMRests \time 4/4 \key g \minor \tempo "Medium swing" 4 = 108 \mark \default r4 bes'4-.\mf^\markup { \italic "swing eighths" } r4 bes'4-. | % 1
  bes'4.-- bes'8-. r2 | % 2
  r4 g'4-. r4 g'4-. | % 3
  g'4.-- g'8-. r2 | % 4
  r4 g'4-. r4 g'4-. | % 5
  fis'4.-- fis'8-. r2 | % 6
  r4 g'4-. r4 g'4-. | % 7
  a'4.-- a'8-. r2 | % 8
  \break
  \mark \default r4 bes'4-. r4 bes'4-. | % 9
  bes'4.-- bes'8-. r2 | % 10
  r4 g'4-. r4 g'4-. | % 11
  g'4.-- g'8-. r2 | % 12
  r4 g'4-. r4 g'4-. | % 13
  fis'4.-- fis'8-. r2 | % 14
  r4 g'4-. r4 g'4-. | % 15
  a'4.-- a'8-. r2 | % 16
  \break
  \key bes \major \mark \default r4 bes'4-.\mp^\markup { \italic "bridge" } r4 bes'4-. | % 17
  r4 bes'4-. r4 bes'4-. | % 18
  r4 bes'4-. r4 bes'4-. | % 19
  r4 a'4-. r4 a'4-. | % 20
  r4 g'4-.\< r4 g'4-. | % 21
  r4 a'4-. r4 a'4-. | % 22
  r4 bes'4-. r4 bes'4-. | % 23
  r4 c''4-.\! r4 c''4-. | % 24
  \break
  \key g \minor \mark \default r4 bes'4-.\f r4 bes'4-. | % 25
  bes'4.-- bes'8-. r2 | % 26
  r4 g'4-. r4 g'4-. | % 27
  g'4.-- g'8-. r2 | % 28
  r4 g'4-. r4 g'4-. | % 29
  fis'4.-- fis'8-. r2 | % 30
  r4 a'4-.^\markup { \italic "rit." } r4 a'4-. | % 31
  bes'4.--\mf bes'8-. r2 | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 100" opus = "Count 7/8 as 2+2+3 and 5/4 as 3+2, keeping the eighth note constant. Read the new key signature at the finale before you play it." } \new Staff { \clef treble \compressMMRests \time 2,2,3 7/8 \key g \minor \tempo "Driving" 4 = 96 \mark \default bes'4->\mf^\markup { \italic "2 + 2 + 3" } bes'4-> bes'4.-> | % 1
  bes'4-> bes'4-> bes'4.-> | % 2
  c''4-> c''4-> c''4.-> | % 3
  bes'4-> bes'4-> bes'4.-> | % 4
  bes'4-> bes'4-> bes'4.-> \breathe | % 5
  c''4-> c''4-> c''4.-> | % 6
  c''4-> c''4-> c''4.-> | % 7
  bes'4-> bes'4-> bes'4.-> | % 8
  \break
  \time 3,2 5/4 \key d \minor \tempo "Lyrical" 4 = 72 \mark \default d''2\p^\markup { \italic "legato" } d''4 d''2 \breathe | % 9
  cis''2 cis''4 cis''2 | % 10
  d''2 d''4 d''2 | % 11
  d''2 d''4 d''2 \breathe | % 12
  f''2\< f''4 f''2 | % 13
  g''2 g''4 g''2 | % 14
  g''4 g''4 g''4 g''2 \breathe | % 15
  f''1~\! f''4 | % 16
  \break
  \time 2,2,3 7/8 \key g \minor \tempo "Tempo I" 4 = 96 \mark \default bes'4->\f bes'4-> bes'4.-> | % 17
  bes'4-> bes'4-> bes'4.-> | % 18
  c''4-> c''4-> c''4.-> \breathe | % 19
  bes'4-> bes'4-> bes'4.-> | % 20
  bes'4-> bes'4-> bes'4.-> | % 21
  c''4-> c''4-> c''4.-> | % 22
  c''4-> c''4-> c''4.-> | % 23
  bes'4-> bes'4-> bes'4.-> | % 24
  \break
  \time 4/4 \key fis \major \tempo "Maestoso" 4 = 76 \mark \default r4 ais'4-. r4 ais'4-. | % 25
  r4 b'4-. r4 b'4-. | % 26
  r4 b'4-. r4 b'4-. | % 27
  r4 ais'4-. r4 ais'4-. | % 28
  r4 cis''4-.\< r4 cis''4-. | % 29
  r4 b'4-. r4 b'4-. | % 30
  r4 b'4-. r4 b'4-. | % 31
  r4 ais'4-.\!\ff r4 ais'4-. | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 50" instrument = \markup { Horn in F 1 — Band Sight-Reading: Book 2 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 50" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4. Play the accents sharply, make the chorus bigger than the verse, and let the key change lift the whole band." } \new Staff { \clef treble \compressMMRests \time 4/4 \key b \minor \tempo "Driving rock" 4 = 126 \mark \default r4 b'4->\mf^\markup { \italic "straight eighths" } r4 b'4-> | % 1
  r4 b'4-> r4 b'4-> | % 2
  r4 fis'4-> r4 fis'4-> | % 3
  r4 e'4-> r4 e'8-> e'8-> | % 4
  r4 d'4-> r4 d'4-> | % 5
  r4 g'4-> r4 g'4-> | % 6
  r4 g'4-> r4 g'4-> | % 7
  r4 fis'4-> r4 fis'8-> fis'8-> | % 8
  \break
  \key d \major \mark \default r4 d''4->\f^\markup { \italic "chorus: open up" } r4 d''4-> | % 9
  r4 cis''4-> r4 cis''4-> | % 10
  r4 b'4-> r4 b'4-> | % 11
  r4 b'4-> r4 b'8-> b'8-> | % 12
  r4 fis'4->\< r4 fis'4-> | % 13
  r4 a'4-> r4 a'4-> | % 14
  r4 b'4-> r4 b'4-> | % 15
  r4 a'4->\! r4 a'8-> a'8-> | % 16
  \break
  \key b \minor \mark \default r4 d''4->\mp r4 d''4-> | % 17
  r4 d''4-> r4 d''4-> | % 18
  r4 d''4-> r4 d''4-> | % 19
  r4 cis''4-> r4 cis''8-> cis''8-> | % 20
  r4 b'4->\< r4 b'4-> | % 21
  r4 b'4-> r4 b'4-> | % 22
  r4 g'4-> r4 g'4-> | % 23
  r4 fis'4->\! r4 fis'8-> fis'8-> | % 24
  \break
  \key e \major \mark \default r4 gis'4->\ff^\markup { \italic "key change: lift" } r4 gis'4-> | % 25
  r4 fis'4-> r4 fis'4-> | % 26
  r4 e'4-> r4 e'4-> | % 27
  r4 e'4-> r4 e'8-> e'8-> | % 28
  r4 e'4-> r4 e'4-> | % 29
  r4 dis'4-> r4 dis'4-> | % 30
  r4 e'4-> r4 e'4-> | % 31
  r4 dis'4-> r4 dis'8-> dis'8-> | % 32
 \bar "|." }
 } }

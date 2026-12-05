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

\bookpart {  \header { title = "No. 1" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Andante" 4 = 66 \mark \default f''2--\p d''2-- | % 1
  g''2-- g'2-- | % 2
  g''2-- ees''2-- | % 3
  f''2-- f'2-- | % 4
  f''2-- d''2-- | % 5
  g''2-- g'2-- | % 6
  f''2-- c''2-- | % 7
  f''2-- f'2-- | % 8
  \break
  \mark \default r4 d''4-.\mp r4 f''4-. | % 9
  r4 g''4-. r4 ees''4-. | % 10
  r4 ees''4-. r4 g''4-. | % 11
  r4 f''4-. r4 d''4-. | % 12
  r4 d''4-.\< r4 f''4-. | % 13
  r4 g''4-. r4 ees''4-. | % 14
  r4 ees''4-. r4 g''4-. | % 15
  r4 f''4-.\! r4 c''4-. | % 16
  \break
  \mark \default f'4--\f bes'4-- d''4-- f''4-- | % 17
  g''4-- ees''4-- bes'4-- g'4-- | % 18
  f'4-- a'4-- d''4-- f''4-- | % 19
  g''4-- d''4-- bes'4-- g'4-- | % 20
  g'4--\< bes'4-- ees''4-- g''4-- | % 21
  f''4-- c''4-- a'4-- f'4-- | % 22
  g'4-- c''4-- ees''4-- g''4-- | % 23
  f''4--\! c''4-- a'4-- f'4-- | % 24
  \break
  \mark \default f''4--\mf r4 d''4-- r4 | % 25
  g'4-- r4 g''4-- r4 | % 26
  g''4-- r4 ees''4-- r4 | % 27
  a''4-- r4 f''4-- r4 | % 28
  g''4--\> r4 d''4-- r4 | % 29
  g'4-- r4 g''4-- r4 | % 30
  f''4--^\markup { \italic "rit." } r4 c''4-- r4 | % 31
  f'4--\!\mp r4 f''4-- r4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 2" opus = "Gentle figures above the ground bass; fit them between the other lines and let each note ring." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Adagio" 4 = 58 \mark \default g''2--\p ees''2-- | % 1
  f''2-- f'2-- | % 2
  g''2-- ees''2-- | % 3
  g''2-- g'2-- | % 4
  aes''2-- ees''2-- | % 5
  g''2-- g'2-- | % 6
  aes''2-- ees''2-- | % 7
  f''2-- f'2-- | % 8
  \break
  \mark \default r4 ees''4-.\mp r4 g''4-. | % 9
  r4 f''4-. r4 d''4-. | % 10
  r4 ees''4-. r4 g''4-. | % 11
  r4 g''4-. r4 d''4-. | % 12
  r4 ees''4-.\< r4 aes''4-. | % 13
  r4 g''4-. r4 ees''4-. | % 14
  r4 ees''4-. r4 aes''4-. | % 15
  r4 f''4-.\! r4 d''4-. | % 16
  \break
  \mark \default g'4--\mf bes'4-- ees''4-- g''4-- | % 17
  f''4-- d''4-- bes'4-- f'4-- | % 18
  g'4-- c''4-- ees''4-- g''4-- | % 19
  g''4-- d''4-- bes'4-- g'4-- | % 20
  aes'4--\< c''4-- ees''4-- aes''4-- | % 21
  g''4-- ees''4-- bes'4-- g'4-- | % 22
  aes'4-- c''4-- ees''4-- aes''4-- | % 23
  f''4--\! d''4-- bes'4-- f'4-- | % 24
  \break
  \mark \default g''4-.\f ees''2-- g'4-. | % 25
  f''4-. d''2-- f'4-. | % 26
  g''4-. ees''2-- g'4-. | % 27
  g''4-. d''2-- g'4-. | % 28
  aes''4-.\> ees''2-- aes'4-. | % 29
  g''4-. ees''2-- g'4-. | % 30
  f''4-.^\markup { \italic "rit." } d''2-- f'4-. | % 31
  g''4-.\!\mp ees''2-- g'4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 3" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 3" opus = "Play the written figures steadily over the entries; stay quiet enough that the tune is always heard." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Moderato" 4 = 84 \mark \default f''2--\mp c''2-- | % 1
  f''2-- a''2-- | % 2
  f''2-- d''2-- | % 3
  g''2-- g'2-- | % 4
  f''2-- c''2-- | % 5
  f''2-- a''2-- | % 6
  f''2-- d''2-- | % 7
  g''2-- g'2-- | % 8
  \break
  \mark \default r4 c''4-. r4 f''4-. | % 9
  r4 f''4-. r4 d''4-. | % 10
  r4 d''4-. r4 f''4-. | % 11
  r4 g''4-. r4 e''4-. | % 12
  r4 c''4-.\< r4 f''4-. | % 13
  r4 f''4-. r4 d''4-. | % 14
  r4 d''4-. r4 f''4-. | % 15
  r4 g''4-.\! r4 e''4-. | % 16
  \break
  \mark \default f'4--\mf a'4-- c''4-- f''4-- | % 17
  f''4-- d''4-- a'4-- f'4-- | % 18
  f'4-- bes'4-- d''4-- f''4-- | % 19
  g''4-- e''4-- c''4-- g'4-- | % 20
  f'4--\< a'4-- c''4-- f''4-- | % 21
  f''4-- d''4-- a'4-- f'4-- | % 22
  f'4-- bes'4-- d''4-- f''4-- | % 23
  g''4--\! e''4-- c''4-- g'4-- | % 24
  \break
  \mark \default f''4-.\f c''2-- a''4-. | % 25
  f''4-. d''2-- a''4-. | % 26
  f''4-. d''2-- f'4-. | % 27
  g''4-. e''2-- g'4-. | % 28
  f''4-.\> c''2-- a''4-. | % 29
  f''4-. d''2-- f'4-. | % 30
  g''4-.^\markup { \italic "rit." } e''2-- g'4-. | % 31
  f''4-.\!\mp c''2-- a''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 4" opus = "Bright, short strokes on the off-beats, with an accent where marked. Keep the tempo exactly with the snare." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key bes \major \tempo "March" 2 = 54 \mark \default r4 bes'4-.\mf r4 d''4-. | % 1
  r4 d''4-. r4 f''4-. | % 2
  r4 a'4-. r4 c''4-. | % 3
  f'4-> a'4-. c''4-. f''4-. | % 4
  r4 bes'4-. r4 d''4-. | % 5
  r4 d''4-. r4 f''4-. | % 6
  r4 a'4-. r4 c''4-. | % 7
  f'4-> bes'4-. d''4-. f''4-. | % 8
  \break
  \mark \default r4 bes'4-.\f r4 d''4-. | % 9
  r4 d''4-. r4 f''4-. | % 10
  r4 a'4-. r4 c''4-. | % 11
  f'4-> a'4-. c''4-. f''4-. | % 12
  r4 bes'4-.\< r4 d''4-. | % 13
  r4 ees''4-. r4 g''4-. | % 14
  r4 c''4-. r4 ees''4-. | % 15
  f'4->\! a'4-. c''4-. f''4-. | % 16
  \break
  \mark \default r4 bes'4-. r4 d''4-. | % 17
  r4 d''4-. r4 f''4-. | % 18
  r4 a'4-. r4 d''4-. | % 19
  f'4-> a'4-. d''4-. f''4-. | % 20
  r4 bes'4-.\< r4 d''4-. | % 21
  r4 ees''4-. r4 g''4-. | % 22
  r4 c''4-. r4 ees''4-. | % 23
  f'4->\! a'4-. c''4-. f''4-. | % 24
  \break
  \mark \default r4 bes'4-.\ff r4 d''4-. | % 25
  r4 d''4-. r4 f''4-. | % 26
  r4 c''4-. r4 ees''4-. | % 27
  g'4-> bes'4-. ees''4-. g''4-. | % 28
  r4 bes'4-.\> r4 ees''4-. | % 29
  r4 ees''4-. r4 g''4-. | % 30
  r4 a'4-.^\markup { \italic "rit." } r4 c''4-. | % 31
  f'4->\!\mp bes'4-. d''4-. f''4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 5" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 5" opus = "Gentle figures above the ground bass; fit them between the other lines and let each note ring." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Andante" 4 = 76 \mark \default f''2--\p c''2-- | % 1
  g''2-- g'2-- | % 2
  f''2-- d''2-- | % 3
  a''2-- a'2-- | % 4
  f''2-- d''2-- | % 5
  f''2-- a''2-- | % 6
  f''2-- d''2-- | % 7
  g''2-- g'2-- | % 8
  \break
  \mark \default r4 c''4-.\mp r4 f''4-. | % 9
  r4 g''4-. r4 e''4-. | % 10
  r4 d''4-. r4 f''4-. | % 11
  r4 a''4-. r4 e''4-. | % 12
  r4 d''4-.\< r4 f''4-. | % 13
  r4 f''4-. r4 c''4-. | % 14
  r4 d''4-. r4 f''4-. | % 15
  r4 g''4-.\! r4 e''4-. | % 16
  \break
  \mark \default f'4--\f a'4-- c''4-- f''4-- | % 17
  g''4-- e''4-- c''4-- g'4-- | % 18
  f'4-- a'4-- d''4-- f''4-- | % 19
  a''4-- e''4-- c''4-- a'4-- | % 20
  f'4--\< bes'4-- d''4-- f''4-- | % 21
  f''4-- c''4-- a'4-- f'4-- | % 22
  f'4-- bes'4-- d''4-- f''4-- | % 23
  g''4--\! e''4-- c''4-- g'4-- | % 24
  \break
  \mark \default f''4-.\mf c''2-- a''4-. | % 25
  g''4-. e''2-- g'4-. | % 26
  f''4-. d''2-- a''4-. | % 27
  a''4-. e''2-- a'4-. | % 28
  f''4-.\> d''2-- f'4-. | % 29
  f''4-. c''2-- a''4-. | % 30
  g''4-.^\markup { \italic "rit." } e''2-- g'4-. | % 31
  f''4-.\!\mp c''2-- a''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 6" opus = "Play the sparkle on the off-beats, short and bright, exactly between the beats." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Allegretto" 4 = 104 \mark \default g''4-.\mf ees''2-- g'4-. | % 1
  g''4-. ees''2-- g'4-. | % 2
  f''4-. c''2-- aes''4-. | % 3
  f''4-. d''2-- f'4-. | % 4
  g''4-. ees''2-- g'4-. | % 5
  g''4-. ees''2-- g'4-. | % 6
  f''4-. d''2-- f'4-. | % 7
  g''4-. ees''2-- g'4-. | % 8
  \break
  \mark \default r4 ees''4-.\mp r4 g''4-. | % 9
  r4 g''4-. r4 d''4-. | % 10
  r4 c''4-. r4 f''4-. | % 11
  r4 f''4-. r4 c''4-. | % 12
  r4 d''4-.\< r4 g''4-. | % 13
  r4 aes''4-. r4 ees''4-. | % 14
  r4 ees''4-. r4 g''4-. | % 15
  r4 f''4-.\! r4 d''4-. | % 16
  \break
  \mark \default g''4-.\mf ees''2-- g'4-. | % 17
  g''4-. ees''2-- g'4-. | % 18
  f''4-. d''2-- f'4-. | % 19
  g''4-. ees''2-- g'4-. | % 20
  g''4-.\< ees''2-- g'4-. | % 21
  aes''4-. ees''2-- aes'4-. | % 22
  f''4-. c''2-- aes''4-. | % 23
  f''4-.\! d''2-- f'4-. | % 24
  \break
  \mark \default g'4--\f bes'4-- ees''4-- g''4-- | % 25
  g''4-- ees''4-- c''4-- g'4-- | % 26
  f'4-- aes'4-- c''4-- f''4-- | % 27
  f''4-- d''4-- bes'4-- f'4-- | % 28
  g'4--\> c''4-- ees''4-- g''4-- | % 29
  f''4-- c''4-- aes'4-- f'4-- | % 30
  f'4--^\markup { \italic "rit." } bes'4-- d''4-- f''4-- | % 31
  g''4--\!\mp ees''4-- bes'4-- g'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 7" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 7" opus = "Single soft chimes, evenly spaced, like a music box; let each one ring before the next." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Lento" 4 = 54 \mark \default f''2--\pp c''2-- | % 1
  f''2-- a''2-- | % 2
  f''2-- c''2-- | % 3
  g''2-- g'2-- | % 4
  f''2-- c''2-- | % 5
  f''2-- a''2-- | % 6
  g''2-- e''2-- | % 7
  f''2-- a''2-- | % 8
  \break
  \mark \default f''2--\p c''2-- | % 9
  f''2-- a''2-- | % 10
  g''2-- d''2-- | % 11
  g''2-- g'2-- | % 12
  f''2--\< c''2-- | % 13
  g''2-- g'2-- | % 14
  f''2-- c''2-- | % 15
  g''2--\! g'2-- | % 16
  \break
  \mark \default r4 c''4-.\mp r4 f''4-. | % 17
  r4 f''4-. r4 c''4-. | % 18
  r4 c''4-. r4 f''4-. | % 19
  r4 f''4-. r4 c''4-. | % 20
  r4 d''4-.\< r4 f''4-. | % 21
  r4 f''4-. r4 d''4-. | % 22
  r4 d''4-. r4 g''4-. | % 23
  r4 g''4-.\! r4 e''4-. | % 24
  \break
  \mark \default f''2--\p c''2-- | % 25
  f''2-- f'2-- | % 26
  g''2-- d''2-- | % 27
  a''2-- a'2-- | % 28
  g''2--\> d''2-- | % 29
  g''2-- g'2-- | % 30
  g''2--^\markup { \italic "rit." } e''2-- | % 31
  f''2--\!\mp a''2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 8" opus = "Bright, accented notes that ring above the band; play the written figures exactly in time with the brass." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key ees \major \tempo "Maestoso" 2 = 50 \mark \default g''4--\f r4 ees''4-- r4 | % 1
  g'4-- r4 g''4-- r4 | % 2
  f''4-- r4 c''4-- r4 | % 3
  f'4-- r4 f''4-- r4 | % 4
  g''4-- r4 ees''4-- r4 | % 5
  g'4-- r4 g''4-- r4 | % 6
  f''4-- r4 d''4-- r4 | % 7
  g'4-- r4 g''4-- r4 | % 8
  \break
  \mark \default g''4-.\mp ees''2-- g'4-. | % 9
  g''4-. ees''2-- g'4-. | % 10
  f''4-. d''2-- f'4-. | % 11
  f''4-. d''2-- f'4-. | % 12
  g''4-.\< ees''2-- g'4-. | % 13
  aes''4-. ees''2-- aes'4-. | % 14
  f''4-. c''2-- aes''4-. | % 15
  f''4-.\! d''2-- f'4-. | % 16
  \break
  \mark \default g'4--\f bes'4-- ees''4-- g''4-- | % 17
  g''4-- ees''4-- bes'4-- g'4-- | % 18
  f'4-- bes'4-- d''4-- f''4-- | % 19
  g''4-- ees''4-- bes'4-- g'4-- | % 20
  g'4--\< c''4-- ees''4-- g''4-- | % 21
  aes''4-- ees''4-- c''4-- aes'4-- | % 22
  f'4-- aes'4-- c''4-- f''4-- | % 23
  f''4--\! d''4-- bes'4-- f'4-- | % 24
  \break
  \mark \default r4 bes'4-.\ff r4 ees''4-. | % 25
  r4 ees''4-. r4 g''4-. | % 26
  r4 aes'4-. r4 c''4-. | % 27
  aes'4-> c''4-. ees''4-. aes''4-. | % 28
  r4 c''4-.\> r4 ees''4-. | % 29
  r4 c''4-. r4 f''4-. | % 30
  r4 bes'4-.^\markup { \italic "rit." } r4 d''4-. | % 31
  g'4->\!\mp bes'4-. ees''4-. g''4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 9" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 9" opus = "Play the written figures steadily over the entries; stay quiet enough that the tune is always heard." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key bes \major \tempo "Allegro" 2 = 58 \mark \default f''2--\mf d''2-- | % 1
  f''2-- a''2-- | % 2
  g''2-- ees''2-- | % 3
  f''2-- a''2-- | % 4
  f''2-- d''2-- | % 5
  f''2-- a''2-- | % 6
  g''2-- ees''2-- | % 7
  f''2-- a''2-- | % 8
  \break
  \mark \default r4 d''4-. r4 f''4-. | % 9
  r4 f''4-. r4 c''4-. | % 10
  r4 ees''4-. r4 g''4-. | % 11
  r4 f''4-. r4 c''4-. | % 12
  r4 d''4-.\< r4 f''4-. | % 13
  r4 f''4-. r4 c''4-. | % 14
  r4 ees''4-. r4 g''4-. | % 15
  r4 f''4-.\! r4 c''4-. | % 16
  \break
  \mark \default f'4--\f bes'4-- d''4-- f''4-- | % 17
  f''4-- c''4-- a'4-- f'4-- | % 18
  g'4-- bes'4-- ees''4-- g''4-- | % 19
  f''4-- c''4-- a'4-- f'4-- | % 20
  f'4--\< bes'4-- d''4-- f''4-- | % 21
  f''4-- c''4-- a'4-- f'4-- | % 22
  g'4-- bes'4-- ees''4-- g''4-- | % 23
  f''4--\! c''4-- a'4-- f'4-- | % 24
  \break
  \mark \default f''4-.\ff d''2-- f'4-. | % 25
  f''4-. c''2-- a''4-. | % 26
  g''4-. ees''2-- g'4-. | % 27
  f''4-. c''2-- a''4-. | % 28
  f''4-.\> d''2-- f'4-. | % 29
  g''4-. ees''2-- g'4-. | % 30
  f''4-.^\markup { \italic "rit." } c''2-- a''4-. | % 31
  f''4-.\!\mp d''2-- f'4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 10" opus = "Sparkling figures that grow with the band; keep them even and bright through the loud ending." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Moderato" 4 = 92 \mark \default f'4--\mf a'4-- c''4-- f''4-- | % 1
  f''4-- d''4-- a'4-- f'4-- | % 2
  a'4-- c''4-- e''4-- a''4-- | % 3
  g''4-- e''4-- c''4-- g'4-- | % 4
  f'4-- a'4-- c''4-- f''4-- | % 5
  f''4-- c''4-- a'4-- f'4-- | % 6
  g'4-- c''4-- e''4-- g''4-- | % 7
  f''4-- c''4-- a'4-- f'4-- | % 8
  \break
  \mark \default f''4-.\mp d''2-- f'4-. | % 9
  g''4-. d''2-- g'4-. | % 10
  g''4-. e''2-- g'4-. | % 11
  f''4-. c''2-- a''4-. | % 12
  f''4-.\< d''2-- f'4-. | % 13
  g''4-. e''2-- g'4-. | % 14
  f''4-. c''2-- a''4-. | % 15
  g''4-.\! e''2-- g'4-. | % 16
  \break
  \mark \default r4 a'4-.\f r4 c''4-. | % 17
  r4 c''4-. r4 f''4-. | % 18
  r4 a'4-. r4 d''4-. | % 19
  a'4-> c''4-. e''4-. a''4-. | % 20
  r4 bes'4-.\< r4 d''4-. | % 21
  r4 d''4-. r4 f''4-. | % 22
  r4 bes'4-. r4 d''4-. | % 23
  g'4->\! c''4-. e''4-. g''4-. | % 24
  \break
  \mark \default f''4--\ff r4 c''4-- r4 | % 25
  a''4-- r4 f''4-- r4 | % 26
  a''4-- r4 e''4-- r4 | % 27
  a'4-- r4 a''4-- r4 | % 28
  f''4--\> r4 d''4-- r4 | % 29
  g'4-- r4 g''4-- r4 | % 30
  g''4--^\markup { \italic "rit." } r4 e''4-- r4 | % 31
  a''4--\!\mp r4 f''4-- r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 11" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 11" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \minor \tempo "Moderato" 4 = 64 \mark \default g''2--\p ees''2-- | % 1
  g''2-- g'2-- | % 2
  aes''2-- ees''2-- | % 3
  f''2-- aes''2-- | % 4
  g''2-- d''2-- | % 5
  g''2-- g'2-- | % 6
  g''2-- d''2-- | % 7
  g''2-- g'2-- | % 8
  \break
  \mark \default r4 ees''4-.\mp r4 g''4-. | % 9
  r4 aes''4-. r4 ees''4-. | % 10
  r4 d''4-. r4 f''4-. | % 11
  r4 f''4-. r4 d''4-. | % 12
  r4 ees''4-.\< r4 g''4-. | % 13
  r4 aes''4-. r4 ees''4-. | % 14
  r4 c''4-. r4 f''4-. | % 15
  r4 g''4-.\! r4 d''4-. | % 16
  \break
  \mark \default g'4--\f b'4-- d''4-- g''4-- | % 17
  g''4-- d''4-- b'4-- g'4-- | % 18
  g'4-- b'4-- d''4-- g''4-- | % 19
  g''4-- d''4-- b'4-- g'4-- | % 20
  g'4--\< c''4-- ees''4-- g''4-- | % 21
  aes''4-- ees''4-- c''4-- aes'4-- | % 22
  f'4-- aes'4-- c''4-- f''4-- | % 23
  g''4--\! d''4-- b'4-- g'4-- | % 24
  \break
  \mark \default g''4--\mf r4 ees''4-- r4 | % 25
  g'4-- r4 g''4-- r4 | % 26
  f''4-- r4 c''4-- r4 | % 27
  aes''4-- r4 f''4-- r4 | % 28
  aes''4--\> r4 ees''4-- r4 | % 29
  aes''4-- r4 f''4-- r4 | % 30
  g''4--^\markup { \italic "rit." } r4 d''4-- r4 | % 31
  g'4--\!\mp r4 g''4-- r4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 12" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key ees \major \tempo "Waltz" 4 = 116 \mark \default r4 bes'4-.\mp ees''4-. | % 1
  r4 f'8-. aes'8-. c''8-. aes'8-. | % 2
  r4 c''4-. ees''4-. | % 3
  r4 g'8-. bes'8-. ees''8-. bes'8-. | % 4
  r4 c''4-. ees''4-. | % 5
  r4 f'8-. aes'8-. c''8-. aes'8-. | % 6
  r4 bes'4-. d''4-. | % 7
  r4 g'8-. bes'8-. ees''8-. bes'8-. | % 8
  \break
  \mark \default r4 c''4-.\mf ees''4-. | % 9
  r4 f'8-. aes'8-. c''8-. aes'8-. | % 10
  r4 bes'4-. d''4-. | % 11
  r4 g'8-. bes'8-. ees''8-. bes'8-. | % 12
  r4 c''4-.\< ees''4-. | % 13
  r4 aes'8-. c''8-. ees''8-. c''8-. | % 14
  r4 aes'4-. c''4-. | % 15
  r4 f'8-.\! bes'8-. d''8-. bes'8-. | % 16
  \break
  \mark \default r4 bes'4-.\f ees''4-. | % 17
  r4 f'8-. bes'8-. d''8-. bes'8-. | % 18
  r4 bes'4-. ees''4-. | % 19
  r4 aes'8-. c''8-. ees''8-. c''8-. | % 20
  r4 bes'4-.\< d''4-. | % 21
  r4 aes'8-. c''8-. ees''8-. c''8-. | % 22
  r4 aes'4-. c''4-. | % 23
  r4 f'8-.\! bes'8-. d''8-. bes'8-. | % 24
  \break
  \mark \default f''4--\mf r4 d''4-- | % 25
  g'4-- r4 g''4-- | % 26
  g''4-- r4 ees''4-- | % 27
  aes''4-- r4 f''4-- | % 28
  aes''4--\> r4 ees''4-- | % 29
  aes''4-- r4 f''4-- | % 30
  f''4--^\markup { \italic "rit." } r4 d''4-- | % 31
  g'4--\!\mp r4 g''4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 13" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 13" opus = "Gentle figures above the ground bass; fit them between the other lines and let each note ring." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \minor \tempo "Andante" 4 = 74 \mark \default g''2--\p ees''2-- | % 1
  aes''2-- aes'2-- | % 2
  f''2-- c''2-- | % 3
  g''2-- g'2-- | % 4
  g''2-- ees''2-- | % 5
  aes''2-- aes'2-- | % 6
  f''2-- c''2-- | % 7
  g''2-- g'2-- | % 8
  \break
  \mark \default r4 ees''4-.\mp r4 g''4-. | % 9
  r4 aes''4-. r4 ees''4-. | % 10
  r4 c''4-. r4 f''4-. | % 11
  r4 g''4-. r4 d''4-. | % 12
  r4 ees''4-.\< r4 g''4-. | % 13
  r4 aes''4-. r4 ees''4-. | % 14
  r4 c''4-. r4 f''4-. | % 15
  r4 g''4-.\! r4 d''4-. | % 16
  \break
  \mark \default g'4--\mf c''4-- ees''4-- g''4-- | % 17
  aes''4-- ees''4-- c''4-- aes'4-- | % 18
  f'4-- aes'4-- c''4-- f''4-- | % 19
  g''4-- d''4-- b'4-- g'4-- | % 20
  g'4--\< c''4-- ees''4-- g''4-- | % 21
  aes''4-- ees''4-- c''4-- aes'4-- | % 22
  f'4-- aes'4-- c''4-- f''4-- | % 23
  g''4--\! d''4-- b'4-- g'4-- | % 24
  \break
  \mark \default g''4-.\f ees''2-- g'4-. | % 25
  aes''4-. ees''2-- aes'4-. | % 26
  f''4-. c''2-- aes''4-. | % 27
  g''4-. d''2-- g'4-. | % 28
  g''4-.\> ees''2-- g'4-. | % 29
  aes''4-. ees''2-- aes'4-. | % 30
  g''4-.^\markup { \italic "rit." } d''2-- g'4-. | % 31
  g''4-.\!\mp ees''2-- g'4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 14" opus = "Play the sparkle on the off-beats, short and bright, exactly between the beats." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Vivace" 4 = 108 \mark \default g''4-.\mf ees''2-- g'4-. | % 1
  f''4-. d''2-- f'4-. | % 2
  g''4-. ees''2-- g'4-. | % 3
  f''4-. d''2-- f'4-. | % 4
  g''4-. ees''2-- g'4-. | % 5
  g''4-. ees''2-- g'4-. | % 6
  f''4-. d''2-- f'4-. | % 7
  g''4-. ees''2-- g'4-. | % 8
  \break
  \mark \default r4 ees''4-.\mp r4 g''4-. | % 9
  r4 g''4-. r4 ees''4-. | % 10
  r4 c''4-. r4 f''4-. | % 11
  r4 f''4-. r4 d''4-. | % 12
  r4 ees''4-.\< r4 g''4-. | % 13
  r4 f''4-. r4 c''4-. | % 14
  r4 c''4-. r4 f''4-. | % 15
  r4 f''4-.\! r4 d''4-. | % 16
  \break
  \mark \default g''4-.\mf ees''2-- g'4-. | % 17
  f''4-. d''2-- f'4-. | % 18
  g''4-. ees''2-- g'4-. | % 19
  g''4-. d''2-- g'4-. | % 20
  aes''4-.\< ees''2-- aes'4-. | % 21
  aes''4-. ees''2-- aes'4-. | % 22
  f''4-. c''2-- aes''4-. | % 23
  f''4-.\! d''2-- f'4-. | % 24
  \break
  \mark \default g'4--\f bes'4-- ees''4-- g''4-- | % 25
  g''4-- ees''4-- c''4-- g'4-- | % 26
  f'4-- aes'4-- c''4-- f''4-- | % 27
  f''4-- d''4-- bes'4-- f'4-- | % 28
  g'4--\> c''4-- ees''4-- g''4-- | % 29
  f''4-- c''4-- aes'4-- f'4-- | % 30
  f'4--^\markup { \italic "rit." } bes'4-- d''4-- f''4-- | % 31
  g''4--\!\mp ees''4-- bes'4-- g'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 15" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 15" opus = "Play the written figures steadily over the entries; stay quiet enough that the tune is always heard." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \minor \tempo "Moderato" 4 = 82 \mark \default g''2--\mp ees''2-- | % 1
  aes''2-- aes'2-- | % 2
  f''2-- c''2-- | % 3
  g''2-- g'2-- | % 4
  g''2-- ees''2-- | % 5
  aes''2-- aes'2-- | % 6
  f''2-- c''2-- | % 7
  g''2-- g'2-- | % 8
  \break
  \mark \default r4 ees''4-. r4 g''4-. | % 9
  r4 aes''4-. r4 ees''4-. | % 10
  r4 c''4-. r4 f''4-. | % 11
  r4 g''4-. r4 d''4-. | % 12
  r4 ees''4-.\< r4 g''4-. | % 13
  r4 aes''4-. r4 ees''4-. | % 14
  r4 c''4-. r4 f''4-. | % 15
  r4 g''4-.\! r4 d''4-. | % 16
  \break
  \mark \default g'4--\mf c''4-- ees''4-- g''4-- | % 17
  aes''4-- ees''4-- c''4-- aes'4-- | % 18
  f'4-- aes'4-- c''4-- f''4-- | % 19
  g''4-- d''4-- b'4-- g'4-- | % 20
  g'4--\< c''4-- ees''4-- g''4-- | % 21
  aes''4-- ees''4-- c''4-- aes'4-- | % 22
  f'4-- aes'4-- c''4-- f''4-- | % 23
  g''4--\! d''4-- b'4-- g'4-- | % 24
  \break
  \mark \default g''4-.\f ees''2-- g'4-. | % 25
  aes''4-. ees''2-- aes'4-. | % 26
  f''4-. c''2-- aes''4-. | % 27
  g''4-. d''2-- g'4-. | % 28
  g''4-.\> ees''2-- g'4-. | % 29
  f''4-. c''2-- aes''4-. | % 30
  g''4-.^\markup { \italic "rit." } d''2-- g'4-. | % 31
  g''4-.\!\mp ees''2-- g'4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 16" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Andante" 4 = 92 \mark \default r4 ees''4-.\mf r4 g''4-. | % 1
  r4 aes''4-. r4 ees''4-. | % 2
  r4 c''4-. r4 f''4-. | % 3
  r4 f''4-. r4 d''4-. | % 4
  r4 ees''4-. r4 g''4-. | % 5
  r4 aes''4-. r4 ees''4-. | % 6
  r4 d''4-. r4 f''4-. | % 7
  r4 g''4-. r4 ees''4-. | % 8
  \break
  \mark \default g''4-.\mp ees''2-- g'4-. | % 9
  f''4-. c''2-- aes''4-. | % 10
  aes''4-. ees''2-- aes'4-. | % 11
  g''4-. ees''2-- g'4-. | % 12
  g''4-.\< ees''2-- g'4-. | % 13
  aes''4-. ees''2-- aes'4-. | % 14
  g''4-. ees''2-- g'4-. | % 15
  f''4-.\! d''2-- f'4-. | % 16
  \break
  \mark \default g'4--\mf bes'4-- ees''4-- g''4-- | % 17
  aes''4-- ees''4-- c''4-- aes'4-- | % 18
  f'4-- bes'4-- d''4-- f''4-- | % 19
  g''4-- ees''4-- bes'4-- g'4-- | % 20
  f'4--\< bes'4-- d''4-- f''4-- | % 21
  g''4-- ees''4-- bes'4-- g'4-- | % 22
  f'4-- aes'4-- c''4-- f''4-- | % 23
  f''4--\! d''4-- bes'4-- f'4-- | % 24
  \break
  \mark \default g''2--\f ees''2-- | % 25
  g''2-- g'2-- | % 26
  aes''2-- ees''2-- | % 27
  f''2-- aes''2-- | % 28
  aes''2--\> ees''2-- | % 29
  f''2-- aes''2-- | % 30
  f''2--^\markup { \italic "rit." } d''2-- | % 31
  g''2--\!\mp g'2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 17" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 17" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \minor \tempo "Moderato" 4 = 66 \mark \default g''2--\p ees''2-- | % 1
  g''2-- g'2-- | % 2
  f''2-- c''2-- | % 3
  f''2-- aes''2-- | % 4
  g''2-- ees''2-- | % 5
  g''2-- g'2-- | % 6
  g''2-- d''2-- | % 7
  g''2-- g'2-- | % 8
  \break
  \mark \default r4 ees''4-.\mp r4 aes''4-. | % 9
  r4 f''4-. r4 c''4-. | % 10
  r4 d''4-. r4 g''4-. | % 11
  r4 g''4-. r4 d''4-. | % 12
  r4 ees''4-.\< r4 g''4-. | % 13
  r4 f''4-. r4 c''4-. | % 14
  r4 c''4-. r4 f''4-. | % 15
  r4 g''4-.\! r4 d''4-. | % 16
  \break
  \mark \default g'4--\f c''4-- ees''4-- g''4-- | % 17
  g''4-- ees''4-- c''4-- g'4-- | % 18
  g'4-- bes'4-- ees''4-- g''4-- | % 19
  f''4-- d''4-- bes'4-- f'4-- | % 20
  f'4--\< aes'4-- c''4-- f''4-- | % 21
  g''4-- ees''4-- c''4-- g'4-- | % 22
  f'4-- aes'4-- c''4-- f''4-- | % 23
  g''4--\! d''4-- b'4-- g'4-- | % 24
  \break
  \mark \default g''4--\mf r4 ees''4-- r4 | % 25
  g'4-- r4 g''4-- r4 | % 26
  f''4-- r4 d''4-- r4 | % 27
  aes''4-- r4 f''4-- r4 | % 28
  aes''4--\> r4 ees''4-- r4 | % 29
  f'4-- r4 f''4-- r4 | % 30
  g''4--^\markup { \italic "rit." } r4 d''4-- r4 | % 31
  g'4--\!\mp r4 g''4-- r4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 18" opus = "Gentle figures above the ground bass; fit them between the other lines and let each note ring." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key ees \major \tempo "Adagio" 4 = 64 \mark \default g''2--\p ees''4-- | % 1
  g''2-- g'4-- | % 2
  aes''2-- ees''4-- | % 3
  f''2-- bes''4-- | % 4
  g''2-- ees''4-- | % 5
  g''2-- g'4-- | % 6
  aes''2-- ees''4-- | % 7
  f''2-- bes''4-- | % 8
  \break
  \mark \default g'4--\mp bes'4-- ees''4-- | % 9
  g''4-- ees''4-- c''4-- | % 10
  aes'4-- c''4-- ees''4-- | % 11
  f''4-- d''4-- bes'4-- | % 12
  g'4--\< bes'4-- ees''4-- | % 13
  g''4-- ees''4-- c''4-- | % 14
  aes'4-- c''4-- ees''4-- | % 15
  f''4--\! d''4-- bes'4-- | % 16
  \break
  \mark \default g'4--\mf bes'4-- ees''4-- | % 17
  g''4-- ees''4-- c''4-- | % 18
  aes'4-- c''4-- ees''4-- | % 19
  f''4-- d''4-- bes'4-- | % 20
  g'4--\< bes'4-- ees''4-- | % 21
  g''4-- ees''4-- c''4-- | % 22
  aes'4-- c''4-- ees''4-- | % 23
  f''4--\! d''4-- bes'4-- | % 24
  \break
  \mark \default g'4--\f bes'4-- ees''4-- | % 25
  g''4-- ees''4-- c''4-- | % 26
  aes'4-- c''4-- ees''4-- | % 27
  f''4-- d''4-- bes'4-- | % 28
  g'4--\> bes'4-- ees''4-- | % 29
  g''4-- ees''4-- c''4-- | % 30
  f'4--^\markup { \italic "rit." } bes'4-- d''4-- | % 31
  g''4--\!\mp ees''4-- bes'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 19" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 19" opus = "Play the written figures steadily over the entries; stay quiet enough that the tune is always heard." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \minor \tempo "Allegro" 4 = 80 \mark \default g''2--\mp ees''2-- | % 1
  f''2-- aes''2-- | % 2
  f''2-- d''2-- | % 3
  g''2-- g'2-- | % 4
  g''2-- ees''2-- | % 5
  f''2-- aes''2-- | % 6
  f''2-- d''2-- | % 7
  g''2-- g'2-- | % 8
  \break
  \mark \default r4 ees''4-. r4 g''4-. | % 9
  r4 f''4-. r4 c''4-. | % 10
  r4 d''4-. r4 f''4-. | % 11
  r4 g''4-. r4 d''4-. | % 12
  r4 ees''4-.\< r4 g''4-. | % 13
  r4 f''4-. r4 c''4-. | % 14
  r4 d''4-. r4 f''4-. | % 15
  r4 g''4-.\! r4 d''4-. | % 16
  \break
  \mark \default g'4--\mf c''4-- ees''4-- g''4-- | % 17
  f''4-- c''4-- aes'4-- f'4-- | % 18
  f'4-- bes'4-- d''4-- f''4-- | % 19
  g''4-- d''4-- b'4-- g'4-- | % 20
  g'4--\< c''4-- ees''4-- g''4-- | % 21
  f''4-- c''4-- aes'4-- f'4-- | % 22
  f'4-- bes'4-- d''4-- f''4-- | % 23
  g''4--\! d''4-- b'4-- g'4-- | % 24
  \break
  \mark \default g''4-.\f ees''2-- g'4-. | % 25
  f''4-. c''2-- aes''4-. | % 26
  f''4-. d''2-- bes''4-. | % 27
  g''4-. d''2-- g'4-. | % 28
  g''4-.\> ees''2-- g'4-. | % 29
  f''4-. c''2-- aes''4-. | % 30
  g''4-.^\markup { \italic "rit." } d''2-- g'4-. | % 31
  g''4-.\!\mp ees''2-- g'4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 20" opus = "Play the sparkle on the off-beats, short and bright, exactly between the beats." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Vivace" 4 = 98 \mark \default g''4-.\mf ees''2-- bes''4-. | % 1
  f''4-. c''2-- aes''4-. | % 2
  aes''4-. ees''2-- aes'4-. | % 3
  g''4-. ees''2-- bes''4-. | % 4
  g''4-. ees''2-- g'4-. | % 5
  f''4-. c''2-- aes''4-. | % 6
  f''4-. d''2-- bes''4-. | % 7
  g''4-. ees''2-- bes''4-. | % 8
  \break
  \mark \default r4 ees''4-.\mp r4 g''4-. | % 9
  r4 f''4-. r4 c''4-. | % 10
  r4 d''4-. r4 f''4-. | % 11
  r4 g''4-. r4 ees''4-. | % 12
  r4 ees''4-.\< r4 g''4-. | % 13
  r4 aes''4-. r4 ees''4-. | % 14
  r4 c''4-. r4 f''4-. | % 15
  r4 f''4-.\! r4 d''4-. | % 16
  \break
  \mark \default g''4-.\mf ees''2-- bes''4-. | % 17
  f''4-. d''2-- bes''4-. | % 18
  g''4-. ees''2-- bes''4-. | % 19
  aes''4-. ees''2-- aes'4-. | % 20
  g''4-.\< d''2-- bes''4-. | % 21
  aes''4-. ees''2-- aes'4-. | % 22
  f''4-. c''2-- aes''4-. | % 23
  f''4-.\! d''2-- bes''4-. | % 24
  \break
  \mark \default g'4--\f bes'4-- ees''4-- g''4-- | % 25
  g''4-- ees''4-- c''4-- g'4-- | % 26
  f'4-- aes'4-- c''4-- f''4-- | % 27
  f''4-- d''4-- bes'4-- f'4-- | % 28
  g'4--\> c''4-- ees''4-- g''4-- | % 29
  f''4-- c''4-- aes'4-- f'4-- | % 30
  f'4--^\markup { \italic "rit." } bes'4-- d''4-- f''4-- | % 31
  g''4--\!\mp ees''4-- bes'4-- g'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 21" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 21" opus = "Play the sparkle on the off-beats, short and bright, exactly between the beats." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \minor \tempo "Allegretto" 4 = 108 \mark \default g''4-.\mf ees''2-- g'4-. | % 1
  g''4-. ees''2-- bes''4-. | % 2
  f''4-. c''2-- aes''4-. | % 3
  f''4-. c''2-- aes''4-. | % 4
  g''4-. ees''2-- g'4-. | % 5
  g''4-. d''2-- g'4-. | % 6
  g''4-. d''2-- g'4-. | % 7
  g''4-. ees''2-- g'4-. | % 8
  \break
  \mark \default r4 d''4-.\mp r4 g''4-. | % 9
  r4 g''4-. r4 ees''4-. | % 10
  r4 c''4-. r4 f''4-. | % 11
  r4 f''4-. r4 d''4-. | % 12
  r4 ees''4-.\< r4 g''4-. | % 13
  r4 f''4-. r4 c''4-. | % 14
  r4 ees''4-. r4 g''4-. | % 15
  r4 g''4-.\! r4 d''4-. | % 16
  \break
  \mark \default g''4-.\mf ees''2-- g'4-. | % 17
  g''4-. ees''2-- bes''4-. | % 18
  f''4-. d''2-- bes''4-. | % 19
  g''4-. d''2-- g'4-. | % 20
  g''4-.\< ees''2-- g'4-. | % 21
  aes''4-. ees''2-- aes'4-. | % 22
  f''4-. c''2-- aes''4-. | % 23
  g''4-.\! d''2-- g'4-. | % 24
  \break
  \mark \default f'4--\f aes'4-- c''4-- f''4-- | % 25
  f''4-- c''4-- aes'4-- f'4-- | % 26
  g'4-- c''4-- ees''4-- g''4-- | % 27
  g''4-- d''4-- b'4-- g'4-- | % 28
  aes'4--\> c''4-- ees''4-- aes''4-- | % 29
  f''4-- c''4-- aes'4-- f'4-- | % 30
  g'4--^\markup { \italic "rit." } b'4-- d''4-- g''4-- | % 31
  g''4--\!\mp ees''4-- c''4-- g'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 22" opus = "Single soft chimes, evenly spaced, like a music box; let each one ring before the next." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \minor \tempo "Adagio" 4 = 50 \mark \default f''2--\pp c''2-- | % 1
  g''2-- g'2-- | % 2
  f''2-- c''2-- | % 3
  g''2-- bes''2-- | % 4
  aes''2-- ees''2-- | % 5
  g''2-- bes''2-- | % 6
  g''2-- e''2-- | % 7
  f''2-- aes''2-- | % 8
  \break
  \mark \default f''2--\p des''2-- | % 9
  f''2-- bes''2-- | % 10
  g''2-- e''2-- | % 11
  f''2-- aes''2-- | % 12
  f''2--\< des''2-- | % 13
  f''2-- bes''2-- | % 14
  f''2-- c''2-- | % 15
  g''2--\! g'2-- | % 16
  \break
  \mark \default r4 c''4-.\mp r4 f''4-. | % 17
  r4 g''4-. r4 e''4-. | % 18
  r4 c''4-. r4 f''4-. | % 19
  r4 g''4-. r4 ees''4-. | % 20
  r4 ees''4-.\< r4 aes''4-. | % 21
  r4 f''4-. r4 des''4-. | % 22
  r4 des''4-. r4 f''4-. | % 23
  r4 g''4-.\! r4 e''4-. | % 24
  \break
  \mark \default g''2--\p e''2-- | % 25
  f''2-- aes''2-- | % 26
  f''2-- c''2-- | % 27
  g''2-- g'2-- | % 28
  f''2--\> des''2-- | % 29
  f''2-- bes''2-- | % 30
  g''2--^\markup { \italic "rit." } e''2-- | % 31
  f''2--\!\mp aes''2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 23" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 23" opus = "Gentle figures above the ground bass; fit them between the other lines and let each note ring." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key f \major \tempo "Moderato" 4 = 66 \mark \default f''2--\p c''4-- | % 1
  f''2-- a''4-- | % 2
  f''2-- d''4-- | % 3
  g''2-- g'4-- | % 4
  f''2-- c''4-- | % 5
  f''2-- a''4-- | % 6
  f''2-- d''4-- | % 7
  g''2-- g'4-- | % 8
  \break
  \mark \default f'4--\mp a'4-- c''4-- | % 9
  f''4-- d''4-- a'4-- | % 10
  f'4-- bes'4-- d''4-- | % 11
  g''4-- e''4-- c''4-- | % 12
  f'4--\< a'4-- c''4-- | % 13
  f''4-- d''4-- a'4-- | % 14
  f'4-- bes'4-- d''4-- | % 15
  g''4--\! e''4-- c''4-- | % 16
  \break
  \mark \default f'4--\mf a'4-- c''4-- | % 17
  f''4-- d''4-- a'4-- | % 18
  f'4-- bes'4-- d''4-- | % 19
  g''4-- e''4-- c''4-- | % 20
  f'4--\< a'4-- c''4-- | % 21
  f''4-- d''4-- a'4-- | % 22
  f'4-- bes'4-- d''4-- | % 23
  g''4--\! e''4-- c''4-- | % 24
  \break
  \mark \default f'4--\f a'4-- c''4-- | % 25
  f''4-- d''4-- a'4-- | % 26
  f'4-- bes'4-- d''4-- | % 27
  g''4-- e''4-- c''4-- | % 28
  f'4--\> a'4-- c''4-- | % 29
  f''4-- d''4-- a'4-- | % 30
  g'4--^\markup { \italic "rit." } c''4-- e''4-- | % 31
  f''4--\!\mp c''4-- a'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 24" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \minor \tempo "Andante" 4 = 72 \mark \default g''2--\p d''2-- | % 1
  f''2-- bes''2-- | % 2
  f''2-- d''2-- | % 3
  g''2-- g'2-- | % 4
  g''2-- ees''2-- | % 5
  fis''2-- a''2-- | % 6
  fis''2-- d''2-- | % 7
  g''2-- bes''2-- | % 8
  \break
  \mark \default r4 ees''4-.\mp r4 g''4-. | % 9
  r4 f''4-. r4 c''4-. | % 10
  r4 d''4-. r4 fis''4-. | % 11
  r4 g''4-. r4 d''4-. | % 12
  r4 ees''4-.\< r4 g''4-. | % 13
  r4 fis''4-. r4 d''4-. | % 14
  r4 d''4-. r4 g''4-. | % 15
  r4 fis''4-.\! r4 d''4-. | % 16
  \break
  \mark \default g'4--\f bes'4-- ees''4-- g''4-- | % 17
  fis''4-- d''4-- a'4-- fis'4-- | % 18
  g'4-- bes'4-- d''4-- g''4-- | % 19
  fis''4-- d''4-- a'4-- fis'4-- | % 20
  g'4--\< bes'4-- d''4-- g''4-- | % 21
  f''4-- c''4-- a'4-- f'4-- | % 22
  g'4-- c''4-- ees''4-- g''4-- | % 23
  fis''4--\! d''4-- a'4-- fis'4-- | % 24
  \break
  \mark \default g''4--\mf r4 d''4-- r4 | % 25
  g'4-- r4 g''4-- r4 | % 26
  fis''4-- r4 d''4-- r4 | % 27
  bes''4-- r4 g''4-- r4 | % 28
  g''4--\> r4 ees''4-- r4 | % 29
  a''4-- r4 f''4-- r4 | % 30
  fis''4--^\markup { \italic "rit." } r4 d''4-- r4 | % 31
  bes''4--\!\mp r4 g''4-- r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 25" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 25" opus = "Play the written figures steadily over the entries; stay quiet enough that the tune is always heard." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key a \minor \tempo "Allegro" 4 = 84 \mark \default a''2--\mp e''2-- | % 1
  f''2-- a''2-- | % 2
  f''2-- d''2-- | % 3
  gis''2-- gis'2-- | % 4
  a''2-- e''2-- | % 5
  f''2-- a''2-- | % 6
  f''2-- d''2-- | % 7
  gis''2-- gis'2-- | % 8
  \break
  \mark \default r4 e''4-. r4 a''4-. | % 9
  r4 f''4-. r4 c''4-. | % 10
  r4 d''4-. r4 f''4-. | % 11
  r4 gis''4-. r4 e''4-. | % 12
  r4 e''4-.\< r4 a''4-. | % 13
  r4 f''4-. r4 c''4-. | % 14
  r4 d''4-. r4 f''4-. | % 15
  r4 gis''4-.\! r4 e''4-. | % 16
  \break
  \mark \default a'4--\mf c''4-- e''4-- a''4-- | % 17
  f''4-- c''4-- a'4-- f'4-- | % 18
  f'4-- a'4-- d''4-- f''4-- | % 19
  gis''4-- e''4-- b'4-- gis'4-- | % 20
  a'4--\< c''4-- e''4-- a''4-- | % 21
  f''4-- c''4-- a'4-- f'4-- | % 22
  f'4-- a'4-- d''4-- f''4-- | % 23
  gis''4--\! e''4-- b'4-- gis'4-- | % 24
  \break
  \mark \default a''4-.\f e''2-- a'4-. | % 25
  f''4-. c''2-- a''4-. | % 26
  f''4-. d''2-- a''4-. | % 27
  gis''4-. e''2-- gis'4-. | % 28
  a''4-.\> e''2-- a'4-. | % 29
  f''4-. d''2-- a''4-. | % 30
  gis''4-.^\markup { \italic "rit." } e''2-- gis'4-. | % 31
  a''4-.\!\mp e''2-- a'4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 26" opus = "Bright, short strokes on the off-beats, with an accent where marked. Keep the tempo exactly with the snare." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Tempo di marcia" 4 = 100 \mark \default r4 bes'4-.\mf r4 ees''4-. | % 1
  r4 c''4-. r4 f''4-. | % 2
  r4 bes'4-. r4 d''4-. | % 3
  g'4-> bes'4-. ees''4-. g''4-. | % 4
  r4 c''4-. r4 ees''4-. | % 5
  r4 c''4-. r4 f''4-. | % 6
  r4 bes'4-. r4 d''4-. | % 7
  g'4-> bes'4-. ees''4-. g''4-. | % 8
  \break
  \mark \default r4 c''4-.\f r4 ees''4-. | % 9
  r4 c''4-. r4 f''4-. | % 10
  r4 bes'4-. r4 d''4-. | % 11
  g'4-> bes'4-. ees''4-. g''4-. | % 12
  r4 bes'4-.\< r4 ees''4-. | % 13
  r4 ees''4-. r4 aes''4-. | % 14
  r4 aes'4-. r4 c''4-. | % 15
  f'4->\! bes'4-. d''4-. f''4-. | % 16
  \break
  \mark \default r4 bes'4-. r4 ees''4-. | % 17
  r4 d''4-. r4 f''4-. | % 18
  r4 bes'4-. r4 ees''4-. | % 19
  aes'4-> c''4-. ees''4-. aes''4-. | % 20
  r4 c''4-.\< r4 ees''4-. | % 21
  r4 ees''4-. r4 g''4-. | % 22
  r4 aes'4-. r4 c''4-. | % 23
  f'4->\! bes'4-. d''4-. f''4-. | % 24
  \break
  \mark \default r4 bes'4-.\ff r4 ees''4-. | % 25
  r4 ees''4-. r4 g''4-. | % 26
  r4 aes'4-. r4 c''4-. | % 27
  f'4-> bes'4-. d''4-. f''4-. | % 28
  r4 c''4-.\> r4 ees''4-. | % 29
  r4 c''4-. r4 f''4-. | % 30
  r4 bes'4-.^\markup { \italic "rit." } r4 d''4-. | % 31
  g'4->\!\mp bes'4-. ees''4-. g''4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 27" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 27" opus = "Play the sparkle on the off-beats, short and bright, exactly between the beats." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key aes \major \tempo "Allegretto" 4 = 96 \mark \default aes''4-.\mf ees''2-- aes'4-. | % 1
  f''4-. des''2-- bes''4-. | % 2
  g''4-. ees''2-- bes''4-. | % 3
  aes''4-. ees''2-- aes'4-. | % 4
  f''4-. c''2-- aes''4-. | % 5
  f''4-. des''2-- bes''4-. | % 6
  g''4-. ees''2-- bes''4-. | % 7
  aes''4-. ees''2-- aes'4-. | % 8
  \break
  \mark \default r4 c''4-.\mp r4 f''4-. | % 9
  r4 f''4-. r4 des''4-. | % 10
  r4 ees''4-. r4 g''4-. | % 11
  r4 aes''4-. r4 ees''4-. | % 12
  r4 ees''4-.\< r4 aes''4-. | % 13
  r4 f''4-. r4 c''4-. | % 14
  r4 des''4-. r4 f''4-. | % 15
  r4 g''4-.\! r4 ees''4-. | % 16
  \break
  \mark \default aes''4-.\mf ees''2-- aes'4-. | % 17
  g''4-. ees''2-- bes''4-. | % 18
  aes''4-. ees''2-- aes'4-. | % 19
  f''4-. des''2-- aes''4-. | % 20
  f''4-.\< des''2-- aes''4-. | % 21
  aes''4-. ees''2-- aes'4-. | % 22
  f''4-. des''2-- bes''4-. | % 23
  g''4-.\! ees''2-- bes''4-. | % 24
  \break
  \mark \default aes'4--\f c''4-- ees''4-- aes''4-- | % 25
  f''4-- c''4-- aes'4-- f'4-- | % 26
  f'4-- bes'4-- des''4-- f''4-- | % 27
  g''4-- ees''4-- bes'4-- g'4-- | % 28
  f'4--\> aes'4-- c''4-- f''4-- | % 29
  f''4-- des''4-- bes'4-- f'4-- | % 30
  g'4--^\markup { \italic "rit." } bes'4-- ees''4-- g''4-- | % 31
  aes''4--\!\mp ees''4-- c''4-- aes'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 28" opus = "Gentle figures above the ground bass; fit them between the other lines and let each note ring." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \minor \tempo "Andante" 4 = 66 \mark \default f''2--\p d''2-- | % 1
  g''2-- g'2-- | % 2
  f''2-- d''2-- | % 3
  a''2-- a'2-- | % 4
  f''2-- d''2-- | % 5
  g''2-- bes''2-- | % 6
  f''2-- d''2-- | % 7
  a''2-- a'2-- | % 8
  \break
  \mark \default r4 d''4-.\mp r4 f''4-. | % 9
  r4 g''4-. r4 e''4-. | % 10
  r4 d''4-. r4 f''4-. | % 11
  r4 a''4-. r4 e''4-. | % 12
  r4 d''4-.\< r4 f''4-. | % 13
  r4 g''4-. r4 d''4-. | % 14
  r4 d''4-. r4 f''4-. | % 15
  r4 a''4-.\! r4 e''4-. | % 16
  \break
  \mark \default f'4--\mf a'4-- d''4-- f''4-- | % 17
  g''4-- e''4-- c''4-- g'4-- | % 18
  f'4-- bes'4-- d''4-- f''4-- | % 19
  a''4-- e''4-- cis''4-- a'4-- | % 20
  f'4--\< a'4-- d''4-- f''4-- | % 21
  g''4-- d''4-- bes'4-- g'4-- | % 22
  f'4-- bes'4-- d''4-- f''4-- | % 23
  a''4--\! e''4-- cis''4-- a'4-- | % 24
  \break
  \mark \default f''4-.\f d''2-- a''4-. | % 25
  g''4-. e''2-- g'4-. | % 26
  f''4-. d''2-- bes''4-. | % 27
  a''4-. e''2-- a'4-. | % 28
  f''4-.\> d''2-- a''4-. | % 29
  g''4-. d''2-- bes''4-. | % 30
  a''4-.^\markup { \italic "rit." } e''2-- a'4-. | % 31
  f''4-.\!\mp d''2-- a''4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 29" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 29" opus = "Play the written figures steadily over the entries; stay quiet enough that the tune is always heard." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key bes \major \tempo "Allegretto" 4 = 92 \mark \default f''2--\mp d''2-- | % 1
  f''2-- a''2-- | % 2
  g''2-- d''2-- | % 3
  g''2-- bes''2-- | % 4
  f''2-- d''2-- | % 5
  f''2-- a''2-- | % 6
  g''2-- d''2-- | % 7
  g''2-- bes''2-- | % 8
  \break
  \mark \default r4 d''4-. r4 f''4-. | % 9
  r4 f''4-. r4 c''4-. | % 10
  r4 d''4-. r4 g''4-. | % 11
  r4 g''4-. r4 ees''4-. | % 12
  r4 d''4-.\< r4 f''4-. | % 13
  r4 f''4-. r4 c''4-. | % 14
  r4 d''4-. r4 g''4-. | % 15
  r4 g''4-.\! r4 ees''4-. | % 16
  \break
  \mark \default f'4--\mf bes'4-- d''4-- f''4-- | % 17
  f''4-- c''4-- a'4-- f'4-- | % 18
  g'4-- bes'4-- d''4-- g''4-- | % 19
  g''4-- ees''4-- bes'4-- g'4-- | % 20
  f'4--\< bes'4-- d''4-- f''4-- | % 21
  f''4-- c''4-- a'4-- f'4-- | % 22
  g'4-- bes'4-- d''4-- g''4-- | % 23
  g''4--\! ees''4-- bes'4-- g'4-- | % 24
  \break
  \mark \default f''4-.\f d''2-- bes''4-. | % 25
  f''4-. c''2-- a''4-. | % 26
  g''4-. d''2-- bes''4-. | % 27
  g''4-. ees''2-- bes''4-. | % 28
  f''4-.\> d''2-- bes''4-. | % 29
  g''4-. ees''2-- bes''4-. | % 30
  f''4-.^\markup { \italic "rit." } c''2-- a''4-. | % 31
  f''4-.\!\mp d''2-- bes''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 30" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \major \tempo "Andante" 4 = 76 \mark \default g''2--\p e''2-- | % 1
  g''2-- g'2-- | % 2
  g''2-- d''2-- | % 3
  g''2-- g'2-- | % 4
  g''2-- e''2-- | % 5
  g''2-- g'2-- | % 6
  g''2-- d''2-- | % 7
  g''2-- g'2-- | % 8
  \break
  \mark \default r4 d''4-.\mp r4 g''4-. | % 9
  r4 g''4-. r4 e''4-. | % 10
  r4 c''4-. r4 f''4-. | % 11
  r4 f''4-. r4 d''4-. | % 12
  r4 e''4-.\< r4 g''4-. | % 13
  r4 f''4-. r4 c''4-. | % 14
  r4 e''4-. r4 g''4-. | % 15
  r4 g''4-.\! r4 d''4-. | % 16
  \break
  \mark \default g'4--\f c''4-- e''4-- g''4-- | % 17
  g''4-- d''4-- b'4-- g'4-- | % 18
  g'4-- b'4-- d''4-- g''4-- | % 19
  g''4-- d''4-- b'4-- g'4-- | % 20
  g'4--\< c''4-- e''4-- g''4-- | % 21
  a''4-- e''4-- c''4-- a'4-- | % 22
  f'4-- a'4-- d''4-- f''4-- | % 23
  g''4--\! d''4-- b'4-- g'4-- | % 24
  \break
  \mark \default g''4--\mf r4 e''4-- r4 | % 25
  g'4-- r4 g''4-- r4 | % 26
  f''4-- r4 c''4-- r4 | % 27
  a''4-- r4 f''4-- r4 | % 28
  f''4--\> r4 c''4-- r4 | % 29
  a''4-- r4 f''4-- r4 | % 30
  g''4--^\markup { \italic "rit." } r4 d''4-- r4 | % 31
  g'4--\!\mp r4 g''4-- r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 31" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 31" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \minor \tempo "Andante" 4 = 98 \mark \default r4 e''4-.\mf r4 a''4-. | % 1
  r4 a''4-. r4 e''4-. | % 2
  r4 d''4-. r4 f''4-. | % 3
  r4 f''4-. r4 d''4-. | % 4
  r4 e''4-. r4 gis''4-. | % 5
  r4 a''4-. r4 e''4-. | % 6
  r4 e''4-. r4 gis''4-. | % 7
  r4 a''4-. r4 e''4-. | % 8
  \break
  \mark \default gis''4-.\mp e''2-- gis'4-. | % 9
  a''4-. e''2-- a'4-. | % 10
  f''4-. d''2-- a''4-. | % 11
  g''4-. d''2-- g'4-. | % 12
  g''4-.\< e''2-- g'4-. | % 13
  f''4-. d''2-- a''4-. | % 14
  a''4-. e''2-- a'4-. | % 15
  gis''4-.\! e''2-- gis'4-. | % 16
  \break
  \mark \default a'4--\mf c''4-- e''4-- a''4-- | % 17
  g''4-- e''4-- c''4-- g'4-- | % 18
  g'4-- b'4-- d''4-- g''4-- | % 19
  g''4-- e''4-- c''4-- g'4-- | % 20
  f'4--\< a'4-- d''4-- f''4-- | % 21
  a''4-- e''4-- c''4-- a'4-- | % 22
  f'4-- a'4-- d''4-- f''4-- | % 23
  gis''4--\! e''4-- b'4-- gis'4-- | % 24
  \break
  \mark \default a''2--\f e''2-- | % 25
  a''2-- a'2-- | % 26
  f''2-- d''2-- | % 27
  f''2-- a''2-- | % 28
  f''2--\> c''2-- | % 29
  g''2-- g'2-- | % 30
  gis''2--^\markup { \italic "rit." } e''2-- | % 31
  a''2--\!\mp a'2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 32" opus = "Bright, accented notes that ring above the band; play the written figures exactly in time with the brass." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Moderato" 2 = 50 \mark \default g''4--\f r4 ees''4-- r4 | % 1
  bes''4-- r4 f''4-- r4 | % 2
  aes''4-- r4 ees''4-- r4 | % 3
  g'4-- r4 g''4-- r4 | % 4
  g''4-- r4 ees''4-- r4 | % 5
  bes''4-- r4 f''4-- r4 | % 6
  f''4-- r4 d''4-- r4 | % 7
  bes''4-- r4 g''4-- r4 | % 8
  \break
  \mark \default g''4-.\mp ees''2-- g'4-. | % 9
  aes''4-. ees''2-- aes'4-. | % 10
  f''4-. c''2-- aes''4-. | % 11
  g''4-. d''2-- bes''4-. | % 12
  g''4-.\< ees''2-- g'4-. | % 13
  aes''4-. ees''2-- aes'4-. | % 14
  g''4-. ees''2-- bes''4-. | % 15
  f''4-.\! d''2-- bes''4-. | % 16
  \break
  \mark \default g'4--\f bes'4-- ees''4-- g''4-- | % 17
  f''4-- d''4-- bes'4-- f'4-- | % 18
  g'4-- bes'4-- ees''4-- g''4-- | % 19
  g''4-- d''4-- bes'4-- g'4-- | % 20
  aes'4--\< c''4-- ees''4-- aes''4-- | % 21
  g''4-- ees''4-- bes'4-- g'4-- | % 22
  f'4-- aes'4-- c''4-- f''4-- | % 23
  f''4--\! d''4-- bes'4-- f'4-- | % 24
  \break
  \mark \default r4 bes'4-.\ff r4 ees''4-. | % 25
  r4 ees''4-. r4 g''4-. | % 26
  r4 aes'4-. r4 c''4-. | % 27
  f'4-> bes'4-. d''4-. f''4-. | % 28
  r4 c''4-.\> r4 ees''4-. | % 29
  r4 c''4-. r4 f''4-. | % 30
  r4 bes'4-.^\markup { \italic "rit." } r4 d''4-. | % 31
  g'4->\!\mp bes'4-. ees''4-. g''4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 33" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 33" opus = "Gentle figures above the ground bass; fit them between the other lines and let each note ring." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key aes \major \tempo "Adagio" 4 = 76 \mark \default aes''2--\p ees''2-- | % 1
  g''2-- bes''2-- | % 2
  f''2-- c''2-- | % 3
  g''2-- g'2-- | % 4
  f''2-- des''2-- | % 5
  aes''2-- aes'2-- | % 6
  f''2-- des''2-- | % 7
  g''2-- bes''2-- | % 8
  \break
  \mark \default r4 ees''4-.\mp r4 aes''4-. | % 9
  r4 g''4-. r4 ees''4-. | % 10
  r4 c''4-. r4 f''4-. | % 11
  r4 g''4-. r4 ees''4-. | % 12
  r4 des''4-.\< r4 f''4-. | % 13
  r4 aes''4-. r4 ees''4-. | % 14
  r4 des''4-. r4 f''4-. | % 15
  r4 g''4-.\! r4 ees''4-. | % 16
  \break
  \mark \default aes'4--\mf c''4-- ees''4-- aes''4-- | % 17
  g''4-- ees''4-- bes'4-- g'4-- | % 18
  f'4-- aes'4-- c''4-- f''4-- | % 19
  g''4-- ees''4-- c''4-- g'4-- | % 20
  f'4--\< aes'4-- des''4-- f''4-- | % 21
  aes''4-- ees''4-- c''4-- aes'4-- | % 22
  f'4-- aes'4-- des''4-- f''4-- | % 23
  g''4--\! ees''4-- bes'4-- g'4-- | % 24
  \break
  \mark \default aes''4-.\f ees''2-- aes'4-. | % 25
  g''4-. ees''2-- bes''4-. | % 26
  f''4-. c''2-- aes''4-. | % 27
  g''4-. ees''2-- g'4-. | % 28
  f''4-.\> des''2-- aes''4-. | % 29
  aes''4-. ees''2-- aes'4-. | % 30
  g''4-.^\markup { \italic "rit." } ees''2-- bes''4-. | % 31
  aes''4-.\!\mp ees''2-- aes'4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 34" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key d \minor \tempo "Moderato waltz" 4 = 132 \mark \default r4 a'4-.\mp d''4-. | % 1
  r4 a'8-. cis''8-. e''8-. cis''8-. | % 2
  r4 a'4-. d''4-. | % 3
  r4 g'8-. bes'8-. d''8-. bes'8-. | % 4
  r4 a'4-. d''4-. | % 5
  r4 a'8-. cis''8-. e''8-. cis''8-. | % 6
  r4 cis''4-. e''4-. | % 7
  r4 f'8-. a'8-. d''8-. a'8-. | % 8
  \break
  \mark \default r4 bes'4-.\mf d''4-. | % 9
  r4 g'8-. bes'8-. d''8-. bes'8-. | % 10
  r4 cis''4-. e''4-. | % 11
  r4 f'8-. a'8-. d''8-. a'8-. | % 12
  r4 bes'4-.\< d''4-. | % 13
  r4 g'8-. bes'8-. d''8-. bes'8-. | % 14
  r4 a'4-. d''4-. | % 15
  r4 a'8-.\! cis''8-. e''8-. cis''8-. | % 16
  \break
  \mark \default r4 a'4-.\f d''4-. | % 17
  r4 a'8-. cis''8-. e''8-. cis''8-. | % 18
  r4 a'4-. d''4-. | % 19
  r4 g'8-. c''8-. e''8-. c''8-. | % 20
  r4 a'4-.\< c''4-. | % 21
  r4 f'8-. bes'8-. d''8-. bes'8-. | % 22
  r4 bes'4-. d''4-. | % 23
  r4 a'8-.\! cis''8-. e''8-. cis''8-. | % 24
  \break
  \mark \default a''4--\mf r4 e''4-- | % 25
  a''4-- r4 f''4-- | % 26
  f''4-- r4 d''4-- | % 27
  a'4-- r4 a''4-- | % 28
  f''4--\> r4 d''4-- | % 29
  bes''4-- r4 g''4-- | % 30
  a''4--^\markup { \italic "rit." } r4 e''4-- | % 31
  a''4--\!\mp r4 f''4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 35" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 35" opus = "Play the written figures steadily over the entries; stay quiet enough that the tune is always heard." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Allegretto" 4 = 96 \mark \default f''2--\mp d''2-- | % 1
  f''2-- a''2-- | % 2
  g''2-- d''2-- | % 3
  g''2-- bes''2-- | % 4
  f''2-- d''2-- | % 5
  f''2-- a''2-- | % 6
  g''2-- d''2-- | % 7
  g''2-- bes''2-- | % 8
  \break
  \mark \default r4 d''4-. r4 f''4-. | % 9
  r4 f''4-. r4 c''4-. | % 10
  r4 d''4-. r4 g''4-. | % 11
  r4 g''4-. r4 ees''4-. | % 12
  r4 d''4-.\< r4 f''4-. | % 13
  r4 f''4-. r4 c''4-. | % 14
  r4 d''4-. r4 g''4-. | % 15
  r4 g''4-.\! r4 ees''4-. | % 16
  \break
  \mark \default f'4--\mf bes'4-- d''4-- f''4-- | % 17
  f''4-- c''4-- a'4-- f'4-- | % 18
  g'4-- bes'4-- d''4-- g''4-- | % 19
  g''4-- ees''4-- bes'4-- g'4-- | % 20
  f'4--\< bes'4-- d''4-- f''4-- | % 21
  f''4-- c''4-- a'4-- f'4-- | % 22
  g'4-- bes'4-- d''4-- g''4-- | % 23
  g''4--\! ees''4-- bes'4-- g'4-- | % 24
  \break
  \mark \default f''4-.\f d''2-- bes''4-. | % 25
  f''4-. c''2-- a''4-. | % 26
  g''4-. d''2-- bes''4-. | % 27
  g''4-. ees''2-- bes''4-. | % 28
  f''4-.\> d''2-- bes''4-. | % 29
  g''4-. ees''2-- bes''4-. | % 30
  f''4-.^\markup { \italic "rit." } c''2-- a''4-. | % 31
  f''4-.\!\mp d''2-- bes''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 36" opus = "Play the sparkle on the off-beats, short and bright, exactly between the beats." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \major \tempo "Allegretto" 4 = 106 \mark \default g''4-.\mf e''2-- g'4-. | % 1
  f''4-. c''2-- a''4-. | % 2
  f''4-. d''2-- a''4-. | % 3
  g''4-. d''2-- g'4-. | % 4
  g''4-. e''2-- g'4-. | % 5
  f''4-. d''2-- a''4-. | % 6
  g''4-. d''2-- g'4-. | % 7
  g''4-. e''2-- g'4-. | % 8
  \break
  \mark \default r4 e''4-.\mp r4 g''4-. | % 9
  r4 f''4-. r4 c''4-. | % 10
  r4 c''4-. r4 f''4-. | % 11
  r4 g''4-. r4 e''4-. | % 12
  r4 e''4-.\< r4 g''4-. | % 13
  r4 f''4-. r4 c''4-. | % 14
  r4 d''4-. r4 f''4-. | % 15
  r4 g''4-.\! r4 d''4-. | % 16
  \break
  \mark \default g''4-.\mf e''2-- g'4-. | % 17
  f''4-. d''2-- a''4-. | % 18
  g''4-. d''2-- g'4-. | % 19
  g''4-. e''2-- g'4-. | % 20
  g''4-.\< d''2-- g'4-. | % 21
  g''4-. e''2-- g'4-. | % 22
  f''4-. d''2-- a''4-. | % 23
  g''4-.\! d''2-- g'4-. | % 24
  \break
  \mark \default f'4--\f a'4-- d''4-- f''4-- | % 25
  g''4-- d''4-- b'4-- g'4-- | % 26
  g'4-- c''4-- e''4-- g''4-- | % 27
  a''4-- e''4-- c''4-- a'4-- | % 28
  f'4--\> a'4-- c''4-- f''4-- | % 29
  f''4-- d''4-- a'4-- f'4-- | % 30
  g'4--^\markup { \italic "rit." } b'4-- d''4-- g''4-- | % 31
  g''4--\!\mp e''4-- c''4-- g'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 37" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 37" opus = "Single soft chimes, evenly spaced, like a music box; let each one ring before the next." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \minor \tempo "Adagio" 4 = 50 \mark \default g''2--\pp ees''2-- | % 1
  aes''2-- aes'2-- | % 2
  f''2-- d''2-- | % 3
  g''2-- g'2-- | % 4
  g''2-- ees''2-- | % 5
  aes''2-- aes'2-- | % 6
  g''2-- d''2-- | % 7
  g''2-- g'2-- | % 8
  \break
  \mark \default g''2--\p ees''2-- | % 9
  g''2-- bes''2-- | % 10
  f''2-- c''2-- | % 11
  f''2-- aes''2-- | % 12
  g''2--\< ees''2-- | % 13
  f''2-- aes''2-- | % 14
  f''2-- c''2-- | % 15
  g''2--\! g'2-- | % 16
  \break
  \mark \default r4 ees''4-.\mp r4 g''4-. | % 17
  r4 aes''4-. r4 ees''4-. | % 18
  r4 d''4-. r4 g''4-. | % 19
  r4 g''4-. r4 ees''4-. | % 20
  r4 ees''4-.\< r4 aes''4-. | % 21
  r4 f''4-. r4 c''4-. | % 22
  r4 c''4-. r4 f''4-. | % 23
  r4 g''4-.\! r4 d''4-. | % 24
  \break
  \mark \default g''2--\p ees''2-- | % 25
  aes''2-- aes'2-- | % 26
  f''2-- c''2-- | % 27
  g''2-- g'2-- | % 28
  aes''2--\> ees''2-- | % 29
  f''2-- bes''2-- | % 30
  g''2--^\markup { \italic "rit." } d''2-- | % 31
  g''2--\!\mp g'2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 38" opus = "Gentle figures above the ground bass; fit them between the other lines and let each note ring." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key f \minor \tempo "Moderato" 4 = 58 \mark \default f''2--\p c''4-- | % 1
  f''2-- bes''4-- | % 2
  g''2-- ees''4-- | % 3
  aes''2-- aes'4-- | % 4
  f''2-- des''4-- | % 5
  f''2-- bes''4-- | % 6
  g''2-- e''4-- | % 7
  g''2-- g'4-- | % 8
  \break
  \mark \default f'4--\mp aes'4-- c''4-- | % 9
  f''4-- des''4-- bes'4-- | % 10
  g'4-- bes'4-- ees''4-- | % 11
  aes''4-- ees''4-- c''4-- | % 12
  f'4--\< aes'4-- des''4-- | % 13
  f''4-- des''4-- bes'4-- | % 14
  g'4-- c''4-- e''4-- | % 15
  g''4--\! e''4-- c''4-- | % 16
  \break
  \mark \default f'4--\mf aes'4-- c''4-- | % 17
  f''4-- des''4-- bes'4-- | % 18
  g'4-- bes'4-- ees''4-- | % 19
  aes''4-- ees''4-- c''4-- | % 20
  f'4--\< aes'4-- des''4-- | % 21
  f''4-- des''4-- bes'4-- | % 22
  g'4-- c''4-- e''4-- | % 23
  g''4--\! e''4-- c''4-- | % 24
  \break
  \mark \default f'4--\f aes'4-- c''4-- | % 25
  f''4-- des''4-- bes'4-- | % 26
  g'4-- bes'4-- ees''4-- | % 27
  aes''4-- ees''4-- c''4-- | % 28
  f'4--\> aes'4-- des''4-- | % 29
  f''4-- des''4-- bes'4-- | % 30
  g'4--^\markup { \italic "rit." } c''4-- e''4-- | % 31
  f''4--\!\mp c''4-- aes'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 39" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 39" opus = "Play the written figures steadily over the entries; stay quiet enough that the tune is always heard." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Moderato" 4 = 94 \mark \default f''2--\mp c''2-- | % 1
  g''2-- g'2-- | % 2
  f''2-- d''2-- | % 3
  g''2-- g'2-- | % 4
  f''2-- c''2-- | % 5
  g''2-- g'2-- | % 6
  f''2-- d''2-- | % 7
  g''2-- g'2-- | % 8
  \break
  \mark \default r4 c''4-. r4 f''4-. | % 9
  r4 g''4-. r4 e''4-. | % 10
  r4 d''4-. r4 f''4-. | % 11
  r4 g''4-. r4 e''4-. | % 12
  r4 c''4-.\< r4 f''4-. | % 13
  r4 g''4-. r4 e''4-. | % 14
  r4 d''4-. r4 f''4-. | % 15
  r4 g''4-.\! r4 e''4-. | % 16
  \break
  \mark \default f'4--\mf a'4-- c''4-- f''4-- | % 17
  g''4-- e''4-- c''4-- g'4-- | % 18
  f'4-- bes'4-- d''4-- f''4-- | % 19
  g''4-- e''4-- c''4-- g'4-- | % 20
  f'4--\< a'4-- c''4-- f''4-- | % 21
  g''4-- e''4-- c''4-- g'4-- | % 22
  f'4-- bes'4-- d''4-- f''4-- | % 23
  g''4--\! e''4-- c''4-- g'4-- | % 24
  \break
  \mark \default f''4-.\f c''2-- a''4-. | % 25
  g''4-. e''2-- g'4-. | % 26
  f''4-. d''2-- bes''4-. | % 27
  g''4-. e''2-- g'4-. | % 28
  f''4-.\> c''2-- a''4-. | % 29
  f''4-. d''2-- bes''4-. | % 30
  g''4-.^\markup { \italic "rit." } e''2-- g'4-. | % 31
  f''4-.\!\mp c''2-- a''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 40" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key g \minor \tempo "Adagio" 4 = 64 \mark \default g''2--\p d''2-- | % 1
  fis''2-- a''2-- | % 2
  g''2-- d''2-- | % 3
  g''2-- g'2-- | % 4
  g''2-- d''2-- | % 5
  fis''2-- a''2-- | % 6
  fis''2-- d''2-- | % 7
  g''2-- bes''2-- | % 8
  \break
  \mark \default r4 ees''4-.\mp r4 g''4-. | % 9
  r4 g''4-. r4 ees''4-. | % 10
  r4 d''4-. r4 fis''4-. | % 11
  r4 g''4-. r4 d''4-. | % 12
  r4 ees''4-.\< r4 g''4-. | % 13
  r4 g''4-. r4 ees''4-. | % 14
  r4 d''4-. r4 g''4-. | % 15
  r4 fis''4-.\! r4 d''4-. | % 16
  \break
  \mark \default g'4--\f bes'4-- d''4-- g''4-- | % 17
  fis''4-- d''4-- a'4-- fis'4-- | % 18
  g'4-- bes'4-- d''4-- g''4-- | % 19
  f''4-- c''4-- a'4-- f'4-- | % 20
  f'4--\< bes'4-- d''4-- f''4-- | % 21
  g''4-- ees''4-- bes'4-- g'4-- | % 22
  g'4-- c''4-- ees''4-- g''4-- | % 23
  fis''4--\! d''4-- a'4-- fis'4-- | % 24
  \break
  \mark \default g''4--\mf r4 d''4-- r4 | % 25
  bes''4-- r4 g''4-- r4 | % 26
  fis''4-- r4 d''4-- r4 | % 27
  a''4-- r4 fis''4-- r4 | % 28
  g''4--\> r4 ees''4-- r4 | % 29
  g'4-- r4 g''4-- r4 | % 30
  fis''4--^\markup { \italic "rit." } r4 d''4-- r4 | % 31
  bes''4--\!\mp r4 g''4-- r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 41" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 41" opus = "Bright, accented notes that ring above the band; play the written figures exactly in time with the brass." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Moderato" 2 = 50 \mark \default f''4--\f r4 d''4-- r4 | % 1
  bes''4-- r4 f''4-- r4 | % 2
  f''4-- r4 c''4-- r4 | % 3
  a''4-- r4 f''4-- r4 | % 4
  f''4-- r4 d''4-- r4 | % 5
  bes''4-- r4 f''4-- r4 | % 6
  f''4-- r4 c''4-- r4 | % 7
  bes''4-- r4 f''4-- r4 | % 8
  \break
  \key f \major \mark \default g''4-.\mp e''2-- g'4-. | % 9
  f''4-. c''2-- a''4-. | % 10
  f''4-. d''2-- bes''4-. | % 11
  f''4-. d''2-- bes''4-. | % 12
  f''4-.\< c''2-- a''4-. | % 13
  f''4-. d''2-- bes''4-. | % 14
  f''4-. d''2-- bes''4-. | % 15
  f''4-.\! c''2-- a''4-. | % 16
  \break
  \key bes \major \mark \default f'4--\f bes'4-- d''4-- f''4-- | % 17
  f''4-- d''4-- bes'4-- f'4-- | % 18
  f'4-- a'4-- c''4-- f''4-- | % 19
  f''4-- c''4-- a'4-- f'4-- | % 20
  f'4--\< a'4-- c''4-- f''4-- | % 21
  f''4-- c''4-- a'4-- f'4-- | % 22
  g'4-- bes'4-- d''4-- g''4-- | % 23
  f''4--\! c''4-- a'4-- f'4-- | % 24
  \break
  \mark \default r4 bes'4-.\ff r4 d''4-. | % 25
  r4 d''4-. r4 g''4-. | % 26
  r4 c''4-. r4 ees''4-. | % 27
  f'4-> a'4-. c''4-. f''4-. | % 28
  r4 bes'4-.\> r4 d''4-. | % 29
  r4 ees''4-. r4 g''4-. | % 30
  r4 a'4-.^\markup { \italic "rit." } r4 c''4-. | % 31
  f'4->\!\mp bes'4-. d''4-. f''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 42" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \major \tempo "Andante" 4 = 62 \mark \default g''2--\p e''2-- | % 1
  f''2-- a''2-- | % 2
  g''2-- d''2-- | % 3
  g''2-- g'2-- | % 4
  a''2-- e''2-- | % 5
  f''2-- a''2-- | % 6
  g''2-- d''2-- | % 7
  g''2-- g'2-- | % 8
  \break
  \mark \default r4 e''4-.\mp r4 a''4-. | % 9
  r4 g''4-. r4 e''4-. | % 10
  r4 e''4-. r4 g''4-. | % 11
  r4 f''4-. r4 c''4-. | % 12
  r4 e''4-.\< r4 g''4-. | % 13
  r4 f''4-. r4 d''4-. | % 14
  r4 e''4-. r4 a''4-. | % 15
  r4 g''4-.\! r4 d''4-. | % 16
  \break
  \mark \default g'4--\f c''4-- e''4-- g''4-- | % 17
  f''4-- d''4-- a'4-- f'4-- | % 18
  g'4-- b'4-- e''4-- g''4-- | % 19
  f''4-- c''4-- a'4-- f'4-- | % 20
  g'4--\< b'4-- e''4-- g''4-- | % 21
  f''4-- c''4-- a'4-- f'4-- | % 22
  f'4-- a'4-- d''4-- f''4-- | % 23
  g''4--\! d''4-- b'4-- g'4-- | % 24
  \break
  \mark \default g''4--\mf r4 e''4-- r4 | % 25
  a'4-- r4 a''4-- r4 | % 26
  g''4-- r4 e''4-- r4 | % 27
  a''4-- r4 f''4-- r4 | % 28
  f''4--\> r4 c''4-- r4 | % 29
  a''4-- r4 f''4-- r4 | % 30
  g''4--^\markup { \italic "rit." } r4 d''4-- r4 | % 31
  g'4--\!\mp r4 g''4-- r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 43" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 43" opus = "Gentle figures above the ground bass; fit them between the other lines and let each note ring." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key c \minor \tempo "Andante" 4 = 76 \mark \default g''2--\p ees''4-- | % 1
  f''2-- bes''4-- | % 2
  aes''2-- ees''4-- | % 3
  g''2-- g'4-- | % 4
  g''2-- ees''4-- | % 5
  f''2-- aes''4-- | % 6
  aes''2-- ees''4-- | % 7
  g''2-- g'4-- | % 8
  \break
  \mark \default g'4--\mp c''4-- ees''4-- | % 9
  f''4-- d''4-- bes'4-- | % 10
  aes'4-- c''4-- ees''4-- | % 11
  g''4-- d''4-- b'4-- | % 12
  g'4--\< c''4-- ees''4-- | % 13
  f''4-- c''4-- aes'4-- | % 14
  aes'4-- c''4-- ees''4-- | % 15
  g''4--\! d''4-- b'4-- | % 16
  \break
  \mark \default g'4--\mf c''4-- ees''4-- | % 17
  f''4-- d''4-- bes'4-- | % 18
  aes'4-- c''4-- ees''4-- | % 19
  g''4-- d''4-- b'4-- | % 20
  g'4--\< c''4-- ees''4-- | % 21
  f''4-- c''4-- aes'4-- | % 22
  aes'4-- c''4-- ees''4-- | % 23
  g''4--\! d''4-- b'4-- | % 24
  \break
  \mark \default g'4--\f c''4-- ees''4-- | % 25
  f''4-- d''4-- bes'4-- | % 26
  aes'4-- c''4-- ees''4-- | % 27
  g''4-- d''4-- b'4-- | % 28
  g'4--\> c''4-- ees''4-- | % 29
  f''4-- c''4-- aes'4-- | % 30
  g'4--^\markup { \italic "rit." } b'4-- d''4-- | % 31
  g''4--\!\mp ees''4-- c''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 44" opus = "Bright, short strokes on the off-beats, with an accent where marked. Keep the tempo exactly with the snare." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \minor \tempo "Tempo di marcia" 4 = 112 \mark \default r4 aes'4-.\mf r4 c''4-. | % 1
  r4 ees''4-. r4 g''4-. | % 2
  r4 c''4-. r4 e''4-. | % 3
  f'4-> aes'4-. c''4-. f''4-. | % 4
  r4 aes'4-. r4 des''4-. | % 5
  r4 ees''4-. r4 g''4-. | % 6
  r4 c''4-. r4 e''4-. | % 7
  f'4-> aes'4-. c''4-. f''4-. | % 8
  \break
  \key aes \major \mark \default r4 c''4-.\f r4 ees''4-. | % 9
  r4 des''4-. r4 f''4-. | % 10
  r4 bes'4-. r4 ees''4-. | % 11
  aes'4-> c''4-. ees''4-. aes''4-. | % 12
  r4 aes'4-.\< r4 c''4-. | % 13
  r4 des''4-. r4 f''4-. | % 14
  r4 c''4-. r4 ees''4-. | % 15
  aes'4->\! c''4-. ees''4-. aes''4-. | % 16
  \break
  \key f \minor \mark \default r4 aes'4-. r4 c''4-. | % 17
  r4 ees''4-. r4 g''4-. | % 18
  r4 c''4-. r4 ees''4-. | % 19
  f'4-> bes'4-. des''4-. f''4-. | % 20
  r4 aes'4-.\< r4 des''4-. | % 21
  r4 ees''4-. r4 aes''4-. | % 22
  r4 bes'4-. r4 des''4-. | % 23
  g'4->\! c''4-. e''4-. g''4-. | % 24
  \break
  \mark \default r4 c''4-.\ff r4 e''4-. | % 25
  r4 c''4-. r4 f''4-. | % 26
  r4 aes'4-. r4 des''4-. | % 27
  g'4-> bes'4-. ees''4-. g''4-. | % 28
  r4 aes'4-.\> r4 des''4-. | % 29
  r4 des''4-. r4 f''4-. | % 30
  r4 c''4-.^\markup { \italic "rit." } r4 e''4-. | % 31
  f'4->\!\mp aes'4-. c''4-. f''4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 45" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 45" opus = "Play the written figures steadily over the entries; stay quiet enough that the tune is always heard." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key f \major \tempo "Moderato" 4 = 98 \mark \default f''2--\mp c''2-- | % 1
  g''2-- g'2-- | % 2
  f''2-- d''2-- | % 3
  f''2-- bes''2-- | % 4
  f''2-- c''2-- | % 5
  g''2-- g'2-- | % 6
  f''2-- d''2-- | % 7
  f''2-- bes''2-- | % 8
  \break
  \mark \default r4 c''4-. r4 f''4-. | % 9
  r4 g''4-. r4 e''4-. | % 10
  r4 d''4-. r4 f''4-. | % 11
  r4 f''4-. r4 d''4-. | % 12
  r4 c''4-.\< r4 f''4-. | % 13
  r4 g''4-. r4 e''4-. | % 14
  r4 d''4-. r4 f''4-. | % 15
  r4 f''4-.\! r4 d''4-. | % 16
  \break
  \mark \default f'4--\mf a'4-- c''4-- f''4-- | % 17
  g''4-- e''4-- c''4-- g'4-- | % 18
  f'4-- a'4-- d''4-- f''4-- | % 19
  f''4-- d''4-- bes'4-- f'4-- | % 20
  f'4--\< a'4-- c''4-- f''4-- | % 21
  g''4-- e''4-- c''4-- g'4-- | % 22
  f'4-- a'4-- d''4-- f''4-- | % 23
  f''4--\! d''4-- bes'4-- f'4-- | % 24
  \break
  \mark \default f''4-.\f c''2-- a''4-. | % 25
  g''4-. e''2-- g'4-. | % 26
  f''4-. d''2-- a''4-. | % 27
  f''4-. d''2-- bes''4-. | % 28
  f''4-.\> c''2-- a''4-. | % 29
  f''4-. d''2-- bes''4-. | % 30
  g''4-.^\markup { \italic "rit." } e''2-- g'4-. | % 31
  f''4-.\!\mp c''2-- a''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 46" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key g \minor \tempo "Allegro" 4. = 68 \mark \default g'8->\mf bes'8-. d''8-. bes'8-> d''8-. bes'8-. | % 1
  f'8-> a'8-. c''8-. a'8-> c''8-. a'8-. | % 2
  f'8-> bes'8-. d''8-. bes'8-> d''8-. bes'8-. | % 3
  g'8-> c''8-. ees''8-. g''8-> ees''8-. c''8-. | % 4
  g'8-> bes'8-. d''8-. bes'8-> d''8-. bes'8-. | % 5
  f'8-> a'8-. c''8-. a'8-> c''8-. a'8-. | % 6
  fis'8-> a'8-. d''8-. a'8-> d''8-. a'8-. | % 7
  g'8-> bes'8-. d''8-. g''8-> d''8-. bes'8-. | % 8
  \break
  \mark \default g''4--\mp r4 ees''4-- | % 9
  a''4-- r4 f''4-- | % 10
  fis''4-- r4 d''4-- | % 11
  bes''4-- r4 g''4-- | % 12
  g''4--\< r4 ees''4-- | % 13
  g'4-- r4 g''4-- | % 14
  g''4-- r4 d''4-- | % 15
  a''4--\! r4 fis''4-- | % 16
  \break
  \mark \default g'8->\f bes'8-. d''8-. bes'8-> d''8-. bes'8-. | % 17
  f'8-> a'8-. c''8-. a'8-> c''8-. a'8-. | % 18
  f'8-> bes'8-. d''8-. bes'8-> d''8-. bes'8-. | % 19
  g'8-> c''8-. ees''8-. g''8-> ees''8-. c''8-. | % 20
  fis'8->\< a'8-. d''8-. a'8-> d''8-. a'8-. | % 21
  g'8-> bes'8-. ees''8-. bes'8-> ees''8-. bes'8-. | % 22
  g'8-> c''8-. ees''8-. c''8-> ees''8-. c''8-. | % 23
  fis'8->\! a'8-. d''8-. fis''8-> d''8-. a'8-. | % 24
  \break
  \mark \default fis'8->\mf a'8-. d''8-. a'8-> d''8-. a'8-. | % 25
  g'8-> bes'8-. d''8-. bes'8-> d''8-. bes'8-. | % 26
  g'8-> bes'8-. ees''8-. bes'8-> ees''8-. bes'8-. | % 27
  f'8-> a'8-. c''8-. f''8-> c''8-. a'8-. | % 28
  g'8->\> bes'8-. ees''8-. bes'8-> ees''8-. bes'8-. | % 29
  f'8-> a'8-. c''8-. a'8-> c''8-. a'8-. | % 30
  fis'8->^\markup { \italic "rit." } a'8-. d''8-. a'8-> d''8-. a'8-. | % 31
  g'8->\!\mp bes'8-. d''8-. g''8-> d''8-. bes'8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 47" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 47" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \minor \tempo \markup { \bold "Swing!" \concat { "(" \note {8} #UP \note {8} #UP " = " \note {4} #UP \raise #1 \tiny "3" \note {8} #UP ")" } } 4 = 102 \mark \default r4. c''8-.\mf r4. e''8-. | % 1
  r8 g'8-. r4. b'8-. r8 d''8-. | % 2
  r4. e''8-. r8 c''8-. r8 g''8-. | % 3
  r4. b'8-. r8 d''8-. g''8-. d''8-. | % 4
  r4. c''8-. r4. e''8-. | % 5
  r8 gis'8-. r4. b'8-. r8 e''8-. | % 6
  r4. e''8-. r8 b'8-. r8 gis''8-. | % 7
  r4. c''8-. r8 e''8-. a''8-. e''8-. | % 8
  \break
  \key c \major \mark \default r4. b'8-.\mp r4. d''8-. | % 9
  r8 g'8-. r4. c''8-. r8 e''8-. | % 10
  r4. d''8-. r8 a'8-. r8 f''8-. | % 11
  r4. b'8-. r8 d''8-. g''8-. d''8-. | % 12
  r4. c''8-.\< r4. e''8-. | % 13
  r8 f'8-. r4. a'8-. r8 c''8-. | % 14
  r4. e''8-. r8 c''8-. r8 g''8-. | % 15
  r4. c''8-.\! r8 e''8-. g''8-. e''8-. | % 16
  \break
  \key a \minor \mark \default r4. c''8-.\f r4. e''8-. | % 17
  r8 g'8-. r4. b'8-. r8 d''8-. | % 18
  r4. e''8-. r8 c''8-. r8 g''8-. | % 19
  r4. b'8-. r8 d''8-. g''8-. d''8-. | % 20
  r4. b'8-.\< r4. d''8-. | % 21
  r8 f'8-. r4. a'8-. r8 d''8-. | % 22
  r4. d''8-. r8 a'8-. r8 f''8-. | % 23
  r4. b'8-.\! r8 e''8-. gis''8-. e''8-. | % 24
  \break
  \mark \default r4. a'8-.\mf r4. d''8-. | % 25
  r8 f'8-. r4. a'8-. r8 d''8-. | % 26
  r4. e''8-. r8 c''8-. r8 a''8-. | % 27
  r4. b'8-. r8 e''8-. gis''8-. e''8-. | % 28
  r4. a'8-.\> r4. c''8-. | % 29
  r8 f'8-. r4. a'8-. r8 d''8-. | % 30
  r4. e''8-.^\markup { \italic "rit." } r8 b'8-. r8 gis''8-. | % 31
  r4. c''8-.\!\mp r8 e''8-. a''8-. e''8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 48" opus = "Gentle figures above the ground bass; fit them between the other lines and let each note ring." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Adagio" 4 = 62 \mark \default g''2--\p ees''2-- | % 1
  g''2-- g'2-- | % 2
  aes''2-- ees''2-- | % 3
  f''2-- bes''2-- | % 4
  g''2-- ees''2-- | % 5
  g''2-- g'2-- | % 6
  aes''2-- ees''2-- | % 7
  f''2-- bes''2-- | % 8
  \break
  \mark \default r4 ees''4-.\mp r4 g''4-. | % 9
  r4 g''4-. r4 ees''4-. | % 10
  r4 ees''4-. r4 aes''4-. | % 11
  r4 f''4-. r4 d''4-. | % 12
  r4 ees''4-.\< r4 g''4-. | % 13
  r4 g''4-. r4 ees''4-. | % 14
  r4 ees''4-. r4 aes''4-. | % 15
  r4 f''4-.\! r4 d''4-. | % 16
  \break
  \mark \default g'4--\mf bes'4-- ees''4-- g''4-- | % 17
  g''4-- ees''4-- c''4-- g'4-- | % 18
  aes'4-- c''4-- ees''4-- aes''4-- | % 19
  f''4-- d''4-- bes'4-- f'4-- | % 20
  g'4--\< bes'4-- ees''4-- g''4-- | % 21
  g''4-- ees''4-- c''4-- g'4-- | % 22
  aes'4-- c''4-- ees''4-- aes''4-- | % 23
  f''4--\! d''4-- bes'4-- f'4-- | % 24
  \break
  \mark \default g''4-.\f ees''2-- bes''4-. | % 25
  g''4-. ees''2-- g'4-. | % 26
  aes''4-. ees''2-- aes'4-. | % 27
  f''4-. d''2-- bes''4-. | % 28
  g''4-.\> ees''2-- bes''4-. | % 29
  g''4-. ees''2-- g'4-. | % 30
  f''4-.^\markup { \italic "rit." } d''2-- bes''4-. | % 31
  g''4-.\!\mp ees''2-- bes''4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 49" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 49" opus = "Play the written figures steadily over the entries; stay quiet enough that the tune is always heard." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key aes \major \tempo "Allegro" 4 = 100 \mark \default aes''2--\mp ees''2-- | % 1
  g''2-- bes''2-- | % 2
  f''2-- des''2-- | % 3
  g''2-- bes''2-- | % 4
  aes''2-- ees''2-- | % 5
  g''2-- bes''2-- | % 6
  f''2-- des''2-- | % 7
  g''2-- bes''2-- | % 8
  \break
  \mark \default r4 ees''4-. r4 aes''4-. | % 9
  r4 g''4-. r4 ees''4-. | % 10
  r4 des''4-. r4 f''4-. | % 11
  r4 g''4-. r4 ees''4-. | % 12
  r4 ees''4-.\< r4 aes''4-. | % 13
  r4 g''4-. r4 ees''4-. | % 14
  r4 des''4-. r4 f''4-. | % 15
  r4 g''4-.\! r4 ees''4-. | % 16
  \break
  \mark \default aes'4--\mf c''4-- ees''4-- aes''4-- | % 17
  g''4-- ees''4-- bes'4-- g'4-- | % 18
  f'4-- aes'4-- des''4-- f''4-- | % 19
  g''4-- ees''4-- bes'4-- g'4-- | % 20
  aes'4--\< c''4-- ees''4-- aes''4-- | % 21
  g''4-- ees''4-- bes'4-- g'4-- | % 22
  f'4-- aes'4-- des''4-- f''4-- | % 23
  g''4--\! ees''4-- bes'4-- g'4-- | % 24
  \break
  \mark \default aes''4-.\f ees''2-- aes'4-. | % 25
  g''4-. ees''2-- bes''4-. | % 26
  f''4-. des''2-- aes''4-. | % 27
  g''4-. ees''2-- bes''4-. | % 28
  aes''4-.\> ees''2-- aes'4-. | % 29
  f''4-. des''2-- aes''4-. | % 30
  g''4-.^\markup { \italic "rit." } ees''2-- bes''4-. | % 31
  aes''4-.\!\mp ees''2-- aes'4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 50" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \minor \tempo "Moderato" 4 = 64 \mark \default f''2--\p d''2-- | % 1
  g''2-- g'2-- | % 2
  a''2-- e''2-- | % 3
  f''2-- a''2-- | % 4
  f''2-- d''2-- | % 5
  g''2-- g'2-- | % 6
  a''2-- e''2-- | % 7
  f''2-- a''2-- | % 8
  \break
  \key f \major \mark \default r4 c''4-.\mp r4 f''4-. | % 9
  r4 g''4-. r4 d''4-. | % 10
  r4 e''4-. r4 g''4-. | % 11
  r4 f''4-. r4 c''4-. | % 12
  r4 d''4-.\< r4 f''4-. | % 13
  r4 f''4-. r4 d''4-. | % 14
  r4 d''4-. r4 f''4-. | % 15
  r4 f''4-.\! r4 c''4-. | % 16
  \break
  \key d \minor \mark \default f'4--\f a'4-- d''4-- f''4-- | % 17
  g''4-- e''4-- c''4-- g'4-- | % 18
  f'4-- a'4-- c''4-- f''4-- | % 19
  g''4-- d''4-- bes'4-- g'4-- | % 20
  a'4--\< cis''4-- e''4-- a''4-- | % 21
  f''4-- d''4-- bes'4-- f'4-- | % 22
  g'4-- bes'4-- d''4-- g''4-- | % 23
  a''4--\! e''4-- cis''4-- a'4-- | % 24
  \break
  \mark \default a''4--\mf r4 e''4-- r4 | % 25
  a''4-- r4 f''4-- r4 | % 26
  f''4-- r4 d''4-- r4 | % 27
  g'4-- r4 g''4-- r4 | % 28
  f''4--\> r4 d''4-- r4 | % 29
  bes''4-- r4 g''4-- r4 | % 30
  a''4--^\markup { \italic "rit." } r4 e''4-- r4 | % 31
  a''4--\!\mp r4 f''4-- r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 51" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 51" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key f \major \tempo "Jig tempo" 4. = 60 \mark \default f'8->\mf a'8-. c''8-. a'8-> c''8-. a'8-. | % 1
  f'8-> a'8-. c''8-. a'8-> c''8-. a'8-. | % 2
  f'8-> bes'8-. d''8-. bes'8-> d''8-. bes'8-. | % 3
  g'8-> bes'8-. d''8-. g''8-> d''8-. bes'8-. | % 4
  g'8-> c''8-. e''8-. c''8-> e''8-. c''8-. | % 5
  f'8-> a'8-. c''8-. a'8-> c''8-. a'8-. | % 6
  g'8-> c''8-. e''8-. c''8-> e''8-. c''8-. | % 7
  f'8-> a'8-. c''8-. f''8-> c''8-. a'8-. | % 8
  \break
  \key c \major \mark \default g''4--\mp r4 e''4-- | % 9
  g'4-- r4 g''4-- | % 10
  f''4-- r4 d''4-- | % 11
  a''4-- r4 f''4-- | % 12
  g''4--\< r4 d''4-- | % 13
  a'4-- r4 a''4-- | % 14
  f''4-- r4 c''4-- | % 15
  g'4--\! r4 g''4-- | % 16
  \break
  \key f \major \mark \default g'8->\f c''8-. e''8-. c''8-> e''8-. c''8-. | % 17
  f'8-> a'8-. c''8-. a'8-> c''8-. a'8-. | % 18
  g'8-> c''8-. e''8-. c''8-> e''8-. c''8-. | % 19
  a'8-> c''8-. e''8-. a''8-> e''8-. c''8-. | % 20
  g'8->\< bes'8-. d''8-. bes'8-> d''8-. bes'8-. | % 21
  g'8-> bes'8-. d''8-. bes'8-> d''8-. bes'8-. | % 22
  g'8-> bes'8-. d''8-. bes'8-> d''8-. bes'8-. | % 23
  g'8->\! c''8-. e''8-. g''8-> e''8-. c''8-. | % 24
  \break
  \mark \default f'8->\mf bes'8-. d''8-. bes'8-> d''8-. bes'8-. | % 25
  g'8-> bes'8-. d''8-. bes'8-> d''8-. bes'8-. | % 26
  g'8-> c''8-. e''8-. c''8-> e''8-. c''8-. | % 27
  f'8-> a'8-. c''8-. f''8-> c''8-. a'8-. | % 28
  f'8->\> bes'8-. d''8-. bes'8-> d''8-. bes'8-. | % 29
  g'8-> bes'8-. d''8-. bes'8-> d''8-. bes'8-. | % 30
  g'8->^\markup { \italic "rit." } c''8-. e''8-. c''8-> e''8-. c''8-. | % 31
  f'8->\!\mp a'8-. c''8-. f''8-> c''8-. a'8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 52" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \minor \tempo "Easy swing" 4 = 124 \mark \default r4. bes'8-.\mf r4. d''8-. | % 1
  r8 f'8-. r4. bes'8-. r8 d''8-. | % 2
  r4. c''8-. r8 a'8-. r8 f''8-. | % 3
  r4. c''8-. r8 ees''8-. g''8-. ees''8-. | % 4
  r4. bes'8-. r4. d''8-. | % 5
  r8 fis'8-. r4. a'8-. r8 d''8-. | % 6
  r4. d''8-. r8 a'8-. r8 fis''8-. | % 7
  r4. bes'8-. r8 d''8-. g''8-. d''8-. | % 8
  \break
  \mark \default r4. bes'8-.\mp r4. ees''8-. | % 9
  r8 g'8-. r4. c''8-. r8 ees''8-. | % 10
  r4. c''8-. r8 a'8-. r8 f''8-. | % 11
  r4. bes'8-. r8 d''8-. f''8-. d''8-. | % 12
  r4. bes'8-.\< r4. ees''8-. | % 13
  r8 g'8-. r4. c''8-. r8 ees''8-. | % 14
  r4. ees''8-. r8 c''8-. r8 g''8-. | % 15
  r4. a'8-.\! r8 d''8-. fis''8-. d''8-. | % 16
  \break
  \tempo "Più mosso" 4 = 133 \mark \default r4. bes'8-.\f r4. d''8-. | % 17
  r8 fis'8-. r4. a'8-. r8 d''8-. | % 18
  r4. d''8-. r8 bes'8-. r8 g''8-. | % 19
  r4. a'8-. r8 c''8-. f''8-. c''8-. | % 20
  r4. bes'8-.\< r4. d''8-. | % 21
  r8 f'8-. r4. a'8-. r8 c''8-. | % 22
  r4. ees''8-. r8 c''8-. r8 g''8-. | % 23
  r4. a'8-.\! r8 d''8-. fis''8-. d''8-. | % 24
  \break
  \mark \default r4. bes'8-.\mf r4. d''8-. | % 25
  r8 g'8-. r4. bes'8-. r8 ees''8-. | % 26
  r4. d''8-. r8 a'8-. r8 fis''8-. | % 27
  r4. a'8-. r8 d''8-. fis''8-. d''8-. | % 28
  r4. bes'8-.\> r4. ees''8-. | % 29
  r8 f'8-. r4. a'8-. r8 c''8-. | % 30
  r4. d''8-.^\markup { \italic "rit." } r8 a'8-. r8 fis''8-. | % 31
  r4. bes'8-.\!\mp r8 d''8-. g''8-. d''8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 53" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 53" opus = "Gentle figures above the ground bass; fit them between the other lines and let each note ring." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \minor \tempo "Moderato" 4 = 72 \mark \default a''2--\p e''2-- | % 1
  f''2-- a''2-- | % 2
  g''2-- d''2-- | % 3
  g''2-- g'2-- | % 4
  f''2-- c''2-- | % 5
  f''2-- a''2-- | % 6
  gis''2-- e''2-- | % 7
  gis''2-- b''2-- | % 8
  \break
  \mark \default r4 e''4-.\mp r4 a''4-. | % 9
  r4 f''4-. r4 d''4-. | % 10
  r4 d''4-. r4 g''4-. | % 11
  r4 g''4-. r4 e''4-. | % 12
  r4 c''4-.\< r4 f''4-. | % 13
  r4 f''4-. r4 d''4-. | % 14
  r4 e''4-. r4 gis''4-. | % 15
  r4 gis''4-.\! r4 e''4-. | % 16
  \break
  \mark \default a'4--\mf c''4-- e''4-- a''4-- | % 17
  f''4-- d''4-- a'4-- f'4-- | % 18
  g'4-- b'4-- d''4-- g''4-- | % 19
  g''4-- e''4-- c''4-- g'4-- | % 20
  f'4--\< a'4-- c''4-- f''4-- | % 21
  f''4-- d''4-- a'4-- f'4-- | % 22
  gis'4-- b'4-- e''4-- gis''4-- | % 23
  gis''4--\! e''4-- b'4-- gis'4-- | % 24
  \break
  \mark \default a''4-.\f e''2-- a'4-. | % 25
  f''4-. d''2-- a''4-. | % 26
  g''4-. d''2-- b''4-. | % 27
  g''4-. e''2-- g'4-. | % 28
  f''4-.\> c''2-- a''4-. | % 29
  f''4-. d''2-- a''4-. | % 30
  gis''4-.^\markup { \italic "rit." } e''2-- b''4-. | % 31
  a''4-.\!\mp e''2-- a'4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 54" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key ees \major \tempo "Allegretto" 4 = 86 \mark \default r4 ees''4-.\mf | % 1
  r4 g''4-. | % 2
  r4 ees''4-. | % 3
  r4 f''4-. | % 4
  r4 d''4-. | % 5
  r4 g''4-. | % 6
  r4 d''4-. | % 7
  r4 g''4-. | % 8
  \break
  \key bes \major \mark \default f''4-.\mp d''4-- | % 9
  f''4-. d''4-- | % 10
  g''4-. ees''4-- | % 11
  g''4-. ees''4-- | % 12
  f''4-.\< d''4-- | % 13
  g''4-. d''4-- | % 14
  g''4-. ees''4-- | % 15
  f''4-.\! d''4-- | % 16
  \break
  \key ees \major \tempo "Più mosso" 4 = 92 \mark \default g'4--\mf bes'4-- | % 17
  g''4-- ees''4-- | % 18
  f'4-- bes'4-- | % 19
  g''4-- ees''4-- | % 20
  g'4--\< c''4-- | % 21
  aes''4-- ees''4-- | % 22
  f'4-- aes'4-- | % 23
  f''4--\! d''4-- | % 24
  \break
  \mark \default aes''2--\f | % 25
  f''2-- | % 26
  f''2-- | % 27
  g''2-- | % 28
  aes''2--\> | % 29
  f''2-- | % 30
  f''2--^\markup { \italic "rit." } | % 31
  g''2--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 55" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 55" opus = "Play the written figures steadily over the entries; stay quiet enough that the tune is always heard." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key aes \major \tempo "Allegro" 4 = 82 \mark \default aes''2--\mp ees''2-- | % 1
  f''2-- aes''2-- | % 2
  g''2-- ees''2-- | % 3
  f''2-- aes''2-- | % 4
  aes''2-- ees''2-- | % 5
  f''2-- aes''2-- | % 6
  g''2-- ees''2-- | % 7
  f''2-- aes''2-- | % 8
  \break
  \mark \default r4 ees''4-. r4 aes''4-. | % 9
  r4 f''4-. r4 des''4-. | % 10
  r4 ees''4-. r4 g''4-. | % 11
  r4 f''4-. r4 des''4-. | % 12
  r4 ees''4-.\< r4 aes''4-. | % 13
  r4 f''4-. r4 des''4-. | % 14
  r4 ees''4-. r4 g''4-. | % 15
  r4 f''4-.\! r4 des''4-. | % 16
  \break
  \mark \default aes'4--\mf c''4-- ees''4-- aes''4-- | % 17
  f''4-- des''4-- aes'4-- f'4-- | % 18
  g'4-- bes'4-- ees''4-- g''4-- | % 19
  f''4-- des''4-- aes'4-- f'4-- | % 20
  aes'4--\< c''4-- ees''4-- aes''4-- | % 21
  f''4-- des''4-- aes'4-- f'4-- | % 22
  g'4-- bes'4-- ees''4-- g''4-- | % 23
  f''4--\! des''4-- aes'4-- f'4-- | % 24
  \break
  \mark \default aes''4-.\f ees''2-- aes'4-. | % 25
  f''4-. des''2-- aes''4-. | % 26
  g''4-. ees''2-- bes''4-. | % 27
  f''4-. des''2-- aes''4-. | % 28
  aes''4-.\> ees''2-- aes'4-. | % 29
  f''4-. des''2-- aes''4-. | % 30
  g''4-.^\markup { \italic "rit." } ees''2-- bes''4-. | % 31
  aes''4-.\!\mp ees''2-- aes'4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 56" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key d \minor \tempo "Moderato" 4 = 60 \mark \default f''2--\p d''2-- | % 1
  g''2-- bes''2-- | % 2
  g''2-- d''2-- | % 3
  f''2-- a''2-- | % 4
  f''2-- d''2-- | % 5
  g''2-- bes''2-- | % 6
  a''2-- e''2-- | % 7
  f''2-- a''2-- | % 8
  \break
  \mark \default r4 d''4-.\mp r4 f''4-. | % 9
  r4 f''4-. r4 d''4-. | % 10
  r4 d''4-. r4 g''4-. | % 11
  r4 a''4-. r4 e''4-. | % 12
  r4 d''4-.\< r4 f''4-. | % 13
  r4 f''4-. r4 d''4-. | % 14
  r4 d''4-. r4 g''4-. | % 15
  r4 a''4-.\! r4 e''4-. | % 16
  \break
  \tempo "Più mosso" 4 = 64 \mark \default f'4--\f a'4-- d''4-- f''4-- | % 17
  g''4-- e''4-- c''4-- g'4-- | % 18
  f'4-- a'4-- c''4-- f''4-- | % 19
  g''4-- d''4-- bes'4-- g'4-- | % 20
  f'4--\< a'4-- d''4-- f''4-- | % 21
  f''4-- c''4-- a'4-- f'4-- | % 22
  g'4-- bes'4-- d''4-- g''4-- | % 23
  a''4--\! e''4-- cis''4-- a'4-- | % 24
  \break
  \mark \default g''4--\mf r4 e''4-- r4 | % 25
  a''4-- r4 f''4-- r4 | % 26
  f''4-- r4 c''4-- r4 | % 27
  g'4-- r4 g''4-- r4 | % 28
  f''4--\> r4 d''4-- r4 | % 29
  bes''4-- r4 g''4-- r4 | % 30
  a''4--^\markup { \italic "rit." } r4 e''4-- r4 | % 31
  a''4--\!\mp r4 f''4-- r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 57" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 57" opus = "Bright, short strokes on the off-beats, with an accent where marked. Keep the tempo exactly with the snare." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key bes \major \tempo "March" 4 = 114 \mark \default r4 bes'4-.\mf r4 d''4-. | % 1
  r4 c''4-. r4 f''4-. | % 2
  r4 a'4-. r4 c''4-. | % 3
  g'4-> bes'4-. ees''4-. g''4-. | % 4
  r4 bes'4-. r4 d''4-. | % 5
  r4 c''4-. r4 f''4-. | % 6
  r4 a'4-. r4 c''4-. | % 7
  f'4-> bes'4-. d''4-. f''4-. | % 8
  \break
  \key f \major \mark \default r4 a'4-.\f r4 c''4-. | % 9
  r4 d''4-. r4 f''4-. | % 10
  r4 bes'4-. r4 d''4-. | % 11
  a'4-> c''4-. e''4-. a''4-. | % 12
  r4 a'4-.\< r4 d''4-. | % 13
  r4 d''4-. r4 f''4-. | % 14
  r4 bes'4-. r4 d''4-. | % 15
  f'4->\! a'4-. c''4-. f''4-. | % 16
  \break
  \key bes \major \mark \default r4 bes'4-. r4 d''4-. | % 17
  r4 c''4-. r4 f''4-. | % 18
  r4 bes'4-. r4 d''4-. | % 19
  f'4-> a'4-. d''4-. f''4-. | % 20
  r4 bes'4-.\< r4 ees''4-. | % 21
  r4 d''4-. r4 f''4-. | % 22
  r4 c''4-. r4 ees''4-. | % 23
  f'4->\! a'4-. c''4-. f''4-. | % 24
  \break
  \mark \default r4 a'4-.\ff r4 c''4-. | % 25
  r4 ees''4-. r4 g''4-. | % 26
  r4 bes'4-. r4 d''4-. | % 27
  f'4-> a'4-. c''4-. f''4-. | % 28
  r4 bes'4-.\> r4 d''4-. | % 29
  r4 ees''4-. r4 g''4-. | % 30
  r4 a'4-.^\markup { \italic "rit." } r4 c''4-. | % 31
  f'4->\!\mp bes'4-. d''4-. f''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 58" opus = "Gentle figures above the ground bass; fit them between the other lines and let each note ring." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key c \major \tempo "Andante" 4 = 62 \mark \default g''2--\p e''4-- | % 1
  g''2-- b''4-- | % 2
  a''2-- e''4-- | % 3
  g''2-- b''4-- | % 4
  f''2-- c''4-- | % 5
  g''2-- g'4-- | % 6
  f''2-- c''4-- | % 7
  g''2-- b''4-- | % 8
  \break
  \mark \default g'4--\mp c''4-- e''4-- | % 9
  g''4-- d''4-- b'4-- | % 10
  a'4-- c''4-- e''4-- | % 11
  g''4-- e''4-- b'4-- | % 12
  f'4--\< a'4-- c''4-- | % 13
  g''4-- e''4-- c''4-- | % 14
  f'4-- a'4-- c''4-- | % 15
  g''4--\! d''4-- b'4-- | % 16
  \break
  \tempo "Più mosso" 4 = 66 \mark \default g'4--\mf c''4-- e''4-- | % 17
  g''4-- d''4-- b'4-- | % 18
  a'4-- c''4-- e''4-- | % 19
  g''4-- e''4-- b'4-- | % 20
  f'4--\< a'4-- c''4-- | % 21
  g''4-- e''4-- c''4-- | % 22
  f'4-- a'4-- c''4-- | % 23
  g''4--\! d''4-- b'4-- | % 24
  \break
  \mark \default g'4--\f c''4-- e''4-- | % 25
  g''4-- d''4-- b'4-- | % 26
  a'4-- c''4-- e''4-- | % 27
  g''4-- e''4-- b'4-- | % 28
  f'4--\> a'4-- c''4-- | % 29
  g''4-- e''4-- c''4-- | % 30
  g'4--^\markup { \italic "rit." } b'4-- d''4-- | % 31
  g''4--\!\mp e''4-- c''4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 59" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 59" opus = "Play the written figures steadily over the entries; stay quiet enough that the tune is always heard." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \minor \tempo "Allegretto" 4 = 80 \mark \default g''2--\mp ees''2-- | % 1
  f''2-- aes''2-- | % 2
  f''2-- d''2-- | % 3
  g''2-- b''2-- | % 4
  g''2-- ees''2-- | % 5
  f''2-- aes''2-- | % 6
  f''2-- d''2-- | % 7
  g''2-- b''2-- | % 8
  \break
  \mark \default r4 ees''4-. r4 g''4-. | % 9
  r4 f''4-. r4 c''4-. | % 10
  r4 d''4-. r4 f''4-. | % 11
  r4 g''4-. r4 d''4-. | % 12
  r4 ees''4-.\< r4 g''4-. | % 13
  r4 f''4-. r4 c''4-. | % 14
  r4 d''4-. r4 f''4-. | % 15
  r4 g''4-.\! r4 d''4-. | % 16
  \break
  \mark \default g'4--\mf c''4-- ees''4-- g''4-- | % 17
  f''4-- c''4-- aes'4-- f'4-- | % 18
  f'4-- bes'4-- d''4-- f''4-- | % 19
  g''4-- d''4-- b'4-- g'4-- | % 20
  g'4--\< c''4-- ees''4-- g''4-- | % 21
  f''4-- c''4-- aes'4-- f'4-- | % 22
  f'4-- bes'4-- d''4-- f''4-- | % 23
  g''4--\! d''4-- b'4-- g'4-- | % 24
  \break
  \mark \default g''4-.\f ees''2-- g'4-. | % 25
  f''4-. c''2-- aes''4-. | % 26
  f''4-. d''2-- bes''4-. | % 27
  g''4-. d''2-- b''4-. | % 28
  g''4-.\> ees''2-- g'4-. | % 29
  f''4-. c''2-- aes''4-. | % 30
  g''4-.^\markup { \italic "rit." } d''2-- b''4-. | % 31
  g''4-.\!\mp ees''2-- g'4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 60" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \minor \tempo "Medium swing" 4 = 106 \mark \default r4. aes'8-.\mf r4. c''8-. | % 1
  r8 g'8-. r4. c''8-. r8 e''8-. | % 2
  r4. e''8-. r8 c''8-. r8 g''8-. | % 3
  r4. aes'8-. r8 des''8-. f''8-. des''8-. | % 4
  r4. aes'8-. r4. c''8-. | % 5
  r8 g'8-. r4. c''8-. r8 e''8-. | % 6
  r4. e''8-. r8 c''8-. r8 g''8-. | % 7
  r4. aes'8-. r8 c''8-. f''8-. c''8-. | % 8
  \break
  \key aes \major \mark \default r4. c''8-.\mp r4. ees''8-. | % 9
  r8 f'8-. r4. bes'8-. r8 des''8-. | % 10
  r4. ees''8-. r8 bes'8-. r8 g''8-. | % 11
  r4. c''8-. r8 ees''8-. aes''8-. ees''8-. | % 12
  r4. aes'8-.\< r4. c''8-. | % 13
  r8 f'8-. r4. aes'8-. r8 des''8-. | % 14
  r4. des''8-. r8 aes'8-. r8 f''8-. | % 15
  r4. c''8-.\! r8 ees''8-. aes''8-. ees''8-. | % 16
  \break
  \key f \minor \tempo "Più mosso" 4 = 114 \mark \default r4. aes'8-.\f r4. c''8-. | % 17
  r8 g'8-. r4. c''8-. r8 e''8-. | % 18
  r4. c''8-. r8 aes'8-. r8 f''8-. | % 19
  r4. bes'8-. r8 ees''8-. g''8-. ees''8-. | % 20
  r4. bes'8-.\< r4. des''8-. | % 21
  r8 f'8-. r4. aes'8-. r8 c''8-. | % 22
  r4. des''8-. r8 bes'8-. r8 f''8-. | % 23
  r4. c''8-.\! r8 e''8-. g''8-. e''8-. | % 24
  \break
  \mark \default r4. aes'8-.\mf r4. c''8-. | % 25
  r8 f'8-. r4. aes'8-. r8 des''8-. | % 26
  r4. e''8-. r8 c''8-. r8 g''8-. | % 27
  r4. c''8-. r8 e''8-. g''8-. e''8-. | % 28
  r4. aes'8-.\> r4. des''8-. | % 29
  r8 g'8-. r4. bes'8-. r8 ees''8-. | % 30
  r4. e''8-.^\markup { \italic "rit." } r8 c''8-. r8 g''8-. | % 31
  r4. aes'8-.\!\mp r8 c''8-. f''8-. c''8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 61" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 61" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key aes \major \tempo "Allegro" 4. = 70 \mark \default aes'8->\mf c''8-. ees''8-. c''8-> ees''8-. c''8-. | % 1
  g'8-> bes'8-. ees''8-. bes'8-> ees''8-. bes'8-. | % 2
  aes'8-> c''8-. ees''8-. c''8-> ees''8-. c''8-. | % 3
  f'8-> bes'8-. des''8-. f''8-> des''8-. bes'8-. | % 4
  f'8-> aes'8-. des''8-. aes'8-> des''8-. aes'8-. | % 5
  g'8-> bes'8-. ees''8-. bes'8-> ees''8-. bes'8-. | % 6
  g'8-> bes'8-. ees''8-. bes'8-> ees''8-. bes'8-. | % 7
  aes'8-> c''8-. ees''8-. aes''8-> ees''8-. c''8-. | % 8
  \break
  \mark \default aes''4--\mp r4 ees''4-- | % 9
  bes''4-- r4 g''4-- | % 10
  g''4-- r4 ees''4-- | % 11
  aes''4-- r4 f''4-- | % 12
  f''4--\< r4 des''4-- | % 13
  bes''4-- r4 g''4-- | % 14
  f''4-- r4 des''4-- | % 15
  bes''4--\! r4 g''4-- | % 16
  \break
  \mark \default f'8->\f aes'8-. c''8-. aes'8-> c''8-. aes'8-. | % 17
  g'8-> bes'8-. ees''8-. bes'8-> ees''8-. bes'8-. | % 18
  aes'8-> c''8-. ees''8-. c''8-> ees''8-. c''8-. | % 19
  f'8-> bes'8-. des''8-. f''8-> des''8-. bes'8-. | % 20
  g'8->\< c''8-. ees''8-. c''8-> ees''8-. c''8-. | % 21
  f'8-> aes'8-. des''8-. aes'8-> des''8-. aes'8-. | % 22
  f'8-> bes'8-. des''8-. bes'8-> des''8-. bes'8-. | % 23
  g'8->\! bes'8-. ees''8-. g''8-> ees''8-. bes'8-. | % 24
  \break
  \mark \default g'8->\mf bes'8-. ees''8-. bes'8-> ees''8-. bes'8-. | % 25
  f'8-> aes'8-. c''8-. aes'8-> c''8-. aes'8-. | % 26
  f'8-> aes'8-. des''8-. aes'8-> des''8-. aes'8-. | % 27
  g'8-> bes'8-. ees''8-. g''8-> ees''8-. bes'8-. | % 28
  f'8->\> aes'8-. c''8-. aes'8-> c''8-. aes'8-. | % 29
  f'8-> bes'8-. des''8-. bes'8-> des''8-. bes'8-. | % 30
  g'8->^\markup { \italic "rit." } bes'8-. ees''8-. bes'8-> ees''8-. bes'8-. | % 31
  aes'8->\!\mp c''8-. ees''8-. aes''8-> ees''8-. c''8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 62" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key c \minor \tempo "Tempo di valse" 4 = 108 \mark \default r4 c''4-.\mp ees''4-. | % 1
  r4 aes'8-. c''8-. ees''8-. c''8-. | % 2
  r4 bes'4-. d''4-. | % 3
  r4 g'8-. b'8-. d''8-. b'8-. | % 4
  r4 c''4-. ees''4-. | % 5
  r4 aes'8-. c''8-. ees''8-. c''8-. | % 6
  r4 b'4-. d''4-. | % 7
  r4 g'8-. c''8-. ees''8-. c''8-. | % 8
  \break
  \mark \default r4 c''4-.\mf ees''4-. | % 9
  r4 g'8-. c''8-. ees''8-. c''8-. | % 10
  r4 b'4-. d''4-. | % 11
  r4 g'8-. b'8-. d''8-. b'8-. | % 12
  r4 c''4-.\< ees''4-. | % 13
  r4 f'8-. aes'8-. c''8-. aes'8-. | % 14
  r4 c''4-. ees''4-. | % 15
  r4 g'8-.\! b'8-. d''8-. b'8-. | % 16
  \break
  \tempo "Più mosso" 4 = 116 \mark \default r4 c''4-.\f ees''4-. | % 17
  r4 aes'8-. c''8-. ees''8-. c''8-. | % 18
  r4 b'4-. d''4-. | % 19
  r4 g'8-. c''8-. ees''8-. c''8-. | % 20
  r4 bes'4-.\< d''4-. | % 21
  r4 g'8-. bes'8-. ees''8-. bes'8-. | % 22
  r4 aes'4-. c''4-. | % 23
  r4 g'8-.\! b'8-. d''8-. b'8-. | % 24
  \break
  \mark \default g''4--\mf r4 d''4-- | % 25
  b''4-- r4 g''4-- | % 26
  g''4-- r4 ees''4-- | % 27
  aes'4-- r4 aes''4-- | % 28
  f''4--\> r4 c''4-- | % 29
  aes''4-- r4 f''4-- | % 30
  g''4--^\markup { \italic "rit." } r4 d''4-- | % 31
  g'4--\!\mp r4 g''4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 63" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 63" opus = "Gentle figures above the ground bass; fit them between the other lines and let each note ring." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key bes \major \tempo "Adagio" 4 = 60 \mark \default f''2--\p d''4-- | % 1
  g''2-- bes''4-- | % 2
  g''2-- ees''4-- | % 3
  f''2-- a''4-- | % 4
  f''2-- d''4-- | % 5
  g''2-- bes''4-- | % 6
  g''2-- ees''4-- | % 7
  f''2-- a''4-- | % 8
  \break
  \mark \default f'4--\mp bes'4-- d''4-- | % 9
  g''4-- d''4-- bes'4-- | % 10
  g'4-- bes'4-- ees''4-- | % 11
  f''4-- c''4-- a'4-- | % 12
  f'4--\< bes'4-- d''4-- | % 13
  g''4-- d''4-- bes'4-- | % 14
  g'4-- bes'4-- ees''4-- | % 15
  f''4--\! c''4-- a'4-- | % 16
  \break
  \mark \default f'4--\mf bes'4-- d''4-- | % 17
  g''4-- d''4-- bes'4-- | % 18
  g'4-- bes'4-- ees''4-- | % 19
  f''4-- c''4-- a'4-- | % 20
  f'4--\< bes'4-- d''4-- | % 21
  g''4-- d''4-- bes'4-- | % 22
  g'4-- bes'4-- ees''4-- | % 23
  f''4--\! c''4-- a'4-- | % 24
  \break
  \mark \default f'4--\f bes'4-- d''4-- | % 25
  g''4-- d''4-- bes'4-- | % 26
  g'4-- bes'4-- ees''4-- | % 27
  f''4-- c''4-- a'4-- | % 28
  f'4--\> bes'4-- d''4-- | % 29
  g''4-- d''4-- bes'4-- | % 30
  f'4--^\markup { \italic "rit." } a'4-- c''4-- | % 31
  f''4--\!\mp d''4-- bes'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 64" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \major \tempo "Bossa nova" 4 = 104 \mark \default r8 c''8-.\mf r8 e''8-. r8 c''8-. r8 g''8-. | % 1
  r8 e''8-. r8 c''8-. r4 g''8-. e''8-. | % 2
  r8 b'8-. r8 d''8-. r8 b'8-. r8 g''8-. | % 3
  r8 e''8-. r8 c''8-. r4 g''8-. e''8-. | % 4
  r8 b'8-. r8 d''8-. r8 b'8-. r8 g''8-. | % 5
  r8 e''8-. r8 c''8-. r4 g''8-. e''8-. | % 6
  r8 b'8-. r8 d''8-. r8 b'8-. r8 g''8-. | % 7
  r8 e''8-. r8 c''8-. r4 g''8-. e''8-. | % 8
  \break
  \key g \major \mark \default r8 b'8-.\mp r8 d''8-. r8 b'8-. r8 g''8-. | % 9
  r8 d''8-. r8 b'8-. r4 fis''8-. d''8-. | % 10
  r8 c''8-. r8 e''8-. r8 c''8-. r8 g''8-. | % 11
  r8 e''8-. r8 c''8-. r4 g''8-. e''8-. | % 12
  r8 b'8-.\< r8 d''8-. r8 b'8-. r8 g''8-. | % 13
  r8 e''8-. r8 c''8-. r4 g''8-. e''8-. | % 14
  r8 b'8-. r8 d''8-. r8 b'8-. r8 g''8-. | % 15
  r8 d''8-.\! r8 b'8-. r4 g''8-. d''8-. | % 16
  \break
  \key c \major \tempo "Più mosso" 4 = 112 \mark \default r8 c''8-.\mf r8 e''8-. r8 c''8-. r8 g''8-. | % 17
  r8 e''8-. r8 c''8-. r4 g''8-. e''8-. | % 18
  r8 b'8-. r8 d''8-. r8 b'8-. r8 g''8-. | % 19
  r8 e''8-. r8 c''8-. r4 g''8-. e''8-. | % 20
  r8 a'8-.\< r8 d''8-. r8 a'8-. r8 f''8-. | % 21
  r8 d''8-. r8 b'8-. r4 g''8-. d''8-. | % 22
  r8 c''8-. r8 e''8-. r8 c''8-. r8 a''8-. | % 23
  r8 d''8-.\! r8 b'8-. r4 g''8-. d''8-. | % 24
  \break
  \mark \default r8 a'8-.\f r8 c''8-. r8 a'8-. r8 f''8-. | % 25
  r8 d''8-. r8 a'8-. r4 f''8-. d''8-. | % 26
  r8 b'8-. r8 d''8-. r8 b'8-. r8 g''8-. | % 27
  r8 e''8-. r8 c''8-. r4 g''8-. e''8-. | % 28
  r8 a'8-.\> r8 c''8-. r8 a'8-. r8 f''8-. | % 29
  r8 d''8-. r8 a'8-. r4 f''8-. d''8-. | % 30
  r8 b'8-.^\markup { \italic "rit." } r8 d''8-. r8 b'8-. r8 g''8-. | % 31
  r8 e''8-.\!\mp r8 c''8-. r4 g''8-. e''8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 65" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 65" opus = "Play the written figures steadily over the entries; stay quiet enough that the tune is always heard." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key g \minor \tempo "Allegretto" 4 = 98 \mark \default g''2--\mp d''2-- | % 1
  f''2-- a''2-- | % 2
  g''2-- ees''2-- | % 3
  fis''2-- a''2-- | % 4
  g''2-- d''2-- | % 5
  f''2-- a''2-- | % 6
  g''2-- ees''2-- | % 7
  fis''2-- a''2-- | % 8
  \break
  \mark \default r4 d''4-. r4 g''4-. | % 9
  r4 f''4-. r4 c''4-. | % 10
  r4 ees''4-. r4 g''4-. | % 11
  r4 fis''4-. r4 d''4-. | % 12
  r4 d''4-.\< r4 g''4-. | % 13
  r4 f''4-. r4 c''4-. | % 14
  r4 ees''4-. r4 g''4-. | % 15
  r4 fis''4-.\! r4 d''4-. | % 16
  \break
  \mark \default g'4--\mf bes'4-- d''4-- g''4-- | % 17
  f''4-- c''4-- a'4-- f'4-- | % 18
  g'4-- bes'4-- ees''4-- g''4-- | % 19
  fis''4-- d''4-- a'4-- fis'4-- | % 20
  g'4--\< bes'4-- d''4-- g''4-- | % 21
  f''4-- c''4-- a'4-- f'4-- | % 22
  g'4-- bes'4-- ees''4-- g''4-- | % 23
  fis''4--\! d''4-- a'4-- fis'4-- | % 24
  \break
  \mark \default g''4-.\f d''2-- bes''4-. | % 25
  f''4-. c''2-- a''4-. | % 26
  g''4-. ees''2-- bes''4-. | % 27
  fis''4-. d''2-- a''4-. | % 28
  g''4-.\> d''2-- bes''4-. | % 29
  g''4-. ees''2-- g'4-. | % 30
  fis''4-.^\markup { \italic "rit." } d''2-- a''4-. | % 31
  g''4-.\!\mp d''2-- bes''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 66" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \minor \tempo "Medium swing" 4 = 124 \mark \default r4. c''8-.\mf r4. e''8-. | % 1
  r8 gis'8-. r4. b'8-. r8 e''8-. | % 2
  r4. e''8-. r8 c''8-. r8 a''8-. | % 3
  r4. a'8-. r8 d''8-. f''8-. d''8-. | % 4
  r4. c''8-. r4. e''8-. | % 5
  r8 gis'8-. r4. b'8-. r8 e''8-. | % 6
  r4. e''8-. r8 b'8-. r8 gis''8-. | % 7
  r4. c''8-. r8 e''8-. a''8-. e''8-. | % 8
  \break
  \mark \default r4. a'8-.\mp r4. c''8-. | % 9
  r8 g'8-. r4. b'8-. r8 d''8-. | % 10
  r4. e''8-. r8 c''8-. r8 g''8-. | % 11
  r4. a'8-. r8 d''8-. f''8-. d''8-. | % 12
  r4. c''8-.\< r4. e''8-. | % 13
  r8 g'8-. r4. b'8-. r8 d''8-. | % 14
  r4. e''8-. r8 c''8-. r8 a''8-. | % 15
  r4. b'8-.\! r8 e''8-. gis''8-. e''8-. | % 16
  \break
  \tempo "Più mosso" 4 = 133 \mark \default r4. c''8-.\f r4. e''8-. | % 17
  r8 g'8-. r4. b'8-. r8 d''8-. | % 18
  r4. e''8-. r8 c''8-. r8 g''8-. | % 19
  r4. b'8-. r8 d''8-. g''8-. d''8-. | % 20
  r4. c''8-.\< r4. e''8-. | % 21
  r8 f'8-. r4. a'8-. r8 c''8-. | % 22
  r4. d''8-. r8 a'8-. r8 f''8-. | % 23
  r4. b'8-.\! r8 e''8-. gis''8-. e''8-. | % 24
  \break
  \mark \default r4. c''8-.\mf r4. e''8-. | % 25
  r8 f'8-. r4. a'8-. r8 c''8-. | % 26
  r4. e''8-. r8 c''8-. r8 g''8-. | % 27
  r4. b'8-. r8 d''8-. g''8-. d''8-. | % 28
  r4. a'8-.\> r4. c''8-. | % 29
  r8 g'8-. r4. b'8-. r8 d''8-. | % 30
  r4. e''8-.^\markup { \italic "rit." } r8 b'8-. r8 gis''8-. | % 31
  r4. c''8-.\!\mp r8 e''8-. a''8-. e''8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 67" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 67" opus = "Bright, short strokes on the off-beats, with an accent where marked. Keep the tempo exactly with the snare." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key f \major \tempo "Alla marcia" 4 = 100 \mark \default r8 a'8-.\mf r8 c''8-. | % 1
  r8 c''8-. r8 f''8-. | % 2
  r8 c''8-. r8 e''8-. | % 3
  f'8-> a'8-. c''8-. f''8-. | % 4
  r8 a'8-. r8 d''8-. | % 5
  r8 d''8-. r8 f''8-. | % 6
  r8 c''8-. r8 e''8-. | % 7
  f'8-> a'8-. c''8-. f''8-. | % 8
  \break
  \key c \major \mark \default r8 c''8-.\f r8 e''8-. | % 9
  r8 e''8-. r8 g''8-. | % 10
  r8 a'8-. r8 d''8-. | % 11
  f'8-> a'8-. c''8-. f''8-. | % 12
  r8 c''8-.\< r8 e''8-. | % 13
  r8 c''8-. r8 f''8-. | % 14
  r8 a'8-. r8 c''8-. | % 15
  g'8->\! c''8-. e''8-. g''8-. | % 16
  \break
  \key f \major \mark \default r8 a'8-. r8 c''8-. | % 17
  r8 c''8-. r8 f''8-. | % 18
  r8 c''8-. r8 e''8-. | % 19
  f'8-> a'8-. c''8-. f''8-. | % 20
  r8 c''8-.\< r8 e''8-. | % 21
  r8 c''8-. r8 f''8-. | % 22
  r8 bes'8-. r8 d''8-. | % 23
  g'8->\! c''8-. e''8-. g''8-. | % 24
  \break
  \mark \default r8 c''8-.\ff r8 e''8-. | % 25
  r8 e''8-. r8 g''8-. | % 26
  r8 a'8-. r8 c''8-. | % 27
  f'8-> a'8-. d''8-. f''8-. | % 28
  r8 bes'8-.\> r8 d''8-. | % 29
  r8 d''8-. r8 g''8-. | % 30
  r8 c''8-.^\markup { \italic "rit." } r8 e''8-. | % 31
  f'8->\!\mp a'8-. c''8-. f''8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 68" opus = "Gentle figures above the ground bass; fit them between the other lines and let each note ring." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \major \tempo "Moderato" 4 = 64 \mark \default g''2--\p d''2-- | % 1
  g''2-- g'2-- | % 2
  g''2-- e''2-- | % 3
  fis''2-- a''2-- | % 4
  g''2-- d''2-- | % 5
  g''2-- g'2-- | % 6
  a''2-- e''2-- | % 7
  fis''2-- a''2-- | % 8
  \break
  \mark \default r4 d''4-.\mp r4 g''4-. | % 9
  r4 g''4-. r4 e''4-. | % 10
  r4 e''4-. r4 g''4-. | % 11
  r4 fis''4-. r4 d''4-. | % 12
  r4 d''4-.\< r4 g''4-. | % 13
  r4 g''4-. r4 e''4-. | % 14
  r4 e''4-. r4 a''4-. | % 15
  r4 fis''4-.\! r4 d''4-. | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default g'4--\mf b'4-- d''4-- g''4-- | % 17
  g''4-- e''4-- c''4-- g'4-- | % 18
  g'4-- b'4-- e''4-- g''4-- | % 19
  fis''4-- d''4-- a'4-- fis'4-- | % 20
  g'4--\< b'4-- d''4-- g''4-- | % 21
  g''4-- e''4-- c''4-- g'4-- | % 22
  a'4-- c''4-- e''4-- a''4-- | % 23
  fis''4--\! d''4-- a'4-- fis'4-- | % 24
  \break
  \mark \default g''4-.\f d''2-- b''4-. | % 25
  g''4-. e''2-- g'4-. | % 26
  g''4-. e''2-- b''4-. | % 27
  fis''4-. d''2-- a''4-. | % 28
  g''4-.\> d''2-- b''4-. | % 29
  g''4-. e''2-- g'4-. | % 30
  fis''4-.^\markup { \italic "rit." } d''2-- a''4-. | % 31
  g''4-.\!\mp d''2-- b''4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 69" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 69" opus = "Play the written figures steadily over the entries; stay quiet enough that the tune is always heard." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key e \minor \tempo "Moderato" 4 = 100 \mark \default g''2--\mp e''2-- | % 1
  a''2-- a'2-- | % 2
  fis''2-- d''2-- | % 3
  fis''2-- b''2-- | % 4
  g''2-- e''2-- | % 5
  a''2-- a'2-- | % 6
  fis''2-- d''2-- | % 7
  fis''2-- b''2-- | % 8
  \break
  \mark \default r4 e''4-. r4 g''4-. | % 9
  r4 a''4-. r4 e''4-. | % 10
  r4 d''4-. r4 fis''4-. | % 11
  r4 fis''4-. r4 dis''4-. | % 12
  r4 e''4-.\< r4 g''4-. | % 13
  r4 a''4-. r4 e''4-. | % 14
  r4 d''4-. r4 fis''4-. | % 15
  r4 fis''4-.\! r4 dis''4-. | % 16
  \break
  \mark \default g'4--\mf b'4-- e''4-- g''4-- | % 17
  a''4-- e''4-- c''4-- a'4-- | % 18
  fis'4-- a'4-- d''4-- fis''4-- | % 19
  fis''4-- dis''4-- b'4-- fis'4-- | % 20
  g'4--\< b'4-- e''4-- g''4-- | % 21
  a''4-- e''4-- c''4-- a'4-- | % 22
  fis'4-- a'4-- d''4-- fis''4-- | % 23
  fis''4--\! dis''4-- b'4-- fis'4-- | % 24
  \break
  \mark \default g''4-.\f e''2-- b''4-. | % 25
  a''4-. e''2-- a'4-. | % 26
  fis''4-. d''2-- a''4-. | % 27
  fis''4-. dis''2-- b''4-. | % 28
  g''4-.\> e''2-- b''4-. | % 29
  a''4-. e''2-- a'4-. | % 30
  fis''4-.^\markup { \italic "rit." } dis''2-- b''4-. | % 31
  g''4-.\!\mp e''2-- b''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 70" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key ees \major \tempo "Moderato waltz" 4 = 116 \mark \default r4 bes'4-.\mp ees''4-. | % 1
  r4 g'8-. bes'8-. ees''8-. bes'8-. | % 2
  r4 aes'4-. c''4-. | % 3
  r4 f'8-. aes'8-. c''8-. aes'8-. | % 4
  r4 c''4-. ees''4-. | % 5
  r4 g'8-. bes'8-. ees''8-. bes'8-. | % 6
  r4 bes'4-. d''4-. | % 7
  r4 g'8-. bes'8-. ees''8-. bes'8-. | % 8
  \break
  \key bes \major \mark \default r4 bes'4-.\mf d''4-. | % 9
  r4 g'8-. bes'8-. d''8-. bes'8-. | % 10
  r4 c''4-. ees''4-. | % 11
  r4 f'8-. a'8-. c''8-. a'8-. | % 12
  r4 bes'4-.\< d''4-. | % 13
  r4 g'8-. bes'8-. ees''8-. bes'8-. | % 14
  r4 bes'4-. d''4-. | % 15
  r4 f'8-.\! bes'8-. d''8-. bes'8-. | % 16
  \break
  \key ees \major \tempo "Più mosso" 4 = 125 \mark \default r4 bes'4-.\f ees''4-. | % 17
  r4 g'8-. bes'8-. ees''8-. bes'8-. | % 18
  r4 bes'4-. ees''4-. | % 19
  r4 g'8-. bes'8-. d''8-. bes'8-. | % 20
  r4 c''4-.\< ees''4-. | % 21
  r4 aes'8-. c''8-. ees''8-. c''8-. | % 22
  r4 aes'4-. c''4-. | % 23
  r4 f'8-.\! bes'8-. d''8-. bes'8-. | % 24
  \break
  \mark \default f''4--\mf r4 c''4-- | % 25
  aes''4-- r4 f''4-- | % 26
  g''4-- r4 ees''4-- | % 27
  bes''4-- r4 g''4-- | % 28
  aes''4--\> r4 ees''4-- | % 29
  aes''4-- r4 f''4-- | % 30
  f''4--^\markup { \italic "rit." } r4 d''4-- | % 31
  bes''4--\!\mp r4 g''4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 71" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 71" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \major \tempo "Rhumba" 4 = 102 \mark \default r8 b'8-.\mf r8 d''8-. r8 b'8-. r8 g''8-. | % 1
  r8 e''8-. r8 c''8-. r4 g''8-. e''8-. | % 2
  r8 c''8-. r8 e''8-. r8 c''8-. r8 a''8-. | % 3
  r8 e''8-. r8 b'8-. r4 g''8-. e''8-. | % 4
  r8 b'8-. r8 d''8-. r8 b'8-. r8 fis''8-. | % 5
  r8 e''8-. r8 c''8-. r4 a''8-. e''8-. | % 6
  r8 a'8-. r8 d''8-. r8 a'8-. r8 fis''8-. | % 7
  r8 d''8-. r8 b'8-. r4 g''8-. d''8-. | % 8
  \break
  \mark \default r8 b'8-.\mp r8 e''8-. r8 b'8-. r8 g''8-. | % 9
  r8 e''8-. r8 c''8-. r4 a''8-. e''8-. | % 10
  r8 a'8-. r8 d''8-. r8 a'8-. r8 fis''8-. | % 11
  r8 d''8-. r8 b'8-. r4 g''8-. d''8-. | % 12
  r8 b'8-.\< r8 d''8-. r8 b'8-. r8 g''8-. | % 13
  r8 e''8-. r8 c''8-. r4 g''8-. e''8-. | % 14
  r8 b'8-. r8 d''8-. r8 b'8-. r8 g''8-. | % 15
  r8 d''8-.\! r8 a'8-. r4 fis''8-. d''8-. | % 16
  \break
  \mark \default r8 b'8-.\mf r8 d''8-. r8 b'8-. r8 g''8-. | % 17
  r8 e''8-. r8 c''8-. r4 g''8-. e''8-. | % 18
  r8 b'8-. r8 d''8-. r8 b'8-. r8 fis''8-. | % 19
  r8 e''8-. r8 c''8-. r4 g''8-. e''8-. | % 20
  r8 a'8-.\< r8 d''8-. r8 a'8-. r8 fis''8-. | % 21
  r8 d''8-. r8 b'8-. r4 g''8-. d''8-. | % 22
  r8 b'8-. r8 e''8-. r8 b'8-. r8 g''8-. | % 23
  r8 d''8-.\! r8 a'8-. r4 fis''8-. d''8-. | % 24
  \break
  \mark \default r8 b'8-.\f r8 d''8-. r8 b'8-. r8 g''8-. | % 25
  r8 d''8-. r8 b'8-. r4 g''8-. d''8-. | % 26
  r8 c''8-. r8 e''8-. r8 c''8-. r8 a''8-. | % 27
  r8 e''8-. r8 c''8-. r4 a''8-. e''8-. | % 28
  r8 b'8-.\> r8 e''8-. r8 b'8-. r8 g''8-. | % 29
  r8 e''8-. r8 c''8-. r4 a''8-. e''8-. | % 30
  r8 a'8-.^\markup { \italic "rit." } r8 d''8-. r8 a'8-. r8 fis''8-. | % 31
  r8 d''8-.\!\mp r8 b'8-. r4 g''8-. d''8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 72" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key e \minor \tempo "Driving rock" 4 = 126 \mark \default g'8->\mf e''8-. g'8-> e''8-. g'8-> e''8-. b'8-> e''8-. | % 1
  c''8-> g''8-. c''8-> g''8-. c''8-> g''8-. e''8-> g''8-. | % 2
  fis'8-> d''8-. fis'8-> d''8-. fis'8-> d''8-. a'8-> d''8-. | % 3
  b'8-> fis''8-. b'8-> fis''8-. b'8-> fis''8-. dis''8-> fis''8-. | % 4
  g'8-> e''8-. g'8-> e''8-. g'8-> e''8-. b'8-> e''8-. | % 5
  c''8-> g''8-. c''8-> g''8-. c''8-> g''8-. e''8-> g''8-. | % 6
  fis'8-> dis''8-. fis'8-> dis''8-. fis'8-> dis''8-. b'8-> dis''8-. | % 7
  b'8-> g''8-. b'8-> g''8-. b'8-> g''8-. e''8-> g''8-. | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 126 \mark \default r4 c''4-.\mp e''4-. | % 9
  r4 g'8-. b'8-. d''8-. b'8-. | % 10
  r4 a'4-. d''4-. | % 11
  r4 fis'8-. a'8-. d''8-. a'8-. | % 12
  r4 b'4-.\< d''4-. | % 13
  r4 a'8-. c''8-. e''8-. c''8-. | % 14
  r4 c''4-. e''4-. | % 15
  r4 fis'8-.\! b'8-. dis''8-. b'8-. | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 136 \mark \default g'8->\f e''8-. g'8-> e''8-. g'8-> e''8-. b'8-> e''8-. | % 17
  c''8-> g''8-. c''8-> g''8-. c''8-> g''8-. e''8-> g''8-. | % 18
  fis'8-> dis''8-. fis'8-> dis''8-. fis'8-> dis''8-. b'8-> dis''8-. | % 19
  b'8-> g''8-. b'8-> g''8-. b'8-> g''8-. e''8-> g''8-. | % 20
  fis'8->\< d''8-. fis'8-> d''8-. fis'8-> d''8-. a'8-> d''8-. | % 21
  b'8-> g''8-. b'8-> g''8-. b'8-> g''8-. d''8-> g''8-. | % 22
  a'8-> e''8-. a'8-> e''8-. a'8-> e''8-. c''8-> e''8-. | % 23
  b'8->\! fis''8-. b'8-> fis''8-. b'8-> fis''8-. dis''8-> fis''8-. | % 24
  \break
  \mark \default g'8->\ff e''8-. g'8-> e''8-. g'8-> e''8-. b'8-> e''8-. | % 25
  b'8-> g''8-. b'8-> g''8-. b'8-> g''8-. d''8-> g''8-. | % 26
  fis'8-> d''8-. fis'8-> d''8-. fis'8-> d''8-. a'8-> d''8-. | % 27
  c''8-> a''8-. c''8-> a''8-. c''8-> a''8-. e''8-> a''8-. | % 28
  g'8->\> e''8-. g'8-> e''8-. g'8-> e''8-. c''8-> e''8-. | % 29
  a'8-> fis''8-. a'8-> fis''8-. a'8-> fis''8-. d''8-> fis''8-. | % 30
  fis'8->^\markup { \italic "rit." } dis''8-. fis'8-> dis''8-. fis'8-> dis''8-. b'8-> dis''8-. | % 31
  b'8->\!\mp g''8-. b'8-> g''8-. b'8-> g''8-. e''8-> g''8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 73" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 73" opus = "Gentle figures above the ground bass; fit them between the other lines and let each note ring." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Andante" 4 = 62 \mark \default f''2--\p d''2-- | % 1
  f''2-- a''2-- | % 2
  g''2-- d''2-- | % 3
  f''2-- a''2-- | % 4
  g''2-- ees''2-- | % 5
  f''2-- bes''2-- | % 6
  g''2-- ees''2-- | % 7
  f''2-- a''2-- | % 8
  \break
  \mark \default r4 d''4-.\mp r4 f''4-. | % 9
  r4 f''4-. r4 c''4-. | % 10
  r4 d''4-. r4 g''4-. | % 11
  r4 f''4-. r4 d''4-. | % 12
  r4 ees''4-.\< r4 g''4-. | % 13
  r4 f''4-. r4 d''4-. | % 14
  r4 ees''4-. r4 g''4-. | % 15
  r4 f''4-.\! r4 c''4-. | % 16
  \break
  \mark \default f'4--\mf bes'4-- d''4-- f''4-- | % 17
  f''4-- c''4-- a'4-- f'4-- | % 18
  g'4-- bes'4-- d''4-- g''4-- | % 19
  f''4-- d''4-- a'4-- f'4-- | % 20
  g'4--\< bes'4-- ees''4-- g''4-- | % 21
  f''4-- d''4-- bes'4-- f'4-- | % 22
  g'4-- bes'4-- ees''4-- g''4-- | % 23
  f''4--\! c''4-- a'4-- f'4-- | % 24
  \break
  \mark \default f''4-.\f d''2-- bes''4-. | % 25
  f''4-. c''2-- a''4-. | % 26
  g''4-. d''2-- bes''4-. | % 27
  f''4-. d''2-- a''4-. | % 28
  g''4-.\> ees''2-- bes''4-. | % 29
  f''4-. d''2-- bes''4-. | % 30
  f''4-.^\markup { \italic "rit." } c''2-- a''4-. | % 31
  f''4-.\!\mp d''2-- bes''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 74" opus = "Bright, short strokes on the off-beats, with an accent where marked. Keep the tempo exactly with the snare." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \major \tempo "Tempo di marcia" 4 = 112 \mark \default r4 c''4-.\mf r4 e''4-. | % 1
  r4 e''4-. r4 g''4-. | % 2
  r4 a'4-. r4 c''4-. | % 3
  f'4-> a'4-. d''4-. f''4-. | % 4
  r4 b'4-. r4 d''4-. | % 5
  r4 e''4-. r4 g''4-. | % 6
  r4 b'4-. r4 d''4-. | % 7
  g'4-> c''4-. e''4-. g''4-. | % 8
  \break
  \key g \major \mark \default r4 b'4-.\f r4 d''4-. | % 9
  r4 d''4-. r4 fis''4-. | % 10
  r4 c''4-. r4 e''4-. | % 11
  g'4-> c''4-. e''4-. g''4-. | % 12
  r4 b'4-.\< r4 d''4-. | % 13
  r4 e''4-. r4 g''4-. | % 14
  r4 c''4-. r4 e''4-. | % 15
  g'4->\! b'4-. d''4-. g''4-. | % 16
  \break
  \key c \major \tempo "Più mosso" 4 = 120 \mark \default r4 c''4-. r4 e''4-. | % 17
  r4 e''4-. r4 g''4-. | % 18
  r4 b'4-. r4 e''4-. | % 19
  g'4-> b'4-. e''4-. g''4-. | % 20
  r4 a'4-.\< r4 d''4-. | % 21
  r4 d''4-. r4 g''4-. | % 22
  r4 a'4-. r4 d''4-. | % 23
  g'4->\! b'4-. d''4-. g''4-. | % 24
  \break
  \mark \default r4 c''4-.\ff r4 e''4-. | % 25
  r4 e''4-. r4 g''4-. | % 26
  r4 a'4-. r4 c''4-. | % 27
  f'4-> a'4-. d''4-. f''4-. | % 28
  r4 a'4-.\> r4 c''4-. | % 29
  r4 d''4-. r4 f''4-. | % 30
  r4 b'4-.^\markup { \italic "rit." } r4 d''4-. | % 31
  g'4->\!\mp c''4-. e''4-. g''4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 75" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 75" opus = "Play the written figures steadily over the entries; stay quiet enough that the tune is always heard." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \minor \tempo "Moderato" 4 = 88 \mark \default g''2--\mp d''2-- | % 1
  g''2-- g'2-- | % 2
  f''2-- c''2-- | % 3
  fis''2-- a''2-- | % 4
  g''2-- d''2-- | % 5
  g''2-- g'2-- | % 6
  f''2-- c''2-- | % 7
  fis''2-- a''2-- | % 8
  \break
  \mark \default r4 d''4-. r4 g''4-. | % 9
  r4 g''4-. r4 ees''4-. | % 10
  r4 c''4-. r4 f''4-. | % 11
  r4 fis''4-. r4 d''4-. | % 12
  r4 d''4-.\< r4 g''4-. | % 13
  r4 g''4-. r4 ees''4-. | % 14
  r4 c''4-. r4 f''4-. | % 15
  r4 fis''4-.\! r4 d''4-. | % 16
  \break
  \mark \default g'4--\mf bes'4-- d''4-- g''4-- | % 17
  g''4-- ees''4-- c''4-- g'4-- | % 18
  f'4-- a'4-- c''4-- f''4-- | % 19
  fis''4-- d''4-- a'4-- fis'4-- | % 20
  g'4--\< bes'4-- d''4-- g''4-- | % 21
  g''4-- ees''4-- c''4-- g'4-- | % 22
  f'4-- a'4-- c''4-- f''4-- | % 23
  fis''4--\! d''4-- a'4-- fis'4-- | % 24
  \break
  \mark \default g''4-.\f d''2-- bes''4-. | % 25
  g''4-. ees''2-- g'4-. | % 26
  f''4-. c''2-- a''4-. | % 27
  fis''4-. d''2-- a''4-. | % 28
  g''4-.\> d''2-- bes''4-. | % 29
  g''4-. ees''2-- g'4-. | % 30
  fis''4-.^\markup { \italic "rit." } d''2-- a''4-. | % 31
  g''4-.\!\mp d''2-- bes''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 76" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key a \minor \tempo "Moderato waltz" 4 = 116 \mark \default r4 c''4-.\mp e''4-. | % 1
  r4 gis'8-. b'8-. e''8-. b'8-. | % 2
  r4 a'4-. c''4-. | % 3
  r4 a'8-. c''8-. e''8-. c''8-. | % 4
  r4 c''4-. e''4-. | % 5
  r4 gis'8-. b'8-. e''8-. b'8-. | % 6
  r4 b'4-. e''4-. | % 7
  r4 a'8-. c''8-. e''8-. c''8-. | % 8
  \break
  \mark \default r4 b'4-.\mf e''4-. | % 9
  r4 a'8-. c''8-. e''8-. c''8-. | % 10
  r4 a'4-. d''4-. | % 11
  r4 gis'8-. b'8-. e''8-. b'8-. | % 12
  r4 c''4-.\< e''4-. | % 13
  r4 f'8-. a'8-. c''8-. a'8-. | % 14
  r4 a'4-. d''4-. | % 15
  r4 gis'8-.\! b'8-. e''8-. b'8-. | % 16
  \break
  \tempo "Più mosso" 4 = 125 \mark \default r4 c''4-.\f e''4-. | % 17
  r4 g'8-. b'8-. d''8-. b'8-. | % 18
  r4 c''4-. e''4-. | % 19
  r4 f'8-. a'8-. d''8-. a'8-. | % 20
  r4 b'4-.\< e''4-. | % 21
  r4 f'8-. a'8-. c''8-. a'8-. | % 22
  r4 a'4-. d''4-. | % 23
  r4 gis'8-.\! b'8-. e''8-. b'8-. | % 24
  \break
  \mark \default g''4--\mf r4 d''4-- | % 25
  a'4-- r4 a''4-- | % 26
  a''4-- r4 e''4-- | % 27
  b''4-- r4 gis''4-- | % 28
  f''4--\> r4 c''4-- | % 29
  a''4-- r4 f''4-- | % 30
  gis''4--^\markup { \italic "rit." } r4 e''4-- | % 31
  a'4--\!\mp r4 a''4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 77" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 77" opus = "Bright, accented notes that ring above the band; play the written figures exactly in time with the brass." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key ees \major \tempo "Moderato" 2 = 52 \mark \default g''4--\f r4 ees''4-- r4 | % 1
  bes''4-- r4 g''4-- r4 | % 2
  aes''4-- r4 ees''4-- r4 | % 3
  aes'4-- r4 aes''4-- r4 | % 4
  g''4-- r4 ees''4-- r4 | % 5
  bes''4-- r4 f''4-- r4 | % 6
  f''4-- r4 d''4-- r4 | % 7
  bes''4-- r4 g''4-- r4 | % 8
  \break
  \key bes \major \mark \default f''4-.\mp d''2-- bes''4-. | % 9
  g''4-. ees''2-- bes''4-. | % 10
  f''4-. c''2-- a''4-. | % 11
  f''4-. c''2-- a''4-. | % 12
  f''4-.\< d''2-- bes''4-. | % 13
  g''4-. ees''2-- bes''4-. | % 14
  f''4-. d''2-- bes''4-. | % 15
  f''4-.\! d''2-- bes''4-. | % 16
  \break
  \key ees \major \mark \default g'4--\f bes'4-- ees''4-- g''4-- | % 17
  f''4-- d''4-- bes'4-- f'4-- | % 18
  f'4-- bes'4-- d''4-- f''4-- | % 19
  f''4-- d''4-- bes'4-- f'4-- | % 20
  f'4--\< bes'4-- d''4-- f''4-- | % 21
  f''4-- c''4-- aes'4-- f'4-- | % 22
  f'4-- aes'4-- c''4-- f''4-- | % 23
  f''4--\! d''4-- bes'4-- f'4-- | % 24
  \break
  \mark \default r4 bes'4-.\ff r4 ees''4-. | % 25
  r4 ees''4-. r4 g''4-. | % 26
  r4 aes'4-. r4 c''4-. | % 27
  aes'4-> c''4-. ees''4-. aes''4-. | % 28
  r4 c''4-.\> r4 ees''4-. | % 29
  r4 c''4-. r4 f''4-. | % 30
  r4 bes'4-.^\markup { \italic "rit." } r4 d''4-. | % 31
  g'4->\!\mp bes'4-. ees''4-. g''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 78" opus = "Gentle figures above the ground bass; fit them between the other lines and let each note ring." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key aes \major \tempo "Adagio" 4 = 58 \mark \default aes''2--\p ees''4-- | % 1
  f''2-- aes''4-- | % 2
  f''2-- c''4-- | % 3
  g''2-- bes''4-- | % 4
  aes''2-- ees''4-- | % 5
  f''2-- aes''4-- | % 6
  f''2-- des''4-- | % 7
  g''2-- bes''4-- | % 8
  \break
  \mark \default aes'4--\mp c''4-- ees''4-- | % 9
  f''4-- des''4-- aes'4-- | % 10
  f'4-- aes'4-- c''4-- | % 11
  g''4-- ees''4-- bes'4-- | % 12
  aes'4--\< c''4-- ees''4-- | % 13
  f''4-- des''4-- aes'4-- | % 14
  f'4-- bes'4-- des''4-- | % 15
  g''4--\! ees''4-- bes'4-- | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default aes'4--\mf c''4-- ees''4-- | % 17
  f''4-- des''4-- aes'4-- | % 18
  f'4-- aes'4-- c''4-- | % 19
  g''4-- ees''4-- bes'4-- | % 20
  aes'4--\< c''4-- ees''4-- | % 21
  f''4-- des''4-- aes'4-- | % 22
  f'4-- bes'4-- des''4-- | % 23
  g''4--\! ees''4-- bes'4-- | % 24
  \break
  \mark \default aes'4--\f c''4-- ees''4-- | % 25
  f''4-- des''4-- aes'4-- | % 26
  f'4-- aes'4-- c''4-- | % 27
  g''4-- ees''4-- bes'4-- | % 28
  aes'4--\> c''4-- ees''4-- | % 29
  f''4-- des''4-- aes'4-- | % 30
  g'4--^\markup { \italic "rit." } bes'4-- ees''4-- | % 31
  aes''4--\!\mp ees''4-- c''4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 79" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 79" opus = "Play the written figures steadily over the entries; stay quiet enough that the tune is always heard." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \minor \tempo "Allegro" 4 = 90 \mark \default g''2--\mp ees''2-- | % 1
  aes''2-- aes'2-- | % 2
  f''2-- c''2-- | % 3
  g''2-- b''2-- | % 4
  g''2-- ees''2-- | % 5
  aes''2-- aes'2-- | % 6
  f''2-- c''2-- | % 7
  g''2-- b''2-- | % 8
  \break
  \mark \default r4 ees''4-. r4 g''4-. | % 9
  r4 aes''4-. r4 ees''4-. | % 10
  r4 c''4-. r4 f''4-. | % 11
  r4 g''4-. r4 d''4-. | % 12
  r4 ees''4-.\< r4 g''4-. | % 13
  r4 aes''4-. r4 ees''4-. | % 14
  r4 c''4-. r4 f''4-. | % 15
  r4 g''4-.\! r4 d''4-. | % 16
  \break
  \mark \default g'4--\mf c''4-- ees''4-- g''4-- | % 17
  aes''4-- ees''4-- c''4-- aes'4-- | % 18
  f'4-- aes'4-- c''4-- f''4-- | % 19
  g''4-- d''4-- b'4-- g'4-- | % 20
  g'4--\< c''4-- ees''4-- g''4-- | % 21
  aes''4-- ees''4-- c''4-- aes'4-- | % 22
  f'4-- aes'4-- c''4-- f''4-- | % 23
  g''4--\! d''4-- b'4-- g'4-- | % 24
  \break
  \mark \default g''4-.\f ees''2-- g'4-. | % 25
  aes''4-. ees''2-- aes'4-. | % 26
  f''4-. c''2-- aes''4-. | % 27
  g''4-. d''2-- b''4-. | % 28
  g''4-.\> ees''2-- g'4-. | % 29
  f''4-. c''2-- aes''4-. | % 30
  g''4-.^\markup { \italic "rit." } d''2-- b''4-. | % 31
  g''4-.\!\mp ees''2-- g'4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 80" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \minor \tempo "Straight eighths" 4 = 126 \mark \default f'8->\mf d''8-. f'8-> d''8-. f'8-> d''8-. a'8-> d''8-. | % 1
  a'8-> f''8-. a'8-> f''8-. a'8-> f''8-. c''8-> f''8-. | % 2
  g'8-> d''8-. g'8-> d''8-. g'8-> d''8-. bes'8-> d''8-. | % 3
  bes'8-> g''8-. bes'8-> g''8-. bes'8-> g''8-. d''8-> g''8-. | % 4
  f'8-> d''8-. f'8-> d''8-. f'8-> d''8-. a'8-> d''8-. | % 5
  cis''8-> a''8-. cis''8-> a''8-. cis''8-> a''8-. e''8-> a''8-. | % 6
  a'8-> e''8-. a'8-> e''8-. a'8-> e''8-. cis''8-> e''8-. | % 7
  a'8-> f''8-. a'8-> f''8-. a'8-> f''8-. d''8-> f''8-. | % 8
  \break
  \key f \major \mark \default g'8->\mp e''8-. g'8-> e''8-. g'8-> e''8-. c''8-> e''8-. | % 9
  a'8-> f''8-. a'8-> f''8-. a'8-> f''8-. c''8-> f''8-. | % 10
  g'8-> d''8-. g'8-> d''8-. g'8-> d''8-. bes'8-> d''8-. | % 11
  c''8-> g''8-. c''8-> g''8-. c''8-> g''8-. e''8-> g''8-. | % 12
  f'8->\< c''8-. f'8-> c''8-. f'8-> c''8-. a'8-> c''8-. | % 13
  a'8-> f''8-. a'8-> f''8-. a'8-> f''8-. d''8-> f''8-. | % 14
  f'8-> d''8-. f'8-> d''8-. f'8-> d''8-. bes'8-> d''8-. | % 15
  a'8->\! f''8-. a'8-> f''8-. a'8-> f''8-. c''8-> f''8-. | % 16
  \break
  \key d \minor \tempo "Più mosso" 4 = 136 \mark \default f'8->\f d''8-. f'8-> d''8-. f'8-> d''8-. a'8-> d''8-. | % 17
  c''8-> g''8-. c''8-> g''8-. c''8-> g''8-. e''8-> g''8-. | % 18
  f'8-> c''8-. f'8-> c''8-. f'8-> c''8-. a'8-> c''8-. | % 19
  c''8-> g''8-. c''8-> g''8-. c''8-> g''8-. e''8-> g''8-. | % 20
  g'8->\< e''8-. g'8-> e''8-. g'8-> e''8-. c''8-> e''8-. | % 21
  bes'8-> g''8-. bes'8-> g''8-. bes'8-> g''8-. d''8-> g''8-. | % 22
  g'8-> d''8-. g'8-> d''8-. g'8-> d''8-. bes'8-> d''8-. | % 23
  cis''8->\! a''8-. cis''8-> a''8-. cis''8-> a''8-. e''8-> a''8-. | % 24
  \break
  \mark \default g'8->\ff d''8-. g'8-> d''8-. g'8-> d''8-. bes'8-> d''8-. | % 25
  bes'8-> g''8-. bes'8-> g''8-. bes'8-> g''8-. d''8-> g''8-. | % 26
  f'8-> d''8-. f'8-> d''8-. f'8-> d''8-. a'8-> d''8-. | % 27
  cis''8-> a''8-. cis''8-> a''8-. cis''8-> a''8-. e''8-> a''8-. | % 28
  f'8->\> d''8-. f'8-> d''8-. f'8-> d''8-. bes'8-> d''8-. | % 29
  bes'8-> g''8-. bes'8-> g''8-. bes'8-> g''8-. d''8-> g''8-. | % 30
  a'8->^\markup { \italic "rit." } e''8-. a'8-> e''8-. a'8-> e''8-. cis''8-> e''8-. | % 31
  a'8->\!\mp f''8-. a'8-> f''8-. a'8-> f''8-. d''8-> f''8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 81" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 81" opus = "Bright, short strokes on the off-beats, with an accent where marked. Keep the tempo exactly with the snare." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key c \minor \tempo "March" 4 = 108 \mark \default r4 c''4-.\mf r4 ees''4-. | % 1
  r4 ees''4-. r4 g''4-. | % 2
  r4 aes'4-. r4 c''4-. | % 3
  f'4-> bes'4-. d''4-. f''4-. | % 4
  r4 bes'4-. r4 ees''4-. | % 5
  r4 ees''4-. r4 g''4-. | % 6
  r4 b'4-. r4 d''4-. | % 7
  g'4-> c''4-. ees''4-. g''4-. | % 8
  \break
  \key ees \major \mark \default r4 bes'4-.\f r4 ees''4-. | % 9
  r4 ees''4-. r4 g''4-. | % 10
  r4 bes'4-. r4 d''4-. | % 11
  f'4-> aes'4-. c''4-. f''4-. | % 12
  r4 bes'4-.\< r4 d''4-. | % 13
  r4 ees''4-. r4 aes''4-. | % 14
  r4 c''4-. r4 ees''4-. | % 15
  g'4->\! bes'4-. ees''4-. g''4-. | % 16
  \break
  \key c \minor \mark \default r4 bes'4-. r4 ees''4-. | % 17
  r4 ees''4-. r4 g''4-. | % 18
  r4 b'4-. r4 d''4-. | % 19
  g'4-> c''4-. ees''4-. g''4-. | % 20
  r4 c''4-.\< r4 ees''4-. | % 21
  r4 c''4-. r4 f''4-. | % 22
  r4 aes'4-. r4 c''4-. | % 23
  g'4->\! b'4-. d''4-. g''4-. | % 24
  \break
  \mark \default r4 c''4-.\ff r4 ees''4-. | % 25
  r4 ees''4-. r4 g''4-. | % 26
  r4 bes'4-. r4 d''4-. | % 27
  aes'4-> c''4-. ees''4-. aes''4-. | % 28
  r4 aes'4-.\> r4 c''4-. | % 29
  r4 d''4-. r4 f''4-. | % 30
  r4 b'4-.^\markup { \italic "rit." } r4 d''4-. | % 31
  g'4->\!\mp c''4-. ees''4-. g''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 82" opus = "Play the sparkle on the off-beats, short and bright, exactly between the beats." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \minor \tempo "Allegro moderato" 4 = 100 \mark \default f''4-.\mf d''2-- a''4-. | % 1
  a''4-. e''2-- a'4-. | % 2
  f''4-. d''2-- bes''4-. | % 3
  g''4-. d''2-- bes''4-. | % 4
  f''4-. d''2-- a''4-. | % 5
  a''4-. e''2-- a'4-. | % 6
  a''4-. e''2-- a'4-. | % 7
  f''4-. d''2-- a''4-. | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 100 \mark \default r4 cis''4-.\mp e''4-. | % 9
  r4 f'8-. a'8-. d''8-. a'8-. | % 10
  r4 bes'4-. d''4-. | % 11
  r4 a'8-. cis''8-. e''8-. cis''8-. | % 12
  r4 a'4-.\< d''4-. | % 13
  r4 f'8-. bes'8-. d''8-. bes'8-. | % 14
  r4 bes'4-. d''4-. | % 15
  r4 a'8-.\! cis''8-. e''8-. cis''8-. | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 108 \mark \default f''4-.\mf d''2-- a''4-. | % 17
  g''4-. e''2-- g'4-. | % 18
  f''4-. c''2-- a''4-. | % 19
  g''4-. e''2-- g'4-. | % 20
  f''4-.\< d''2-- a''4-. | % 21
  f''4-. d''2-- bes''4-. | % 22
  g''4-. d''2-- bes''4-. | % 23
  a''4-.\! e''2-- a'4-. | % 24
  \break
  \mark \default f'4--\f a'4-- d''4-- f''4-- | % 25
  f''4-- d''4-- a'4-- f'4-- | % 26
  g'4-- bes'4-- d''4-- g''4-- | % 27
  g''4-- d''4-- bes'4-- g'4-- | % 28
  f'4--\> bes'4-- d''4-- f''4-- | % 29
  g''4-- d''4-- bes'4-- g'4-- | % 30
  a'4--^\markup { \italic "rit." } cis''4-- e''4-- a''4-- | % 31
  f''4--\!\mp d''4-- a'4-- f'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 83" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 83" opus = "Gentle figures above the ground bass; fit them between the other lines and let each note ring." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key f \major \tempo "Moderato" 4 = 60 \mark \default f''2--\p c''4-- | % 1
  f''2-- bes''4-- | % 2
  f''2-- d''4-- | % 3
  g''2-- g'4-- | % 4
  f''2-- c''4-- | % 5
  f''2-- bes''4-- | % 6
  g''2-- d''4-- | % 7
  g''2-- g'4-- | % 8
  \break
  \mark \default f'4--\mp a'4-- c''4-- | % 9
  f''4-- d''4-- bes'4-- | % 10
  f'4-- a'4-- d''4-- | % 11
  g''4-- e''4-- c''4-- | % 12
  f'4--\< a'4-- c''4-- | % 13
  f''4-- d''4-- bes'4-- | % 14
  g'4-- bes'4-- d''4-- | % 15
  g''4--\! e''4-- c''4-- | % 16
  \break
  \mark \default f'4--\mf a'4-- c''4-- | % 17
  f''4-- d''4-- bes'4-- | % 18
  f'4-- a'4-- d''4-- | % 19
  g''4-- e''4-- c''4-- | % 20
  f'4--\< a'4-- c''4-- | % 21
  f''4-- d''4-- bes'4-- | % 22
  g'4-- bes'4-- d''4-- | % 23
  g''4--\! e''4-- c''4-- | % 24
  \break
  \mark \default f'4--\f a'4-- c''4-- | % 25
  f''4-- d''4-- bes'4-- | % 26
  f'4-- a'4-- d''4-- | % 27
  g''4-- e''4-- c''4-- | % 28
  f'4--\> a'4-- c''4-- | % 29
  f''4-- d''4-- bes'4-- | % 30
  g'4--^\markup { \italic "rit." } c''4-- e''4-- | % 31
  f''4--\!\mp c''4-- a'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 84" opus = "Bright, accented notes that ring above the band; play the written figures exactly in time with the brass." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key d \major \tempo "Maestoso" 2 = 52 \mark \default fis''4--\f r4 d''4-- r4 | % 1
  a''4-- r4 fis''4-- r4 | % 2
  fis''4-- r4 d''4-- r4 | % 3
  a'4-- r4 a''4-- r4 | % 4
  fis''4-- r4 d''4-- r4 | % 5
  a''4-- r4 fis''4-- r4 | % 6
  a''4-- r4 e''4-- r4 | % 7
  a''4-- r4 fis''4-- r4 | % 8
  \break
  \key a \major \mark \default a''4-.\mp e''2-- a'4-. | % 9
  fis''4-. cis''2-- a''4-. | % 10
  fis''4-. d''2-- b''4-. | % 11
  gis''4-. e''2-- b''4-. | % 12
  a''4-.\< e''2-- a'4-. | % 13
  fis''4-. d''2-- a''4-. | % 14
  fis''4-. d''2-- a''4-. | % 15
  a''4-.\! e''2-- a'4-. | % 16
  \break
  \key d \major \tempo "Più mosso" 2 = 56 \mark \default fis'4--\f a'4-- d''4-- fis''4-- | % 17
  fis''4-- d''4-- a'4-- fis'4-- | % 18
  fis'4-- a'4-- d''4-- fis''4-- | % 19
  a''4-- e''4-- cis''4-- a'4-- | % 20
  a'4--\< cis''4-- e''4-- a''4-- | % 21
  a''4-- e''4-- cis''4-- a'4-- | % 22
  fis'4-- b'4-- d''4-- fis''4-- | % 23
  a''4--\! e''4-- cis''4-- a'4-- | % 24
  \break
  \mark \default r4 b'4-.\ff r4 e''4-. | % 25
  r4 e''4-. r4 g''4-. | % 26
  r4 b'4-. r4 d''4-. | % 27
  fis'4-> a'4-. cis''4-. fis''4-. | % 28
  r4 b'4-.\> r4 d''4-. | % 29
  r4 e''4-. r4 g''4-. | % 30
  r4 cis''4-.^\markup { \italic "rit." } r4 e''4-. | % 31
  fis'4->\!\mp a'4-. d''4-. fis''4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 85" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 85" opus = "Play the written figures steadily over the entries; stay quiet enough that the tune is always heard." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key e \minor \tempo "Allegro" 4 = 92 \mark \default g''2--\mp e''2-- | % 1
  fis''2-- a''2-- | % 2
  g''2-- e''2-- | % 3
  fis''2-- b''2-- | % 4
  g''2-- e''2-- | % 5
  fis''2-- a''2-- | % 6
  g''2-- e''2-- | % 7
  fis''2-- b''2-- | % 8
  \break
  \mark \default r4 e''4-. r4 g''4-. | % 9
  r4 fis''4-. r4 d''4-. | % 10
  r4 e''4-. r4 g''4-. | % 11
  r4 fis''4-. r4 dis''4-. | % 12
  r4 e''4-.\< r4 g''4-. | % 13
  r4 fis''4-. r4 d''4-. | % 14
  r4 e''4-. r4 g''4-. | % 15
  r4 fis''4-.\! r4 dis''4-. | % 16
  \break
  \mark \default g'4--\mf b'4-- e''4-- g''4-- | % 17
  fis''4-- d''4-- a'4-- fis'4-- | % 18
  g'4-- c''4-- e''4-- g''4-- | % 19
  fis''4-- dis''4-- b'4-- fis'4-- | % 20
  g'4--\< b'4-- e''4-- g''4-- | % 21
  fis''4-- d''4-- a'4-- fis'4-- | % 22
  g'4-- c''4-- e''4-- g''4-- | % 23
  fis''4--\! dis''4-- b'4-- fis'4-- | % 24
  \break
  \mark \default g''4-.\f e''2-- b''4-. | % 25
  fis''4-. d''2-- a''4-. | % 26
  g''4-. e''2-- c'''4-. | % 27
  fis''4-. dis''2-- b''4-. | % 28
  g''4-.\> e''2-- b''4-. | % 29
  a''4-. e''2-- c'''4-. | % 30
  fis''4-.^\markup { \italic "rit." } dis''2-- b''4-. | % 31
  g''4-.\!\mp e''2-- b''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 86" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Rhumba" 4 = 114 \mark \default r8 bes'8-.\mf r8 d''8-. r8 bes'8-. r8 f''8-. | % 1
  r8 d''8-. r8 bes'8-. r4 f''8-. d''8-. | % 2
  r8 a'8-. r8 c''8-. r8 a'8-. r8 f''8-. | % 3
  r8 c''8-. r8 a'8-. r4 f''8-. c''8-. | % 4
  r8 bes'8-. r8 d''8-. r8 bes'8-. r8 f''8-. | % 5
  r8 d''8-. r8 bes'8-. r4 f''8-. d''8-. | % 6
  r8 a'8-. r8 c''8-. r8 a'8-. r8 f''8-. | % 7
  r8 d''8-. r8 bes'8-. r4 f''8-. d''8-. | % 8
  \break
  \mark \default r8 bes'8-.\mp r8 d''8-. r8 bes'8-. r8 f''8-. | % 9
  r8 d''8-. r8 a'8-. r4 f''8-. d''8-. | % 10
  r8 bes'8-. r8 ees''8-. r8 bes'8-. r8 g''8-. | % 11
  r8 ees''8-. r8 c''8-. r4 g''8-. ees''8-. | % 12
  r8 a'8-.\< r8 c''8-. r8 a'8-. r8 f''8-. | % 13
  r8 d''8-. r8 bes'8-. r4 g''8-. d''8-. | % 14
  r8 c''8-. r8 ees''8-. r8 c''8-. r8 g''8-. | % 15
  r8 c''8-.\! r8 a'8-. r4 f''8-. c''8-. | % 16
  \break
  \tempo "Più mosso" 4 = 123 \mark \default r8 bes'8-.\mf r8 d''8-. r8 bes'8-. r8 f''8-. | % 17
  r8 d''8-. r8 bes'8-. r4 f''8-. d''8-. | % 18
  r8 a'8-. r8 c''8-. r8 a'8-. r8 f''8-. | % 19
  r8 c''8-. r8 a'8-. r4 f''8-. c''8-. | % 20
  r8 bes'8-.\< r8 d''8-. r8 bes'8-. r8 f''8-. | % 21
  r8 d''8-. r8 bes'8-. r4 g''8-. d''8-. | % 22
  r8 c''8-. r8 ees''8-. r8 c''8-. r8 g''8-. | % 23
  r8 c''8-.\! r8 a'8-. r4 f''8-. c''8-. | % 24
  \break
  \mark \default r8 bes'8-.\f r8 ees''8-. r8 bes'8-. r8 g''8-. | % 25
  r8 ees''8-. r8 c''8-. r4 g''8-. ees''8-. | % 26
  r8 a'8-. r8 c''8-. r8 a'8-. r8 f''8-. | % 27
  r8 d''8-. r8 bes'8-. r4 f''8-. d''8-. | % 28
  r8 bes'8-.\> r8 ees''8-. r8 bes'8-. r8 g''8-. | % 29
  r8 ees''8-. r8 c''8-. r4 g''8-. ees''8-. | % 30
  r8 a'8-.^\markup { \italic "rit." } r8 c''8-. r8 a'8-. r8 f''8-. | % 31
  r8 d''8-.\!\mp r8 bes'8-. r4 f''8-. d''8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 87" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 87" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \major \tempo "Driving rock" 4 = 112 \mark \default g'8->\mf e''8-. g'8-> e''8-. g'8-> e''8-. c''8-> e''8-. | % 1
  a'8-> f''8-. a'8-> f''8-. a'8-> f''8-. c''8-> f''8-. | % 2
  f'8-> d''8-. f'8-> d''8-. f'8-> d''8-. a'8-> d''8-. | % 3
  b'8-> g''8-. b'8-> g''8-. b'8-> g''8-. d''8-> g''8-. | % 4
  g'8-> e''8-. g'8-> e''8-. g'8-> e''8-. c''8-> e''8-. | % 5
  a'8-> f''8-. a'8-> f''8-. a'8-> f''8-. d''8-> f''8-. | % 6
  g'8-> d''8-. g'8-> d''8-. g'8-> d''8-. b'8-> d''8-. | % 7
  c''8-> g''8-. c''8-> g''8-. c''8-> g''8-. e''8-> g''8-. | % 8
  \break
  \key g \major \mark \default fis'8->\mp d''8-. fis'8-> d''8-. fis'8-> d''8-. a'8-> d''8-. | % 9
  c''8-> g''8-. c''8-> g''8-. c''8-> g''8-. e''8-> g''8-. | % 10
  g'8-> e''8-. g'8-> e''8-. g'8-> e''8-. c''8-> e''8-. | % 11
  b'8-> g''8-. b'8-> g''8-. b'8-> g''8-. d''8-> g''8-. | % 12
  g'8->\< d''8-. g'8-> d''8-. g'8-> d''8-. b'8-> d''8-. | % 13
  c''8-> g''8-. c''8-> g''8-. c''8-> g''8-. e''8-> g''8-. | % 14
  g'8-> e''8-. g'8-> e''8-. g'8-> e''8-. c''8-> e''8-. | % 15
  b'8->\! g''8-. b'8-> g''8-. b'8-> g''8-. d''8-> g''8-. | % 16
  \break
  \key c \major \mark \default g'8->\f e''8-. g'8-> e''8-. g'8-> e''8-. c''8-> e''8-. | % 17
  a'8-> f''8-. a'8-> f''8-. a'8-> f''8-. c''8-> f''8-. | % 18
  g'8-> e''8-. g'8-> e''8-. g'8-> e''8-. b'8-> e''8-. | % 19
  c''8-> a''8-. c''8-> a''8-. c''8-> a''8-. e''8-> a''8-. | % 20
  f'8->\< c''8-. f'8-> c''8-. f'8-> c''8-. a'8-> c''8-. | % 21
  b'8-> g''8-. b'8-> g''8-. b'8-> g''8-. d''8-> g''8-. | % 22
  f'8-> d''8-. f'8-> d''8-. f'8-> d''8-. a'8-> d''8-. | % 23
  b'8->\! g''8-. b'8-> g''8-. b'8-> g''8-. d''8-> g''8-. | % 24
  \break
  \mark \default g'8->\ff d''8-. g'8-> d''8-. g'8-> d''8-. b'8-> d''8-. | % 25
  c''8-> g''8-. c''8-> g''8-. c''8-> g''8-. e''8-> g''8-. | % 26
  f'8-> c''8-. f'8-> c''8-. f'8-> c''8-. a'8-> c''8-. | % 27
  a'8-> f''8-. a'8-> f''8-. a'8-> f''8-. d''8-> f''8-. | % 28
  f'8->\> c''8-. f'8-> c''8-. f'8-> c''8-. a'8-> c''8-. | % 29
  a'8-> f''8-. a'8-> f''8-. a'8-> f''8-. d''8-> f''8-. | % 30
  g'8->^\markup { \italic "rit." } d''8-. g'8-> d''8-. g'8-> d''8-. b'8-> d''8-. | % 31
  c''8->\!\mp g''8-. c''8-> g''8-. c''8-> g''8-. e''8-> g''8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 88" opus = "Gentle figures above the ground bass; fit them between the other lines and let each note ring." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \minor \tempo "Andante" 4 = 66 \mark \default g''2--\p d''2-- | % 1
  g''2-- c'''2-- | % 2
  f''2-- c''2-- | % 3
  f''2-- bes''2-- | % 4
  g''2-- ees''2-- | % 5
  g''2-- c'''2-- | % 6
  fis''2-- d''2-- | % 7
  fis''2-- a''2-- | % 8
  \break
  \mark \default r4 d''4-.\mp r4 g''4-. | % 9
  r4 g''4-. r4 ees''4-. | % 10
  r4 c''4-. r4 f''4-. | % 11
  r4 f''4-. r4 d''4-. | % 12
  r4 ees''4-.\< r4 g''4-. | % 13
  r4 g''4-. r4 ees''4-. | % 14
  r4 d''4-. r4 fis''4-. | % 15
  r4 fis''4-.\! r4 d''4-. | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default g'4--\mf bes'4-- d''4-- g''4-- | % 17
  g''4-- ees''4-- c''4-- g'4-- | % 18
  f'4-- a'4-- c''4-- f''4-- | % 19
  f''4-- d''4-- bes'4-- f'4-- | % 20
  g'4--\< bes'4-- ees''4-- g''4-- | % 21
  g''4-- ees''4-- c''4-- g'4-- | % 22
  fis'4-- a'4-- d''4-- fis''4-- | % 23
  fis''4--\! d''4-- a'4-- fis'4-- | % 24
  \break
  \mark \default g''4-.\f d''2-- bes''4-. | % 25
  g''4-. ees''2-- c'''4-. | % 26
  f''4-. c''2-- a''4-. | % 27
  f''4-. d''2-- bes''4-. | % 28
  g''4-.\> ees''2-- bes''4-. | % 29
  g''4-. ees''2-- c'''4-. | % 30
  fis''4-.^\markup { \italic "rit." } d''2-- a''4-. | % 31
  g''4-.\!\mp d''2-- bes''4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 89" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 89" opus = "Play the written figures steadily over the entries; stay quiet enough that the tune is always heard." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key b \minor \tempo "Allegretto" 4 = 86 \mark \default fis''2--\mp d''2-- | % 1
  g''2-- b''2-- | % 2
  g''2-- e''2-- | % 3
  fis''2-- ais''2-- | % 4
  fis''2-- d''2-- | % 5
  g''2-- b''2-- | % 6
  g''2-- e''2-- | % 7
  fis''2-- ais''2-- | % 8
  \break
  \mark \default r4 d''4-. r4 fis''4-. | % 9
  r4 g''4-. r4 d''4-. | % 10
  r4 e''4-. r4 g''4-. | % 11
  r4 fis''4-. r4 cis''4-. | % 12
  r4 d''4-.\< r4 fis''4-. | % 13
  r4 g''4-. r4 d''4-. | % 14
  r4 e''4-. r4 g''4-. | % 15
  r4 fis''4-.\! r4 cis''4-. | % 16
  \break
  \mark \default fis'4--\mf b'4-- d''4-- fis''4-- | % 17
  g''4-- d''4-- b'4-- g'4-- | % 18
  g'4-- b'4-- e''4-- g''4-- | % 19
  fis''4-- cis''4-- ais'4-- fis'4-- | % 20
  fis'4--\< b'4-- d''4-- fis''4-- | % 21
  g''4-- d''4-- b'4-- g'4-- | % 22
  g'4-- b'4-- e''4-- g''4-- | % 23
  fis''4--\! cis''4-- ais'4-- fis'4-- | % 24
  \break
  \mark \default fis''4-.\f d''2-- b''4-. | % 25
  g''4-. d''2-- b''4-. | % 26
  g''4-. e''2-- b''4-. | % 27
  fis''4-. cis''2-- ais''4-. | % 28
  fis''4-.\> d''2-- b''4-. | % 29
  g''4-. e''2-- b''4-. | % 30
  fis''4-.^\markup { \italic "rit." } cis''2-- ais''4-. | % 31
  fis''4-.\!\mp d''2-- b''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 90" opus = "Play the sparkle on the off-beats, short and bright, exactly between the beats." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Allegretto" 4 = 106 \mark \default g''4-.\mf ees''2-- bes''4-. | % 1
  aes''4-. ees''2-- c'''4-. | % 2
  f''4-. c''2-- aes''4-. | % 3
  f''4-. d''2-- bes''4-. | % 4
  g''4-. ees''2-- bes''4-. | % 5
  f''4-. c''2-- aes''4-. | % 6
  f''4-. d''2-- bes''4-. | % 7
  g''4-. ees''2-- bes''4-. | % 8
  \break
  \key bes \major \mark \default r4 c''4-.\mp r4 f''4-. | % 9
  r4 g''4-. r4 ees''4-. | % 10
  r4 ees''4-. r4 g''4-. | % 11
  r4 f''4-. r4 d''4-. | % 12
  r4 d''4-.\< r4 f''4-. | % 13
  r4 g''4-. r4 ees''4-. | % 14
  r4 ees''4-. r4 g''4-. | % 15
  r4 f''4-.\! r4 d''4-. | % 16
  \break
  \key ees \major \tempo "Più mosso" 4 = 114 \mark \default g''4-.\mf ees''2-- bes''4-. | % 17
  aes''4-. ees''2-- c'''4-. | % 18
  g''4-. d''2-- bes''4-. | % 19
  g''4-. ees''2-- c'''4-. | % 20
  aes''4-.\< ees''2-- c'''4-. | % 21
  f''4-. d''2-- bes''4-. | % 22
  f''4-. c''2-- aes''4-. | % 23
  f''4-.\! d''2-- bes''4-. | % 24
  \break
  \mark \default f'4--\f bes'4-- d''4-- f''4-- | % 25
  g''4-- ees''4-- bes'4-- g'4-- | % 26
  aes'4-- c''4-- ees''4-- aes''4-- | % 27
  f''4-- c''4-- aes'4-- f'4-- | % 28
  aes'4--\> c''4-- ees''4-- aes''4-- | % 29
  f''4-- c''4-- aes'4-- f'4-- | % 30
  f'4--^\markup { \italic "rit." } bes'4-- d''4-- f''4-- | % 31
  g''4--\!\mp ees''4-- bes'4-- g'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 91" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 91" opus = "Bright, short strokes on the off-beats, with an accent where marked. Keep the tempo exactly with the snare." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key e \minor \tempo "Alla marcia" 4 = 106 \mark \default r8 b'8-.\mf r8 e''8-. | % 1
  r8 e''8-. r8 g''8-. | % 2
  r8 c''8-. r8 e''8-. | % 3
  a'8-> c''8-. e''8-. a''8-. | % 4
  r8 b'8-. r8 dis''8-. | % 5
  r8 e''8-. r8 g''8-. | % 6
  r8 b'8-. r8 dis''8-. | % 7
  g'8-> b'8-. e''8-. g''8-. | % 8
  \break
  \key g \major \mark \default r8 a'8-.\f r8 d''8-. | % 9
  r8 d''8-. r8 g''8-. | % 10
  r8 c''8-. r8 e''8-. | % 11
  g'8-> c''8-. e''8-. g''8-. | % 12
  r8 b'8-.\< r8 d''8-. | % 13
  r8 e''8-. r8 g''8-. | % 14
  r8 b'8-. r8 d''8-. | % 15
  g'8->\! b'8-. d''8-. g''8-. | % 16
  \break
  \key e \minor \mark \default r8 b'8-. r8 e''8-. | % 17
  r8 d''8-. r8 g''8-. | % 18
  r8 a'8-. r8 d''8-. | % 19
  g'8-> b'8-. d''8-. g''8-. | % 20
  r8 c''8-.\< r8 e''8-. | % 21
  r8 e''8-. r8 g''8-. | % 22
  r8 c''8-. r8 e''8-. | % 23
  fis'8->\! b'8-. dis''8-. fis''8-. | % 24
  \break
  \mark \default r8 c''8-.\ff r8 e''8-. | % 25
  r8 e''8-. r8 a''8-. | % 26
  r8 b'8-. r8 dis''8-. | % 27
  g'8-> b'8-. e''8-. g''8-. | % 28
  r8 c''8-.\> r8 e''8-. | % 29
  r8 e''8-. r8 a''8-. | % 30
  r8 b'8-.^\markup { \italic "rit." } r8 dis''8-. | % 31
  g'8->\!\mp b'8-. e''8-. g''8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 92" opus = "Play the sparkle on the off-beats, short and bright, exactly between the beats." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \minor \tempo "Vivace" 4 = 110 \mark \default a''4-.\mf e''2-- c'''4-. | % 1
  gis''4-. e''2-- b''4-. | % 2
  f''4-. c''2-- a''4-. | % 3
  f''4-. d''2-- a''4-. | % 4
  a''4-. e''2-- c'''4-. | % 5
  gis''4-. e''2-- b''4-. | % 6
  gis''4-. e''2-- b''4-. | % 7
  a''4-. e''2-- c'''4-. | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 110 \mark \default r4 b'4-.\mp e''4-. | % 9
  r4 a'8-. c''8-. e''8-. c''8-. | % 10
  r4 a'4-. d''4-. | % 11
  r4 g'8-. b'8-. d''8-. b'8-. | % 12
  r4 c''4-.\< e''4-. | % 13
  r4 f'8-. a'8-. c''8-. a'8-. | % 14
  r4 a'4-. d''4-. | % 15
  r4 gis'8-.\! b'8-. e''8-. b'8-. | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 118 \mark \default a''4-.\mf e''2-- c'''4-. | % 17
  g''4-. e''2-- c'''4-. | % 18
  g''4-. d''2-- b''4-. | % 19
  gis''4-. e''2-- b''4-. | % 20
  a''4-.\< e''2-- c'''4-. | % 21
  f''4-. c''2-- a''4-. | % 22
  f''4-. d''2-- a''4-. | % 23
  gis''4-.\! e''2-- b''4-. | % 24
  \break
  \mark \default f'4--\f a'4-- d''4-- f''4-- | % 25
  f''4-- d''4-- a'4-- f'4-- | % 26
  a'4-- c''4-- e''4-- a''4-- | % 27
  gis''4-- e''4-- b'4-- gis'4-- | % 28
  f'4--\> a'4-- c''4-- f''4-- | % 29
  f''4-- d''4-- a'4-- f'4-- | % 30
  gis'4--^\markup { \italic "rit." } b'4-- e''4-- gis''4-- | % 31
  a''4--\!\mp e''4-- c''4-- a'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 93" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 93" opus = "Gentle figures above the ground bass; fit them between the other lines and let each note ring." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Adagio" 4 = 62 \mark \default f''2--\p c''2-- | % 1
  f''2-- bes''2-- | % 2
  f''2-- d''2-- | % 3
  g''2-- c'''2-- | % 4
  f''2-- c''2-- | % 5
  f''2-- bes''2-- | % 6
  g''2-- d''2-- | % 7
  g''2-- c'''2-- | % 8
  \break
  \mark \default r4 c''4-.\mp r4 f''4-. | % 9
  r4 f''4-. r4 d''4-. | % 10
  r4 d''4-. r4 f''4-. | % 11
  r4 g''4-. r4 e''4-. | % 12
  r4 c''4-.\< r4 f''4-. | % 13
  r4 f''4-. r4 d''4-. | % 14
  r4 d''4-. r4 g''4-. | % 15
  r4 g''4-.\! r4 e''4-. | % 16
  \break
  \mark \default f'4--\mf a'4-- c''4-- f''4-- | % 17
  f''4-- d''4-- bes'4-- f'4-- | % 18
  f'4-- a'4-- d''4-- f''4-- | % 19
  g''4-- e''4-- c''4-- g'4-- | % 20
  f'4--\< a'4-- c''4-- f''4-- | % 21
  f''4-- d''4-- bes'4-- f'4-- | % 22
  g'4-- bes'4-- d''4-- g''4-- | % 23
  g''4--\! e''4-- c''4-- g'4-- | % 24
  \break
  \mark \default f''4-.\f c''2-- a''4-. | % 25
  f''4-. d''2-- bes''4-. | % 26
  f''4-. d''2-- a''4-. | % 27
  g''4-. e''2-- c'''4-. | % 28
  f''4-.\> c''2-- a''4-. | % 29
  f''4-. d''2-- bes''4-. | % 30
  g''4-.^\markup { \italic "rit." } e''2-- c'''4-. | % 31
  f''4-.\!\mp c''2-- a''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 94" opus = "Bright, accented notes that ring above the band; play the written figures exactly in time with the brass." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \major \tempo "Allegro maestoso" 2 = 50 \mark \default fis''4--\f r4 d''4-- r4 | % 1
  a''4-- r4 fis''4-- r4 | % 2
  fis''4-- r4 d''4-- r4 | % 3
  b''4-- r4 g''4-- r4 | % 4
  fis''4-- r4 d''4-- r4 | % 5
  a'4-- r4 a''4-- r4 | % 6
  a''4-- r4 e''4-- r4 | % 7
  a''4-- r4 fis''4-- r4 | % 8
  \break
  \key a \major \mark \default gis''4-.\mp e''2-- b''4-. | % 9
  a''4-. e''2-- a'4-. | % 10
  fis''4-. d''2-- a''4-. | % 11
  fis''4-. d''2-- b''4-. | % 12
  gis''4-.\< e''2-- b''4-. | % 13
  fis''4-. cis''2-- a''4-. | % 14
  fis''4-. d''2-- a''4-. | % 15
  a''4-.\! e''2-- a'4-. | % 16
  \break
  \key d \major \tempo "Più mosso" 2 = 54 \mark \default fis'4--\f a'4-- d''4-- fis''4-- | % 17
  a''4-- e''4-- cis''4-- a'4-- | % 18
  a'4-- cis''4-- e''4-- a''4-- | % 19
  a''4-- e''4-- cis''4-- a'4-- | % 20
  fis'4--\< a'4-- d''4-- fis''4-- | % 21
  fis''4-- d''4-- b'4-- fis'4-- | % 22
  g'4-- b'4-- e''4-- g''4-- | % 23
  a''4--\! e''4-- cis''4-- a'4-- | % 24
  \break
  \mark \default r4 b'4-.\ff r4 d''4-. | % 25
  r4 d''4-. r4 g''4-. | % 26
  r4 a'4-. r4 d''4-. | % 27
  fis'4-> a'4-. cis''4-. fis''4-. | % 28
  r4 b'4-.\> r4 d''4-. | % 29
  r4 e''4-. r4 g''4-. | % 30
  r4 cis''4-.^\markup { \italic "rit." } r4 e''4-. | % 31
  fis'4->\!\mp a'4-. d''4-. fis''4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 95" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 95" opus = "Play the written figures steadily over the entries; stay quiet enough that the tune is always heard." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key e \minor \tempo "Allegretto" 4 = 84 \mark \default g''2--\mp e''2-- | % 1
  g''2-- c'''2-- | % 2
  a''2-- e''2-- | % 3
  fis''2-- b''2-- | % 4
  g''2-- e''2-- | % 5
  g''2-- c'''2-- | % 6
  a''2-- e''2-- | % 7
  fis''2-- b''2-- | % 8
  \break
  \mark \default r4 e''4-. r4 g''4-. | % 9
  r4 g''4-. r4 e''4-. | % 10
  r4 e''4-. r4 a''4-. | % 11
  r4 fis''4-. r4 dis''4-. | % 12
  r4 e''4-.\< r4 g''4-. | % 13
  r4 g''4-. r4 e''4-. | % 14
  r4 e''4-. r4 a''4-. | % 15
  r4 fis''4-.\! r4 dis''4-. | % 16
  \break
  \mark \default g'4--\mf b'4-- e''4-- g''4-- | % 17
  g''4-- e''4-- c''4-- g'4-- | % 18
  a'4-- c''4-- e''4-- a''4-- | % 19
  fis''4-- dis''4-- b'4-- fis'4-- | % 20
  g'4--\< b'4-- e''4-- g''4-- | % 21
  g''4-- e''4-- c''4-- g'4-- | % 22
  a'4-- c''4-- e''4-- a''4-- | % 23
  fis''4--\! dis''4-- b'4-- fis'4-- | % 24
  \break
  \mark \default g''4-.\f e''2-- b''4-. | % 25
  g''4-. e''2-- c'''4-. | % 26
  a''4-. e''2-- c'''4-. | % 27
  fis''4-. dis''2-- b''4-. | % 28
  g''4-.\> e''2-- b''4-. | % 29
  a''4-. e''2-- c'''4-. | % 30
  fis''4-.^\markup { \italic "rit." } dis''2-- b''4-. | % 31
  g''4-.\!\mp e''2-- b''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 96" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key a \minor \tempo "Andante" 4 = 70 \mark \default a''2--\p e''2-- | % 1
  f''2-- a''2-- | % 2
  a''2-- e''2-- | % 3
  a''2-- c'''2-- | % 4
  f''2-- d''2-- | % 5
  a''2-- c'''2-- | % 6
  gis''2-- e''2-- | % 7
  a''2-- c'''2-- | % 8
  \break
  \mark \default r4 c''4-.\mp r4 f''4-. | % 9
  r4 f''4-. r4 d''4-. | % 10
  r4 d''4-. r4 g''4-. | % 11
  r4 g''4-. r4 e''4-. | % 12
  r4 d''4-.\< r4 f''4-. | % 13
  r4 gis''4-. r4 e''4-. | % 14
  r4 e''4-. r4 a''4-. | % 15
  r4 gis''4-.\! r4 e''4-. | % 16
  \break
  \tempo "Più mosso" 4 = 75 \mark \default a'4--\f c''4-- e''4-- a''4-- | % 17
  f''4-- c''4-- a'4-- f'4-- | % 18
  a'4-- c''4-- e''4-- a''4-- | % 19
  a''4-- e''4-- c''4-- a'4-- | % 20
  f'4--\< a'4-- d''4-- f''4-- | % 21
  f''4-- d''4-- a'4-- f'4-- | % 22
  f'4-- a'4-- d''4-- f''4-- | % 23
  gis''4--\! e''4-- b'4-- gis'4-- | % 24
  \break
  \mark \default gis''4--\mf r4 e''4-- r4 | % 25
  b''4-- r4 gis''4-- r4 | % 26
  a''4-- r4 e''4-- r4 | % 27
  a''4-- r4 f''4-- r4 | % 28
  f''4--\> r4 d''4-- r4 | % 29
  a''4-- r4 f''4-- r4 | % 30
  gis''4--^\markup { \italic "rit." } r4 e''4-- r4 | % 31
  c'''4--\!\mp r4 a''4-- r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 97" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 97" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Bossa nova" 4 = 108 \mark \default r8 a'8-.\mf r8 c''8-. r8 a'8-. r8 f''8-. | % 1
  r8 c''8-. r8 a'8-. r4 f''8-. c''8-. | % 2
  r8 a'8-. r8 c''8-. r8 a'8-. r8 f''8-. | % 3
  r8 e''8-. r8 c''8-. r4 g''8-. e''8-. | % 4
  r8 a'8-. r8 c''8-. r8 a'8-. r8 f''8-. | % 5
  r8 c''8-. r8 a'8-. r4 f''8-. c''8-. | % 6
  r8 c''8-. r8 e''8-. r8 c''8-. r8 g''8-. | % 7
  r8 c''8-. r8 a'8-. r4 f''8-. c''8-. | % 8
  \break
  \key c \major \mark \default r8 c''8-.\mp r8 e''8-. r8 c''8-. r8 g''8-. | % 9
  r8 e''8-. r8 c''8-. r4 a''8-. e''8-. | % 10
  r8 a'8-. r8 d''8-. r8 a'8-. r8 f''8-. | % 11
  r8 d''8-. r8 b'8-. r4 g''8-. d''8-. | % 12
  r8 c''8-.\< r8 e''8-. r8 c''8-. r8 g''8-. | % 13
  r8 d''8-. r8 a'8-. r4 f''8-. d''8-. | % 14
  r8 a'8-. r8 c''8-. r8 a'8-. r8 f''8-. | % 15
  r8 e''8-.\! r8 c''8-. r4 g''8-. e''8-. | % 16
  \break
  \key f \major \mark \default r8 a'8-.\mf r8 c''8-. r8 a'8-. r8 f''8-. | % 17
  r8 c''8-. r8 a'8-. r4 f''8-. c''8-. | % 18
  r8 a'8-. r8 c''8-. r8 a'8-. r8 f''8-. | % 19
  r8 c''8-. r8 a'8-. r4 f''8-. c''8-. | % 20
  r8 c''8-.\< r8 e''8-. r8 c''8-. r8 a''8-. | % 21
  r8 e''8-. r8 c''8-. r4 a''8-. e''8-. | % 22
  r8 bes'8-. r8 d''8-. r8 bes'8-. r8 g''8-. | % 23
  r8 e''8-.\! r8 c''8-. r4 g''8-. e''8-. | % 24
  \break
  \mark \default r8 a'8-.\f r8 c''8-. r8 a'8-. r8 f''8-. | % 25
  r8 d''8-. r8 bes'8-. r4 f''8-. d''8-. | % 26
  r8 bes'8-. r8 d''8-. r8 bes'8-. r8 g''8-. | % 27
  r8 e''8-. r8 c''8-. r4 g''8-. e''8-. | % 28
  r8 a'8-.\> r8 d''8-. r8 a'8-. r8 f''8-. | % 29
  r8 d''8-. r8 bes'8-. r4 g''8-. d''8-. | % 30
  r8 c''8-.^\markup { \italic "rit." } r8 e''8-. r8 c''8-. r8 g''8-. | % 31
  r8 c''8-.\!\mp r8 a'8-. r4 f''8-. c''8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 98" opus = "Gentle figures above the ground bass; fit them between the other lines and let each note ring." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key d \major \tempo "Moderato" 4 = 60 \mark \default fis''2--\p d''4-- | % 1
  a''2-- a'4-- | % 2
  fis''2-- d''4-- | % 3
  fis''2-- a''4-- | % 4
  g''2-- d''4-- | % 5
  fis''2-- a''4-- | % 6
  g''2-- d''4-- | % 7
  a''2-- a'4-- | % 8
  \break
  \mark \default fis'4--\mp a'4-- d''4-- | % 9
  a''4-- e''4-- cis''4-- | % 10
  fis'4-- b'4-- d''4-- | % 11
  fis''4-- cis''4-- a'4-- | % 12
  g'4--\< b'4-- d''4-- | % 13
  fis''4-- d''4-- a'4-- | % 14
  g'4-- b'4-- d''4-- | % 15
  a''4--\! e''4-- cis''4-- | % 16
  \break
  \tempo "Più mosso" 4 = 64 \mark \default fis'4--\mf a'4-- d''4-- | % 17
  a''4-- e''4-- cis''4-- | % 18
  fis'4-- b'4-- d''4-- | % 19
  fis''4-- cis''4-- a'4-- | % 20
  g'4--\< b'4-- d''4-- | % 21
  fis''4-- d''4-- a'4-- | % 22
  g'4-- b'4-- d''4-- | % 23
  a''4--\! e''4-- cis''4-- | % 24
  \break
  \mark \default fis'4--\f a'4-- d''4-- | % 25
  a''4-- e''4-- cis''4-- | % 26
  fis'4-- b'4-- d''4-- | % 27
  fis''4-- cis''4-- a'4-- | % 28
  g'4--\> b'4-- d''4-- | % 29
  fis''4-- d''4-- a'4-- | % 30
  a'4--^\markup { \italic "rit." } cis''4-- e''4-- | % 31
  fis''4--\!\mp d''4-- a'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 99" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 99" opus = "Play the written figures steadily over the entries; stay quiet enough that the tune is always heard." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key e \minor \tempo "Moderato" 4 = 88 \mark \default g''2--\mp e''2-- | % 1
  g''2-- c'''2-- | % 2
  a''2-- e''2-- | % 3
  fis''2-- b''2-- | % 4
  g''2-- e''2-- | % 5
  g''2-- c'''2-- | % 6
  a''2-- e''2-- | % 7
  fis''2-- b''2-- | % 8
  \break
  \mark \default r4 e''4-. r4 g''4-. | % 9
  r4 g''4-. r4 e''4-. | % 10
  r4 e''4-. r4 a''4-. | % 11
  r4 fis''4-. r4 dis''4-. | % 12
  r4 e''4-.\< r4 g''4-. | % 13
  r4 g''4-. r4 e''4-. | % 14
  r4 e''4-. r4 a''4-. | % 15
  r4 fis''4-.\! r4 dis''4-. | % 16
  \break
  \mark \default g'4--\mf b'4-- e''4-- g''4-- | % 17
  g''4-- e''4-- c''4-- g'4-- | % 18
  a'4-- c''4-- e''4-- a''4-- | % 19
  fis''4-- dis''4-- b'4-- fis'4-- | % 20
  g'4--\< b'4-- e''4-- g''4-- | % 21
  g''4-- e''4-- c''4-- g'4-- | % 22
  a'4-- c''4-- e''4-- a''4-- | % 23
  fis''4--\! dis''4-- b'4-- fis'4-- | % 24
  \break
  \mark \default g''4-.\f e''2-- b''4-. | % 25
  g''4-. e''2-- c'''4-. | % 26
  a''4-. e''2-- c'''4-. | % 27
  fis''4-. dis''2-- b''4-. | % 28
  g''4-.\> e''2-- b''4-. | % 29
  a''4-. e''2-- c'''4-. | % 30
  fis''4-.^\markup { \italic "rit." } dis''2-- b''4-. | % 31
  g''4-.\!\mp e''2-- b''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 100" opus = "Bright, short strokes on the off-beats, with an accent where marked. Keep the tempo exactly with the snare." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key a \minor \tempo "Alla marcia" 4 = 116 \mark \default r8 c''8-.\mf r8 e''8-. | % 1
  r8 e''8-. r8 a''8-. | % 2
  r8 a'8-. r8 d''8-. | % 3
  f'8-> a'8-. d''8-. f''8-. | % 4
  r8 c''8-. r8 e''8-. | % 5
  r8 e''8-. r8 a''8-. | % 6
  r8 b'8-. r8 e''8-. | % 7
  a'8-> c''8-. e''8-. a''8-. | % 8
  \break
  \key c \major \mark \default r8 b'8-.\f r8 d''8-. | % 9
  r8 e''8-. r8 g''8-. | % 10
  r8 a'8-. r8 c''8-. | % 11
  f'8-> a'8-. c''8-. f''8-. | % 12
  r8 c''8-.\< r8 e''8-. | % 13
  r8 c''8-. r8 f''8-. | % 14
  r8 a'8-. r8 c''8-. | % 15
  g'8->\! c''8-. e''8-. g''8-. | % 16
  \break
  \key a \minor \tempo "Più mosso" 4 = 125 \mark \default r8 c''8-. r8 e''8-. | % 17
  r8 e''8-. r8 a''8-. | % 18
  r8 c''8-. r8 e''8-. | % 19
  g'8-> c''8-. e''8-. g''8-. | % 20
  r8 b'8-.\< r8 d''8-. | % 21
  r8 d''8-. r8 g''8-. | % 22
  r8 a'8-. r8 d''8-. | % 23
  gis'8->\! b'8-. e''8-. gis''8-. | % 24
  \break
  \mark \default r8 b'8-.\ff r8 d''8-. | % 25
  r8 d''8-. r8 g''8-. | % 26
  r8 c''8-. r8 e''8-. | % 27
  a'8-> c''8-. e''8-. a''8-. | % 28
  r8 a'8-.\> r8 c''8-. | % 29
  r8 d''8-. r8 g''8-. | % 30
  r8 b'8-.^\markup { \italic "rit." } r8 e''8-. | % 31
  a'8->\!\mp c''8-. e''8-. a''8-. | % 32
 \bar "|." } }
 } }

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

\bookpart { \header { title = "No. 1" instrument = \markup { Mallets (bells / xylophone) — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests \time 4/4 \key bes \major \tempo "Andante" 4 = 66 \mark \default bes'2--\p f''2-- | % 1
  g''2-- g'2-- | % 2
  g''2-- ees''2-- | % 3
  bes'2-- d''2-- | % 4
  bes'2-- f''2-- | % 5
  g''2-- g'2-- | % 6
  a''2-- f''2-- | % 7
  bes'2-- d''2-- | % 8
  \break
  \mark \default r4 f''4-.\mp r4 a''4-. | % 9
  r4 g''4-. r4 ees''4-. | % 10
  r4 ees''4-. r4 g''4-. | % 11
  r4 bes'4-. r4 f''4-. | % 12
  r4 f''4-.\< r4 bes'4-. | % 13
  r4 g''4-. r4 ees''4-. | % 14
  r4 ees''4-. r4 g''4-. | % 15
  r4 a''4-.\! r4 f''4-. | % 16
  \break
  \mark \default bes'4--\f d''4-- f''4-- bes'4-- | % 17
  g''4-- ees''4-- bes'4-- g'4-- | % 18
  a'4-- d''4-- f''4-- a''4-- | % 19
  g''4-- d''4-- bes'4-- g'4-- | % 20
  g'4--\< bes'4-- ees''4-- g''4-- | % 21
  a''4-- f''4-- c''4-- a'4-- | % 22
  g'4-- c''4-- ees''4-- g''4-- | % 23
  a''4--\! f''4-- c''4-- a'4-- | % 24
  \break
  \mark \default bes'4--\mf r4 f''4-- r4 | % 25
  g'4-- r4 g''4-- r4 | % 26
  g''4-- r4 ees''4-- r4 | % 27
  a'4-- r4 a''4-- r4 | % 28
  g''4--\> r4 d''4-- r4 | % 29
  g'4-- r4 g''4-- r4 | % 30
  a''4--^\markup { \italic "rit." } r4 f''4-- r4 | % 31
  d''4--\!\mp r4 bes'4-- r4 | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 2" opus = "Gentle figures above the ground bass; fit them between the other lines and let each note ring." } \new Staff { \clef treble \compressMMRests \time 4/4 \key ees \major \tempo "Adagio" 4 = 58 \mark \default g''2--\p ees''2-- | % 1
  bes'2-- d''2-- | % 2
  g''2-- ees''2-- | % 3
  g''2-- g'2-- | % 4
  aes''2-- ees''2-- | % 5
  g''2-- g'2-- | % 6
  aes''2-- ees''2-- | % 7
  bes'2-- d''2-- | % 8
  \break
  \mark \default r4 ees''4-.\mp r4 g''4-. | % 9
  r4 bes'4-. r4 f''4-. | % 10
  r4 ees''4-. r4 g''4-. | % 11
  r4 g''4-. r4 d''4-. | % 12
  r4 ees''4-.\< r4 aes''4-. | % 13
  r4 g''4-. r4 ees''4-. | % 14
  r4 ees''4-. r4 aes''4-. | % 15
  r4 bes'4-.\! r4 f''4-. | % 16
  \break
  \mark \default g'4--\mf bes'4-- ees''4-- g''4-- | % 17
  bes'4-- f''4-- d''4-- bes'4-- | % 18
  g'4-- c''4-- ees''4-- g''4-- | % 19
  g''4-- d''4-- bes'4-- g'4-- | % 20
  aes'4--\< c''4-- ees''4-- aes''4-- | % 21
  g''4-- ees''4-- bes'4-- g'4-- | % 22
  aes'4-- c''4-- ees''4-- aes''4-- | % 23
  bes'4--\! f''4-- d''4-- bes'4-- | % 24
  \break
  \mark \default g''4-.\f ees''2-- g'4-. | % 25
  bes'4-. f''2-- d''4-. | % 26
  g''4-. ees''2-- g'4-. | % 27
  g''4-. d''2-- g'4-. | % 28
  aes''4-.\> ees''2-- aes'4-. | % 29
  g''4-. ees''2-- g'4-. | % 30
  bes'4-.^\markup { \italic "rit." } f''2-- d''4-. | % 31
  g''4-.\!\mp ees''2-- g'4-. | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 3" instrument = \markup { Mallets (bells / xylophone) — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 3" opus = "Play the written figures steadily over the entries; stay quiet enough that the tune is always heard." } \new Staff { \clef treble \compressMMRests \time 4/4 \key f \major \tempo "Moderato" 4 = 84 \mark \default a''2--\mp f''2-- | % 1
  a''2-- a'2-- | % 2
  bes'2-- f''2-- | % 3
  g''2-- g'2-- | % 4
  a''2-- f''2-- | % 5
  a''2-- a'2-- | % 6
  bes'2-- f''2-- | % 7
  g''2-- g'2-- | % 8
  \break
  \mark \default r4 f''4-. r4 a''4-. | % 9
  r4 a''4-. r4 f''4-. | % 10
  r4 f''4-. r4 bes'4-. | % 11
  r4 g''4-. r4 e''4-. | % 12
  r4 f''4-.\< r4 a''4-. | % 13
  r4 a''4-. r4 f''4-. | % 14
  r4 f''4-. r4 bes'4-. | % 15
  r4 g''4-.\! r4 e''4-. | % 16
  \break
  \mark \default a'4--\mf c''4-- f''4-- a''4-- | % 17
  a''4-- f''4-- d''4-- a'4-- | % 18
  bes'4-- d''4-- f''4-- bes'4-- | % 19
  g''4-- e''4-- c''4-- g'4-- | % 20
  a'4--\< c''4-- f''4-- a''4-- | % 21
  a''4-- f''4-- d''4-- a'4-- | % 22
  bes'4-- d''4-- f''4-- bes'4-- | % 23
  g''4--\! e''4-- c''4-- g'4-- | % 24
  \break
  \mark \default a''4-.\f f''2-- a'4-. | % 25
  a''4-. f''2-- a'4-. | % 26
  bes'4-. f''2-- d''4-. | % 27
  g''4-. e''2-- g'4-. | % 28
  a''4-.\> f''2-- a'4-. | % 29
  bes'4-. f''2-- d''4-. | % 30
  g''4-.^\markup { \italic "rit." } e''2-- g'4-. | % 31
  a''4-.\!\mp f''2-- a'4-. | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 4" opus = "Bright, short strokes on the off-beats, with an accent where marked. Keep the tempo exactly with the snare." } \new Staff { \clef treble \compressMMRests \time 2/2 \key bes \major \tempo "March" 2 = 54 \mark \default r4 d''4-.\mf r4 f''4-. | % 1
  r4 f''4-. r4 bes'4-. | % 2
  r4 c''4-. r4 f''4-. | % 3
  a'4-> c''4-. f''4-. a''4-. | % 4
  r4 d''4-. r4 f''4-. | % 5
  r4 f''4-. r4 bes'4-. | % 6
  r4 c''4-. r4 f''4-. | % 7
  bes'4-> d''4-. f''4-. bes'4-. | % 8
  \break
  \mark \default r4 d''4-.\f r4 f''4-. | % 9
  r4 f''4-. r4 bes'4-. | % 10
  r4 c''4-. r4 f''4-. | % 11
  a'4-> c''4-. f''4-. a''4-. | % 12
  r4 d''4-.\< r4 f''4-. | % 13
  r4 ees''4-. r4 g''4-. | % 14
  r4 c''4-. r4 ees''4-. | % 15
  a'4->\! c''4-. f''4-. a''4-. | % 16
  \break
  \mark \default r4 d''4-. r4 f''4-. | % 17
  r4 f''4-. r4 bes'4-. | % 18
  r4 d''4-. r4 f''4-. | % 19
  a'4-> d''4-. f''4-. a''4-. | % 20
  r4 bes'4-.\< r4 d''4-. | % 21
  r4 ees''4-. r4 g''4-. | % 22
  r4 c''4-. r4 ees''4-. | % 23
  a'4->\! c''4-. f''4-. a''4-. | % 24
  \break
  \mark \default r4 d''4-.\ff r4 f''4-. | % 25
  r4 f''4-. r4 bes'4-. | % 26
  r4 c''4-. r4 ees''4-. | % 27
  g'4-> bes'4-. ees''4-. g''4-. | % 28
  r4 bes'4-.\> r4 ees''4-. | % 29
  r4 ees''4-. r4 g''4-. | % 30
  r4 c''4-.^\markup { \italic "rit." } r4 f''4-. | % 31
  bes'4->\!\mp d''4-. f''4-. bes'4-. | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 5" instrument = \markup { Mallets (bells / xylophone) — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 5" opus = "Gentle figures above the ground bass; fit them between the other lines and let each note ring." } \new Staff { \clef treble \compressMMRests \time 4/4 \key f \major \tempo "Andante" 4 = 76 \mark \default a''2--\p f''2-- | % 1
  g''2-- g'2-- | % 2
  a''2-- f''2-- | % 3
  a''2-- a'2-- | % 4
  bes'2-- f''2-- | % 5
  a''2-- a'2-- | % 6
  bes'2-- f''2-- | % 7
  g''2-- g'2-- | % 8
  \break
  \mark \default r4 f''4-.\mp r4 a''4-. | % 9
  r4 g''4-. r4 e''4-. | % 10
  r4 f''4-. r4 a''4-. | % 11
  r4 a''4-. r4 e''4-. | % 12
  r4 f''4-.\< r4 bes'4-. | % 13
  r4 a''4-. r4 f''4-. | % 14
  r4 f''4-. r4 bes'4-. | % 15
  r4 g''4-.\! r4 e''4-. | % 16
  \break
  \mark \default a'4--\f c''4-- f''4-- a''4-- | % 17
  g''4-- e''4-- c''4-- g'4-- | % 18
  a'4-- d''4-- f''4-- a''4-- | % 19
  a''4-- e''4-- c''4-- a'4-- | % 20
  bes'4--\< d''4-- f''4-- bes'4-- | % 21
  a''4-- f''4-- c''4-- a'4-- | % 22
  bes'4-- d''4-- f''4-- bes'4-- | % 23
  g''4--\! e''4-- c''4-- g'4-- | % 24
  \break
  \mark \default a''4-.\mf f''2-- a'4-. | % 25
  g''4-. e''2-- g'4-. | % 26
  a''4-. f''2-- a'4-. | % 27
  a''4-. e''2-- a'4-. | % 28
  bes'4-.\> f''2-- d''4-. | % 29
  a''4-. f''2-- a'4-. | % 30
  g''4-.^\markup { \italic "rit." } e''2-- g'4-. | % 31
  a''4-.\!\mp f''2-- a'4-. | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 6" opus = "Play the sparkle on the off-beats, short and bright, exactly between the beats." } \new Staff { \clef treble \compressMMRests \time 4/4 \key ees \major \tempo "Allegretto" 4 = 104 \mark \default g''4-.\mf ees''2-- g'4-. | % 1
  g''4-. ees''2-- g'4-. | % 2
  aes''4-. f''2-- aes'4-. | % 3
  bes'4-. f''2-- d''4-. | % 4
  g''4-. ees''2-- g'4-. | % 5
  g''4-. ees''2-- g'4-. | % 6
  bes'4-. f''2-- d''4-. | % 7
  g''4-. ees''2-- g'4-. | % 8
  \break
  \mark \default r4 ees''4-.\mp r4 g''4-. | % 9
  r4 g''4-. r4 d''4-. | % 10
  r4 f''4-. r4 aes''4-. | % 11
  r4 aes''4-. r4 f''4-. | % 12
  r4 d''4-.\< r4 g''4-. | % 13
  r4 aes''4-. r4 ees''4-. | % 14
  r4 ees''4-. r4 g''4-. | % 15
  r4 bes'4-.\! r4 f''4-. | % 16
  \break
  \mark \default g''4-.\mf ees''2-- g'4-. | % 17
  g''4-. ees''2-- g'4-. | % 18
  bes'4-. f''2-- d''4-. | % 19
  g''4-. ees''2-- g'4-. | % 20
  g''4-.\< ees''2-- g'4-. | % 21
  aes''4-. ees''2-- aes'4-. | % 22
  aes''4-. f''2-- aes'4-. | % 23
  bes'4-.\! f''2-- d''4-. | % 24
  \break
  \mark \default g'4--\f bes'4-- ees''4-- g''4-- | % 25
  g''4-- ees''4-- c''4-- g'4-- | % 26
  aes'4-- c''4-- f''4-- aes''4-- | % 27
  bes'4-- f''4-- d''4-- bes'4-- | % 28
  g'4--\> c''4-- ees''4-- g''4-- | % 29
  aes''4-- f''4-- c''4-- aes'4-- | % 30
  bes'4--^\markup { \italic "rit." } d''4-- f''4-- bes'4-- | % 31
  g''4--\!\mp ees''4-- bes'4-- g'4-- | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 7" instrument = \markup { Mallets (bells / xylophone) — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 7" opus = "Single soft chimes, evenly spaced, like a music box; let each one ring before the next." } \new Staff { \clef treble \compressMMRests \time 4/4 \key f \major \tempo "Lento" 4 = 54 \mark \default a''2--\pp f''2-- | % 1
  a''2-- a'2-- | % 2
  a''2-- f''2-- | % 3
  g''2-- g'2-- | % 4
  a''2-- f''2-- | % 5
  a''2-- a'2-- | % 6
  g''2-- e''2-- | % 7
  a''2-- a'2-- | % 8
  \break
  \mark \default a''2--\p f''2-- | % 9
  a''2-- a'2-- | % 10
  g''2-- d''2-- | % 11
  g''2-- g'2-- | % 12
  a''2--\< f''2-- | % 13
  g''2-- g'2-- | % 14
  a''2-- f''2-- | % 15
  g''2--\! g'2-- | % 16
  \break
  \mark \default r4 f''4-.\mp r4 a''4-. | % 17
  r4 a''4-. r4 f''4-. | % 18
  r4 f''4-. r4 a''4-. | % 19
  r4 a''4-. r4 f''4-. | % 20
  r4 f''4-.\< r4 bes'4-. | % 21
  r4 bes'4-. r4 f''4-. | % 22
  r4 d''4-. r4 g''4-. | % 23
  r4 g''4-.\! r4 e''4-. | % 24
  \break
  \mark \default a''2--\p f''2-- | % 25
  bes'2-- d''2-- | % 26
  g''2-- d''2-- | % 27
  a''2-- a'2-- | % 28
  g''2--\> d''2-- | % 29
  g''2-- g'2-- | % 30
  g''2--^\markup { \italic "rit." } e''2-- | % 31
  a''2--\!\mp a'2-- | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 8" opus = "Bright, accented notes that ring above the band; play the written figures exactly in time with the brass." } \new Staff { \clef treble \compressMMRests \time 2/2 \key ees \major \tempo "Maestoso" 2 = 50 \mark \default g''4--\f r4 ees''4-- r4 | % 1
  g'4-- r4 g''4-- r4 | % 2
  aes''4-- r4 f''4-- r4 | % 3
  d''4-- r4 bes'4-- r4 | % 4
  g''4-- r4 ees''4-- r4 | % 5
  g'4-- r4 g''4-- r4 | % 6
  bes'4-- r4 f''4-- r4 | % 7
  g'4-- r4 g''4-- r4 | % 8
  \break
  \mark \default g''4-.\mp ees''2-- g'4-. | % 9
  g''4-. ees''2-- g'4-. | % 10
  bes'4-. f''2-- d''4-. | % 11
  bes'4-. f''2-- d''4-. | % 12
  g''4-.\< ees''2-- g'4-. | % 13
  aes''4-. ees''2-- aes'4-. | % 14
  aes''4-. f''2-- aes'4-. | % 15
  bes'4-.\! f''2-- d''4-. | % 16
  \break
  \mark \default g'4--\f bes'4-- ees''4-- g''4-- | % 17
  g''4-- ees''4-- bes'4-- g'4-- | % 18
  bes'4-- d''4-- f''4-- bes'4-- | % 19
  g''4-- ees''4-- bes'4-- g'4-- | % 20
  g'4--\< c''4-- ees''4-- g''4-- | % 21
  aes''4-- ees''4-- c''4-- aes'4-- | % 22
  aes'4-- c''4-- f''4-- aes''4-- | % 23
  bes'4--\! f''4-- d''4-- bes'4-- | % 24
  \break
  \mark \default r4 bes'4-.\ff r4 ees''4-. | % 25
  r4 ees''4-. r4 g''4-. | % 26
  r4 c''4-. r4 f''4-. | % 27
  aes'4-> c''4-. ees''4-. aes''4-. | % 28
  r4 c''4-.\> r4 ees''4-. | % 29
  r4 f''4-. r4 aes''4-. | % 30
  r4 d''4-.^\markup { \italic "rit." } r4 f''4-. | % 31
  g'4->\!\mp bes'4-. ees''4-. g''4-. | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 9" instrument = \markup { Mallets (bells / xylophone) — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 9" opus = "Play the written figures steadily over the entries; stay quiet enough that the tune is always heard." } \new Staff { \clef treble \compressMMRests \time 2/2 \key bes \major \tempo "Allegro" 2 = 58 \mark \default bes'2--\mf f''2-- | % 1
  a''2-- a'2-- | % 2
  g''2-- ees''2-- | % 3
  a''2-- a'2-- | % 4
  bes'2-- f''2-- | % 5
  a''2-- a'2-- | % 6
  g''2-- ees''2-- | % 7
  a''2-- a'2-- | % 8
  \break
  \mark \default r4 f''4-. r4 bes'4-. | % 9
  r4 a''4-. r4 f''4-. | % 10
  r4 ees''4-. r4 g''4-. | % 11
  r4 a''4-. r4 f''4-. | % 12
  r4 f''4-.\< r4 bes'4-. | % 13
  r4 a''4-. r4 f''4-. | % 14
  r4 ees''4-. r4 g''4-. | % 15
  r4 a''4-.\! r4 f''4-. | % 16
  \break
  \mark \default bes'4--\f d''4-- f''4-- bes'4-- | % 17
  a''4-- f''4-- c''4-- a'4-- | % 18
  g'4-- bes'4-- ees''4-- g''4-- | % 19
  a''4-- f''4-- c''4-- a'4-- | % 20
  bes'4--\< d''4-- f''4-- bes'4-- | % 21
  a''4-- f''4-- c''4-- a'4-- | % 22
  g'4-- bes'4-- ees''4-- g''4-- | % 23
  a''4--\! f''4-- c''4-- a'4-- | % 24
  \break
  \mark \default bes'4-.\ff f''2-- d''4-. | % 25
  a''4-. f''2-- a'4-. | % 26
  g''4-. ees''2-- g'4-. | % 27
  a''4-. f''2-- a'4-. | % 28
  bes'4-.\> f''2-- d''4-. | % 29
  g''4-. ees''2-- g'4-. | % 30
  a''4-.^\markup { \italic "rit." } f''2-- a'4-. | % 31
  bes'4-.\!\mp f''2-- d''4-. | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 10" opus = "Sparkling figures that grow with the band; keep them even and bright through the loud ending." } \new Staff { \clef treble \compressMMRests \time 4/4 \key f \major \tempo "Moderato" 4 = 92 \mark \default a'4--\mf c''4-- f''4-- a''4-- | % 1
  a''4-- f''4-- d''4-- a'4-- | % 2
  a'4-- c''4-- e''4-- a''4-- | % 3
  g''4-- e''4-- c''4-- g'4-- | % 4
  a'4-- c''4-- f''4-- a''4-- | % 5
  a''4-- f''4-- c''4-- a'4-- | % 6
  g'4-- c''4-- e''4-- g''4-- | % 7
  a''4-- f''4-- c''4-- a'4-- | % 8
  \break
  \mark \default bes'4-.\mp f''2-- d''4-. | % 9
  g''4-. d''2-- g'4-. | % 10
  g''4-. e''2-- g'4-. | % 11
  a''4-. f''2-- a'4-. | % 12
  bes'4-.\< f''2-- d''4-. | % 13
  g''4-. e''2-- g'4-. | % 14
  a''4-. f''2-- a'4-. | % 15
  g''4-.\! e''2-- g'4-. | % 16
  \break
  \mark \default r4 c''4-.\f r4 f''4-. | % 17
  r4 f''4-. r4 a''4-. | % 18
  r4 d''4-. r4 f''4-. | % 19
  a'4-> c''4-. e''4-. a''4-. | % 20
  r4 d''4-.\< r4 f''4-. | % 21
  r4 f''4-. r4 bes'4-. | % 22
  r4 bes'4-. r4 d''4-. | % 23
  g'4->\! c''4-. e''4-. g''4-. | % 24
  \break
  \mark \default a''4--\ff r4 f''4-- r4 | % 25
  a'4-- r4 a''4-- r4 | % 26
  a''4-- r4 e''4-- r4 | % 27
  a'4-- r4 a''4-- r4 | % 28
  bes'4--\> r4 f''4-- r4 | % 29
  g'4-- r4 g''4-- r4 | % 30
  g''4--^\markup { \italic "rit." } r4 e''4-- r4 | % 31
  a'4--\!\mp r4 a''4-- r4 | % 32
 \bar "|." }
 } }

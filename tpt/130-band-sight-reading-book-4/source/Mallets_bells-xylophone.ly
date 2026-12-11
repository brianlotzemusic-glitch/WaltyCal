\version "2.24.3"
#(set-global-staff-size 14.5)

\paper { paper-width = 8.5\in paper-height = 11\in left-margin = 0.55\in right-margin = 0.55\in top-margin = 0.45\in bottom-margin = 0.5\in
  indent = 0 ragged-right = ##f ragged-bottom = ##t ragged-last-bottom = ##t page-breaking = #ly:minimal-breaking
  system-system-spacing = #'((basic-distance . 16) (minimum-distance . 11) (padding . 3) (stretchability . 3))
  score-system-spacing = #'((basic-distance . 12) (minimum-distance . 9) (padding . 2) (stretchability . 0))
  markup-system-spacing = #'((basic-distance . 6) (minimum-distance . 4) (padding . 1) (stretchability . 0))
  score-markup-spacing = #'((basic-distance . 9) (minimum-distance . 6) (padding . 1) (stretchability . 0))
  scoreTitleMarkup = \markup { \column { \vspace #1.6
       \line {
         \vcenter \override #'(font-name . "TeX Gyre Schola Bold") \fontsize #10 \fromproperty #'header:number
         \hspace #1.4 \vcenter \with-color #(x11-color 'grey55) \override #'(thickness . 1.6) \draw-line #'(0 . 5.2) \hspace #1.6
         \vcenter \column {
           \with-color #(x11-color 'grey35) \fontsize #-1 \bold "FOCUS"
           \vspace #0.2
           \override #'(line-width . 112) \fontsize #-0.5 \wordwrap-field #'header:opus } }
       \vspace #0.5 \with-color #(x11-color 'grey70) \draw-hline \vspace #0.4 } }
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

\bookpart {  \header { title = "No. 1" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 1" number = "1" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Easy swing" 4 = 120 \mark \default r4. bes'8-.\mf r4. ees''8-. | % 1
  r8 g'8-. r4. bes'8-. r8 ees''8-. | % 2
  r4. c''8-. r8 aes'8-. r8 f''8-. | % 3
  r4. aes'8-. r8 c''8-. f''8-. c''8-. | % 4
  r4. bes'8-. r4. d''8-. | % 5
  r8 g'8-. r4. bes'8-. r8 ees''8-. | % 6
  r4. d''8-. r8 bes'8-. r8 f''8-. | % 7
  r4. bes'8-. r8 ees''8-. g''8-. ees''8-. | % 8
  \break
  \key aes \major \mark \default r4. c''8-.\mp r4. ees''8-. | % 9
  r8 f'8-. r4. aes'8-. r8 c''8-. | % 10
  r4. des''8-. r8 bes'8-. r8 f''8-. | % 11
  r4. bes'8-. r8 ees''8-. g''8-. ees''8-. | % 12
  r4. c''8-.\< r4. ees''8-. | % 13
  r8 f'8-. r4. aes'8-. r8 des''8-. | % 14
  r4. ees''8-. r8 c''8-. r8 aes''8-. | % 15
  r4. c''8-.\! r8 ees''8-. aes''8-. ees''8-. | % 16
  \break
  \key ees \major \mark \default r4. bes'8-.\f r4. ees''8-. | % 17
  r8 g'8-. r4. bes'8-. r8 ees''8-. | % 18
  r4. ees''8-. r8 bes'8-. r8 g''8-. | % 19
  r4. bes'8-. r8 d''8-. f''8-. d''8-. | % 20
  r4. bes'8-.\< r4. d''8-. | % 21
  r8 f'8-. r4. bes'8-. r8 d''8-. | % 22
  r4. ees''8-. r8 c''8-. r8 g''8-. | % 23
  r4. bes'8-.\! r8 d''8-. f''8-. d''8-. | % 24
  \break
  \mark \default r4. aes'8-.\mf r4. c''8-. | % 25
  r8 f'8-. r4. aes'8-. r8 c''8-. | % 26
  r4. ees''8-. r8 c''8-. r8 g''8-. | % 27
  r4. bes'8-. r8 d''8-. g''8-. d''8-. | % 28
  r4. c''8-.\> r4. ees''8-. | % 29
  r8 f'8-. r4. aes'8-. r8 c''8-. | % 30
  r4. d''8-.^\markup { \italic "rit." } r8 bes'8-. r8 f''8-. | % 31
  r4. bes'8-.\!\mp r8 ees''8-. g''8-. ees''8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 2" number = "2" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key c \major \tempo "Tempo di valse" 4 = 122 \mark \default r4 c''4-.\mp e''4-. | % 1
  r4 f'8-. a'8-. c''8-. a'8-. | % 2
  r4 a'4-. d''4-. | % 3
  r4 g'8-. b'8-. d''8-. b'8-. | % 4
  r4 c''4-. e''4-. | % 5
  r4 f'8-. a'8-. d''8-. a'8-. | % 6
  r4 b'4-. d''4-. | % 7
  r4 g'8-. c''8-. e''8-. c''8-. | % 8
  \break
  \key a \minor \mark \default r4 c''4-.\mf e''4-. | % 9
  r4 g'8-. c''8-. e''8-. c''8-. | % 10
  r4 b'4-. d''4-. | % 11
  r4 f'8-. a'8-. d''8-. a'8-. | % 12
  r4 c''4-.\< e''4-. | % 13
  r4 f'8-. a'8-. d''8-. a'8-. | % 14
  r4 c''4-. e''4-. | % 15
  r4 a'8-.\! c''8-. e''8-. c''8-. | % 16
  \break
  \key c \major \tempo "Più mosso" 4 = 131 \mark \default r4 c''4-.\f e''4-. | % 17
  r4 f'8-. a'8-. d''8-. a'8-. | % 18
  r4 b'4-. d''4-. | % 19
  r4 g'8-. c''8-. e''8-. c''8-. | % 20
  r4 a'4-.\< c''4-. | % 21
  r4 f'8-. a'8-. d''8-. a'8-. | % 22
  r4 a'4-. d''4-. | % 23
  r4 g'8-.\! b'8-. d''8-. b'8-. | % 24
  \break
  \mark \default g''4--\mf r4 d''4-- | % 25
  c'''4-- r4 g''4-- | % 26
  g''4-- r4 e''4-- | % 27
  c'''4-- r4 a''4-- | % 28
  f''4--\> r4 c''4-- | % 29
  a''4-- r4 f''4-- | % 30
  g''4--^\markup { \italic "rit." } r4 d''4-- | % 31
  c'''4--\!\mp r4 g''4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 3" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 3" number = "3" opus = "Gentle figures above the ground bass; fit them between the other lines and let each note ring." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key e \minor \tempo "Adagio" 4 = 66 \mark \default g''2--\p e''4-- | % 1
  fis''2-- a''4-- | % 2
  g''2-- e''4-- | % 3
  fis''2-- b''4-- | % 4
  g''2-- e''4-- | % 5
  a''2-- c'''4-- | % 6
  g''2-- e''4-- | % 7
  fis''2-- b''4-- | % 8
  \break
  \mark \default g'4--\mp b'4-- e''4-- | % 9
  fis''4-- d''4-- a'4-- | % 10
  g'4-- c''4-- e''4-- | % 11
  fis''4-- dis''4-- b'4-- | % 12
  g'4--\< b'4-- e''4-- | % 13
  a''4-- e''4-- c''4-- | % 14
  g'4-- c''4-- e''4-- | % 15
  fis''4--\! dis''4-- b'4-- | % 16
  \break
  \mark \default g'4--\mf b'4-- e''4-- | % 17
  fis''4-- d''4-- a'4-- | % 18
  g'4-- c''4-- e''4-- | % 19
  fis''4-- dis''4-- b'4-- | % 20
  g'4--\< b'4-- e''4-- | % 21
  a''4-- e''4-- c''4-- | % 22
  g'4-- c''4-- e''4-- | % 23
  fis''4--\! dis''4-- b'4-- | % 24
  \break
  \mark \default g'4--\f b'4-- e''4-- | % 25
  fis''4-- d''4-- a'4-- | % 26
  g'4-- c''4-- e''4-- | % 27
  fis''4-- dis''4-- b'4-- | % 28
  g'4--\> b'4-- e''4-- | % 29
  a''4-- e''4-- c''4-- | % 30
  fis'4--^\markup { \italic "rit." } b'4-- dis''4-- | % 31
  g''4--\!\mp e''4-- b'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 4" number = "4" opus = "Bright, accented notes that ring above the band; play the written figures exactly in time with the brass." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key bes \major \tempo "Allegro maestoso" 2 = 50 \mark \default f''4--\f r4 d''4-- r4 | % 1
  bes''4-- r4 g''4-- r4 | % 2
  g''4-- r4 ees''4-- r4 | % 3
  a''4-- r4 f''4-- r4 | % 4
  f''4-- r4 d''4-- r4 | % 5
  c'''4-- r4 g''4-- r4 | % 6
  f''4-- r4 c''4-- r4 | % 7
  bes''4-- r4 f''4-- r4 | % 8
  \break
  \key d \major \mark \default fis''4-.\mp d''2-- a''4-. | % 9
  g''4-. d''2-- b''4-. | % 10
  g''4-. d''2-- b''4-. | % 11
  fis''4-. d''2-- a''4-. | % 12
  fis''4-.\< d''2-- a''4-. | % 13
  fis''4-. d''2-- b''4-. | % 14
  g''4-. d''2-- b''4-. | % 15
  fis''4-.\! d''2-- a''4-. | % 16
  \break
  \key bes \major \tempo "Più mosso" 2 = 54 \mark \default f'4--\f bes'4-- d''4-- f''4-- | % 17
  g''4-- ees''4-- c''4-- g'4-- | % 18
  f'4-- a'4-- c''4-- f''4-- | % 19
  f''4-- d''4-- bes'4-- f'4-- | % 20
  g'4--\< bes'4-- ees''4-- g''4-- | % 21
  g''4-- ees''4-- c''4-- g'4-- | % 22
  g'4-- c''4-- ees''4-- g''4-- | % 23
  f''4--\! c''4-- a'4-- f'4-- | % 24
  \break
  \mark \default r4 bes'4-.\ff r4 d''4-. | % 25
  r4 d''4-. r4 f''4-. | % 26
  r4 bes'4-. r4 ees''4-. | % 27
  g'4-> c''4-. ees''4-. g''4-. | % 28
  r4 bes'4-.\> r4 ees''4-. | % 29
  r4 ees''4-. r4 g''4-. | % 30
  r4 a'4-.^\markup { \italic "rit." } r4 c''4-. | % 31
  f'4->\!\mp bes'4-. d''4-. f''4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 5" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 5" number = "5" opus = "Play the written figures steadily over the entries; stay quiet enough that the tune is always heard." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key g \minor \tempo "Allegretto" 4 = 90 \mark \default g''2--\mp d''2-- | % 1
  g''2-- c'''2-- | % 2
  f''2-- c''2-- | % 3
  fis''2-- a''2-- | % 4
  g''2-- d''2-- | % 5
  g''2-- c'''2-- | % 6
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
  g''4-. ees''2-- c'''4-. | % 26
  f''4-. c''2-- a''4-. | % 27
  fis''4-. d''2-- a''4-. | % 28
  g''4-.\> d''2-- bes''4-. | % 29
  g''4-. ees''2-- c'''4-. | % 30
  fis''4-.^\markup { \italic "rit." } d''2-- a''4-. | % 31
  g''4-.\!\mp d''2-- bes''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 6" number = "6" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \minor \tempo "Latin groove" 4 = 106 \mark \default r8 c''8-.\mf r8 e''8-. r8 c''8-. r8 a''8-. | % 1
  r8 e''8-. r8 c''8-. r4 g''8-. e''8-. | % 2
  r8 b'8-. r8 d''8-. r8 b'8-. r8 g''8-. | % 3
  r8 e''8-. r8 c''8-. r4 g''8-. e''8-. | % 4
  r8 b'8-. r8 e''8-. r8 b'8-. r8 gis''8-. | % 5
  r8 e''8-. r8 c''8-. r4 a''8-. e''8-. | % 6
  r8 b'8-. r8 e''8-. r8 b'8-. r8 gis''8-. | % 7
  r8 e''8-. r8 c''8-. r4 a''8-. e''8-. | % 8
  \break
  \mark \default r8 c''8-.\mp r8 e''8-. r8 c''8-. r8 a''8-. | % 9
  r8 e''8-. r8 c''8-. r4 g''8-. e''8-. | % 10
  r8 b'8-. r8 d''8-. r8 b'8-. r8 g''8-. | % 11
  r8 d''8-. r8 b'8-. r4 g''8-. d''8-. | % 12
  r8 c''8-.\< r8 e''8-. r8 c''8-. r8 g''8-. | % 13
  r8 c''8-. r8 a'8-. r4 f''8-. c''8-. | % 14
  r8 a'8-. r8 d''8-. r8 a'8-. r8 f''8-. | % 15
  r8 e''8-.\! r8 b'8-. r4 gis''8-. e''8-. | % 16
  \break
  \tempo "Più mosso" 4 = 114 \mark \default r8 b'8-.\mf r8 e''8-. r8 b'8-. r8 gis''8-. | % 17
  r8 e''8-. r8 c''8-. r4 a''8-. e''8-. | % 18
  r8 b'8-. r8 d''8-. r8 b'8-. r8 g''8-. | % 19
  r8 e''8-. r8 c''8-. r4 g''8-. e''8-. | % 20
  r8 b'8-.\< r8 d''8-. r8 b'8-. r8 g''8-. | % 21
  r8 d''8-. r8 b'8-. r4 g''8-. d''8-. | % 22
  r8 a'8-. r8 d''8-. r8 a'8-. r8 f''8-. | % 23
  r8 e''8-.\! r8 b'8-. r4 gis''8-. e''8-. | % 24
  \break
  \mark \default r8 c''8-.\f r8 e''8-. r8 c''8-. r8 a''8-. | % 25
  r8 e''8-. r8 c''8-. r4 g''8-. e''8-. | % 26
  r8 b'8-. r8 d''8-. r8 b'8-. r8 g''8-. | % 27
  r8 c''8-. r8 a'8-. r4 f''8-. c''8-. | % 28
  r8 a'8-.\> r8 d''8-. r8 a'8-. r8 f''8-. | % 29
  r8 d''8-. r8 b'8-. r4 g''8-. d''8-. | % 30
  r8 b'8-.^\markup { \italic "rit." } r8 e''8-. r8 b'8-. r8 gis''8-. | % 31
  r8 e''8-.\!\mp r8 c''8-. r4 a''8-. e''8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 7" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 7" number = "7" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Rock" 4 = 126 \mark \default f'8->\mf c''8-. f'8-> c''8-. f'8-> c''8-. a'8-> c''8-. | % 1
  a'8-> f''8-. a'8-> f''8-. a'8-> f''8-. c''8-> f''8-. | % 2
  g'8-> e''8-. g'8-> e''8-. g'8-> e''8-. c''8-> e''8-. | % 3
  a'8-> f''8-. a'8-> f''8-. a'8-> f''8-. c''8-> f''8-. | % 4
  f'8-> c''8-. f'8-> c''8-. f'8-> c''8-. a'8-> c''8-. | % 5
  a'8-> f''8-. a'8-> f''8-. a'8-> f''8-. c''8-> f''8-. | % 6
  g'8-> e''8-. g'8-> e''8-. g'8-> e''8-. c''8-> e''8-. | % 7
  a'8-> f''8-. a'8-> f''8-. a'8-> f''8-. c''8-> f''8-. | % 8
  \break
  \key d \minor \mark \default f'8->\mp d''8-. f'8-> d''8-. f'8-> d''8-. a'8-> d''8-. | % 9
  a'8-> f''8-. a'8-> f''8-. a'8-> f''8-. d''8-> f''8-. | % 10
  g'8-> e''8-. g'8-> e''8-. g'8-> e''8-. c''8-> e''8-. | % 11
  c''8-> g''8-. c''8-> g''8-. c''8-> g''8-. e''8-> g''8-. | % 12
  f'8->\< c''8-. f'8-> c''8-. f'8-> c''8-. a'8-> c''8-. | % 13
  bes'8-> g''8-. bes'8-> g''8-. bes'8-> g''8-. d''8-> g''8-. | % 14
  g'8-> d''8-. g'8-> d''8-. g'8-> d''8-. bes'8-> d''8-. | % 15
  a'8->\! f''8-. a'8-> f''8-. a'8-> f''8-. d''8-> f''8-. | % 16
  \break
  \key f \major \mark \default f'8->\f c''8-. f'8-> c''8-. f'8-> c''8-. a'8-> c''8-. | % 17
  a'8-> f''8-. a'8-> f''8-. a'8-> f''8-. c''8-> f''8-. | % 18
  g'8-> e''8-. g'8-> e''8-. g'8-> e''8-. c''8-> e''8-. | % 19
  a'8-> f''8-. a'8-> f''8-. a'8-> f''8-. c''8-> f''8-. | % 20
  f'8->\< d''8-. f'8-> d''8-. f'8-> d''8-. a'8-> d''8-. | % 21
  bes'8-> f''8-. bes'8-> f''8-. bes'8-> f''8-. d''8-> f''8-. | % 22
  g'8-> d''8-. g'8-> d''8-. g'8-> d''8-. bes'8-> d''8-. | % 23
  c''8->\! g''8-. c''8-> g''8-. c''8-> g''8-. e''8-> g''8-. | % 24
  \break
  \mark \default g'8->\ff e''8-. g'8-> e''8-. g'8-> e''8-. c''8-> e''8-. | % 25
  c''8-> g''8-. c''8-> g''8-. c''8-> g''8-. e''8-> g''8-. | % 26
  f'8-> c''8-. f'8-> c''8-. f'8-> c''8-. a'8-> c''8-. | % 27
  a'8-> f''8-. a'8-> f''8-. a'8-> f''8-. c''8-> f''8-. | % 28
  f'8->\> d''8-. f'8-> d''8-. f'8-> d''8-. bes'8-> d''8-. | % 29
  bes'8-> g''8-. bes'8-> g''8-. bes'8-> g''8-. d''8-> g''8-. | % 30
  g'8->^\markup { \italic "rit." } e''8-. g'8-> e''8-. g'8-> e''8-. c''8-> e''8-. | % 31
  a'8->\!\mp f''8-. a'8-> f''8-. a'8-> f''8-. c''8-> f''8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 8" number = "8" opus = "Gentle figures above the ground bass; fit them between the other lines and let each note ring." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \minor \tempo "Moderato" 4 = 66 \mark \default f''2--\p d''2-- | % 1
  g''2-- bes''2-- | % 2
  g''2-- e''2-- | % 3
  f''2-- a''2-- | % 4
  f''2-- d''2-- | % 5
  g''2-- bes''2-- | % 6
  a''2-- e''2-- | % 7
  a''2-- a'2-- | % 8
  \break
  \mark \default r4 d''4-.\mp r4 f''4-. | % 9
  r4 g''4-. r4 d''4-. | % 10
  r4 e''4-. r4 g''4-. | % 11
  r4 f''4-. r4 c''4-. | % 12
  r4 d''4-.\< r4 f''4-. | % 13
  r4 g''4-. r4 d''4-. | % 14
  r4 e''4-. r4 a''4-. | % 15
  r4 a''4-.\! r4 e''4-. | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default f'4--\mf a'4-- d''4-- f''4-- | % 17
  g''4-- d''4-- bes'4-- g'4-- | % 18
  g'4-- c''4-- e''4-- g''4-- | % 19
  f''4-- c''4-- a'4-- f'4-- | % 20
  f'4--\< bes'4-- d''4-- f''4-- | % 21
  g''4-- d''4-- bes'4-- g'4-- | % 22
  a'4-- cis''4-- e''4-- a''4-- | % 23
  a''4--\! e''4-- cis''4-- a'4-- | % 24
  \break
  \mark \default f''4-.\f d''2-- a''4-. | % 25
  g''4-. d''2-- bes''4-. | % 26
  g''4-. e''2-- c'''4-. | % 27
  f''4-. c''2-- a''4-. | % 28
  f''4-.\> d''2-- bes''4-. | % 29
  g''4-. d''2-- bes''4-. | % 30
  a''4-.^\markup { \italic "rit." } e''2-- a'4-. | % 31
  f''4-.\!\mp d''2-- a''4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 9" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 9" number = "9" opus = "Play the written figures steadily over the entries; stay quiet enough that the tune is always heard." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key g \major \tempo "Moderato" 4 = 84 \mark \default g''2--\mp d''2-- | % 1
  g''2-- b''2-- | % 2
  g''2-- e''2-- | % 3
  fis''2-- a''2-- | % 4
  g''2-- d''2-- | % 5
  g''2-- b''2-- | % 6
  g''2-- e''2-- | % 7
  fis''2-- a''2-- | % 8
  \break
  \mark \default r4 d''4-. r4 g''4-. | % 9
  r4 g''4-. r4 e''4-. | % 10
  r4 e''4-. r4 g''4-. | % 11
  r4 fis''4-. r4 d''4-. | % 12
  r4 d''4-.\< r4 g''4-. | % 13
  r4 g''4-. r4 e''4-. | % 14
  r4 e''4-. r4 g''4-. | % 15
  r4 fis''4-.\! r4 d''4-. | % 16
  \break
  \mark \default g'4--\mf b'4-- d''4-- g''4-- | % 17
  g''4-- e''4-- b'4-- g'4-- | % 18
  g'4-- c''4-- e''4-- g''4-- | % 19
  fis''4-- d''4-- a'4-- fis'4-- | % 20
  g'4--\< b'4-- d''4-- g''4-- | % 21
  g''4-- e''4-- b'4-- g'4-- | % 22
  g'4-- c''4-- e''4-- g''4-- | % 23
  fis''4--\! d''4-- a'4-- fis'4-- | % 24
  \break
  \mark \default g''4-.\f d''2-- b''4-. | % 25
  g''4-. e''2-- b''4-. | % 26
  g''4-. e''2-- c'''4-. | % 27
  fis''4-. d''2-- a''4-. | % 28
  g''4-.\> d''2-- b''4-. | % 29
  g''4-. e''2-- c'''4-. | % 30
  fis''4-.^\markup { \italic "rit." } d''2-- a''4-. | % 31
  g''4-.\!\mp d''2-- b''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 10" number = "10" opus = "Play the sparkle on the off-beats, short and bright, exactly between the beats." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \major \tempo "Allegro moderato" 4 = 112 \mark \default fis''4-.\mf d''2-- a''4-. | % 1
  fis''4-. d''2-- a''4-. | % 2
  g''4-. d''2-- b''4-. | % 3
  g''4-. e''2-- b''4-. | % 4
  a''4-. e''2-- a'4-. | % 5
  fis''4-. d''2-- a''4-. | % 6
  a''4-. e''2-- a'4-. | % 7
  fis''4-. d''2-- a''4-. | % 8
  \break
  \key a \major \mark \default r4 e''4-.\mp r4 a''4-. | % 9
  r4 gis''4-. r4 e''4-. | % 10
  r4 d''4-. r4 fis''4-. | % 11
  r4 fis''4-. r4 d''4-. | % 12
  r4 e''4-.\< r4 a''4-. | % 13
  r4 fis''4-. r4 d''4-. | % 14
  r4 d''4-. r4 fis''4-. | % 15
  r4 a''4-.\! r4 e''4-. | % 16
  \break
  \key d \major \tempo "Più mosso" 4 = 120 \mark \default fis''4-.\mf d''2-- a''4-. | % 17
  fis''4-. d''2-- a''4-. | % 18
  a''4-. e''2-- a'4-. | % 19
  a''4-. e''2-- a'4-. | % 20
  fis''4-.\< d''2-- a''4-. | % 21
  g''4-. d''2-- b''4-. | % 22
  g''4-. e''2-- b''4-. | % 23
  a''4-.\! e''2-- a'4-. | % 24
  \break
  \mark \default g'4--\f b'4-- d''4-- g''4-- | % 25
  g''4-- e''4-- b'4-- g'4-- | % 26
  a'4-- cis''4-- e''4-- a''4-- | % 27
  fis''4-- d''4-- a'4-- fis'4-- | % 28
  g'4--\> b'4-- d''4-- g''4-- | % 29
  g''4-- e''4-- b'4-- g'4-- | % 30
  a'4--^\markup { \italic "rit." } cis''4-- e''4-- a''4-- | % 31
  fis''4--\!\mp d''4-- a'4-- fis'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 11" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 11" number = "11" opus = "Bright, accented notes that ring above the band; play the written figures exactly in time with the brass." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key f \minor \tempo "Moderato" 2 = 48 \mark \default f''4--\f r4 c''4-- r4 | % 1
  aes''4-- r4 f''4-- r4 | % 2
  g''4-- r4 e''4-- r4 | % 3
  c'''4-- r4 g''4-- r4 | % 4
  f''4-- r4 c''4-- r4 | % 5
  aes''4-- r4 f''4-- r4 | % 6
  g''4-- r4 e''4-- r4 | % 7
  aes''4-- r4 f''4-- r4 | % 8
  \break
  \key c \minor \mark \default g''4-.\mp ees''2-- c'''4-. | % 9
  g''4-. ees''2-- bes''4-. | % 10
  f''4-. d''2-- bes''4-. | % 11
  f''4-. d''2-- bes''4-. | % 12
  g''4-.\< ees''2-- c'''4-. | % 13
  f''4-. d''2-- bes''4-. | % 14
  g''4-. ees''2-- bes''4-. | % 15
  g''4-.\! ees''2-- c'''4-. | % 16
  \break
  \key f \minor \mark \default f'4--\f aes'4-- c''4-- f''4-- | % 17
  f''4-- des''4-- aes'4-- f'4-- | % 18
  f'4-- aes'4-- c''4-- f''4-- | % 19
  f''4-- c''4-- aes'4-- f'4-- | % 20
  aes'4--\< c''4-- ees''4-- aes''4-- | % 21
  aes''4-- ees''4-- c''4-- aes'4-- | % 22
  f'4-- bes'4-- des''4-- f''4-- | % 23
  g''4--\! e''4-- c''4-- g'4-- | % 24
  \break
  \mark \default r4 aes'4-.\ff r4 c''4-. | % 25
  r4 des''4-. r4 f''4-. | % 26
  r4 bes'4-. r4 ees''4-. | % 27
  aes'4-> c''4-. ees''4-. aes''4-. | % 28
  r4 aes'4-.\> r4 des''4-. | % 29
  r4 ees''4-. r4 g''4-. | % 30
  r4 c''4-.^\markup { \italic "rit." } r4 e''4-. | % 31
  f'4->\!\mp aes'4-. c''4-. f''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 12" number = "12" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key g \minor \tempo "Andante" 4 = 64 \mark \default g''2--\p d''2-- | % 1
  g''2-- bes''2-- | % 2
  f''2-- c''2-- | % 3
  f''2-- a''2-- | % 4
  g''2-- d''2-- | % 5
  g''2-- bes''2-- | % 6
  fis''2-- d''2-- | % 7
  g''2-- bes''2-- | % 8
  \break
  \key c \minor \mark \default r4 ees''4-.\mp r4 g''4-. | % 9
  r4 aes''4-. r4 ees''4-. | % 10
  r4 d''4-. r4 f''4-. | % 11
  r4 g''4-. r4 ees''4-. | % 12
  r4 c''4-.\< r4 f''4-. | % 13
  r4 g''4-. r4 d''4-. | % 14
  r4 ees''4-. r4 g''4-. | % 15
  r4 g''4-.\! r4 ees''4-. | % 16
  \break
  \key g \minor \tempo "Più mosso" 4 = 69 \mark \default g'4--\f bes'4-- d''4-- g''4-- | % 17
  g''4-- ees''4-- bes'4-- g'4-- | % 18
  g'4-- bes'4-- d''4-- g''4-- | % 19
  g''4-- d''4-- bes'4-- g'4-- | % 20
  g'4--\< c''4-- ees''4-- g''4-- | % 21
  g''4-- ees''4-- c''4-- g'4-- | % 22
  g'4-- c''4-- ees''4-- g''4-- | % 23
  fis''4--\! d''4-- a'4-- fis'4-- | % 24
  \break
  \mark \default fis''4--\mf r4 d''4-- r4 | % 25
  a''4-- r4 fis''4-- r4 | % 26
  g''4-- r4 d''4-- r4 | % 27
  bes''4-- r4 g''4-- r4 | % 28
  g''4--\> r4 ees''4-- r4 | % 29
  c'''4-- r4 g''4-- r4 | % 30
  fis''4--^\markup { \italic "rit." } r4 d''4-- r4 | % 31
  bes''4--\!\mp r4 g''4-- r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 13" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 13" number = "13" opus = "Gentle figures above the ground bass; fit them between the other lines and let each note ring." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Andante" 4 = 74 \mark \default g''2--\p ees''2-- | % 1
  g''2-- c'''2-- | % 2
  aes''2-- ees''2-- | % 3
  f''2-- bes''2-- | % 4
  g''2-- ees''2-- | % 5
  g''2-- c'''2-- | % 6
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
  g''4-. ees''2-- c'''4-. | % 26
  aes''4-. ees''2-- c'''4-. | % 27
  f''4-. d''2-- bes''4-. | % 28
  g''4-.\> ees''2-- bes''4-. | % 29
  g''4-. ees''2-- c'''4-. | % 30
  f''4-.^\markup { \italic "rit." } d''2-- bes''4-. | % 31
  g''4-.\!\mp ees''2-- bes''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 14" number = "14" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \minor \tempo "Straight eighths" 4 = 120 \mark \default g'8->\mf ees''8-. g'8-> ees''8-. g'8-> ees''8-. c''8-> ees''8-. | % 1
  bes'8-> g''8-. bes'8-> g''8-. bes'8-> g''8-. ees''8-> g''8-. | % 2
  f'8-> d''8-. f'8-> d''8-. f'8-> d''8-. bes'8-> d''8-. | % 3
  bes'8-> g''8-. bes'8-> g''8-. bes'8-> g''8-. ees''8-> g''8-. | % 4
  g'8-> d''8-. g'8-> d''8-. g'8-> d''8-. b'8-> d''8-. | % 5
  c''8-> g''8-. c''8-> g''8-. c''8-> g''8-. ees''8-> g''8-. | % 6
  g'8-> d''8-. g'8-> d''8-. g'8-> d''8-. b'8-> d''8-. | % 7
  c''8-> g''8-. c''8-> g''8-. c''8-> g''8-. ees''8-> g''8-. | % 8
  \break
  \key aes \major \mark \default g'8->\mp ees''8-. g'8-> ees''8-. g'8-> ees''8-. bes'8-> ees''8-. | % 9
  c''8-> aes''8-. c''8-> aes''8-. c''8-> aes''8-. ees''8-> aes''8-. | % 10
  f'8-> des''8-. f'8-> des''8-. f'8-> des''8-. aes'8-> des''8-. | % 11
  aes'8-> f''8-. aes'8-> f''8-. aes'8-> f''8-. des''8-> f''8-. | % 12
  aes'8->\< ees''8-. aes'8-> ees''8-. aes'8-> ees''8-. c''8-> ees''8-. | % 13
  aes'8-> f''8-. aes'8-> f''8-. aes'8-> f''8-. c''8-> f''8-. | % 14
  f'8-> des''8-. f'8-> des''8-. f'8-> des''8-. aes'8-> des''8-. | % 15
  c''8->\! aes''8-. c''8-> aes''8-. c''8-> aes''8-. ees''8-> aes''8-. | % 16
  \break
  \key c \minor \tempo "Più mosso" 4 = 129 \mark \default g'8->\f ees''8-. g'8-> ees''8-. g'8-> ees''8-. c''8-> ees''8-. | % 17
  bes'8-> g''8-. bes'8-> g''8-. bes'8-> g''8-. ees''8-> g''8-. | % 18
  f'8-> d''8-. f'8-> d''8-. f'8-> d''8-. bes'8-> d''8-. | % 19
  bes'8-> g''8-. bes'8-> g''8-. bes'8-> g''8-. ees''8-> g''8-. | % 20
  f'8->\< c''8-. f'8-> c''8-. f'8-> c''8-. aes'8-> c''8-. | % 21
  c''8-> g''8-. c''8-> g''8-. c''8-> g''8-. ees''8-> g''8-. | % 22
  f'8-> c''8-. f'8-> c''8-. f'8-> c''8-. aes'8-> c''8-. | % 23
  b'8->\! g''8-. b'8-> g''8-. b'8-> g''8-. d''8-> g''8-. | % 24
  \break
  \mark \default f'8->\ff c''8-. f'8-> c''8-. f'8-> c''8-. aes'8-> c''8-. | % 25
  aes'8-> f''8-. aes'8-> f''8-. aes'8-> f''8-. c''8-> f''8-. | % 26
  g'8-> d''8-. g'8-> d''8-. g'8-> d''8-. b'8-> d''8-. | % 27
  c''8-> g''8-. c''8-> g''8-. c''8-> g''8-. ees''8-> g''8-. | % 28
  aes'8->\> ees''8-. aes'8-> ees''8-. aes'8-> ees''8-. c''8-> ees''8-. | % 29
  aes'8-> f''8-. aes'8-> f''8-. aes'8-> f''8-. c''8-> f''8-. | % 30
  g'8->^\markup { \italic "rit." } d''8-. g'8-> d''8-. g'8-> d''8-. b'8-> d''8-. | % 31
  c''8->\!\mp g''8-. c''8-> g''8-. c''8-> g''8-. ees''8-> g''8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 15" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 15" number = "15" opus = "Play the written figures steadily over the entries; stay quiet enough that the tune is always heard." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \major \tempo "Moderato" 4 = 82 \mark \default fis''2--\mp d''2-- | % 1
  a''2-- a'2-- | % 2
  g''2-- d''2-- | % 3
  a''2-- a'2-- | % 4
  fis''2-- d''2-- | % 5
  a''2-- a'2-- | % 6
  g''2-- d''2-- | % 7
  a''2-- a'2-- | % 8
  \break
  \mark \default r4 d''4-. r4 fis''4-. | % 9
  r4 a''4-. r4 e''4-. | % 10
  r4 d''4-. r4 g''4-. | % 11
  r4 a''4-. r4 e''4-. | % 12
  r4 d''4-.\< r4 fis''4-. | % 13
  r4 a''4-. r4 e''4-. | % 14
  r4 d''4-. r4 g''4-. | % 15
  r4 a''4-.\! r4 e''4-. | % 16
  \break
  \mark \default fis'4--\mf a'4-- d''4-- fis''4-- | % 17
  a''4-- e''4-- cis''4-- a'4-- | % 18
  g'4-- b'4-- d''4-- g''4-- | % 19
  a''4-- e''4-- cis''4-- a'4-- | % 20
  fis'4--\< a'4-- d''4-- fis''4-- | % 21
  a''4-- e''4-- cis''4-- a'4-- | % 22
  g'4-- b'4-- d''4-- g''4-- | % 23
  a''4--\! e''4-- cis''4-- a'4-- | % 24
  \break
  \mark \default fis''4-.\f d''2-- a''4-. | % 25
  a''4-. e''2-- a'4-. | % 26
  g''4-. d''2-- b''4-. | % 27
  a''4-. e''2-- a'4-. | % 28
  fis''4-.\> d''2-- a''4-. | % 29
  g''4-. d''2-- b''4-. | % 30
  a''4-.^\markup { \italic "rit." } e''2-- a'4-. | % 31
  fis''4-.\!\mp d''2-- a''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 16" number = "16" opus = "Bright, short strokes on the off-beats, with an accent where marked. Keep the tempo exactly with the snare." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key a \major \tempo "Alla marcia" 4 = 106 \mark \default r8 cis''8-.\mf r8 e''8-. | % 1
  r8 d''8-. r8 fis''8-. | % 2
  r8 b'8-. r8 d''8-. | % 3
  gis'8-> b'8-. e''8-. gis''8-. | % 4
  r8 cis''8-. r8 e''8-. | % 5
  r8 d''8-. r8 fis''8-. | % 6
  r8 b'8-. r8 e''8-. | % 7
  a'8-> cis''8-. e''8-. a''8-. | % 8
  \break
  \key d \major \mark \default r8 a'8-.\f r8 d''8-. | % 9
  r8 e''8-. r8 g''8-. | % 10
  r8 cis''8-. r8 e''8-. | % 11
  fis'8-> a'8-. d''8-. fis''8-. | % 12
  r8 b'8-.\< r8 d''8-. | % 13
  r8 d''8-. r8 g''8-. | % 14
  r8 a'8-. r8 d''8-. | % 15
  fis'8->\! a'8-. d''8-. fis''8-. | % 16
  \break
  \key a \major \tempo "Più mosso" 4 = 114 \mark \default r8 cis''8-. r8 e''8-. | % 17
  r8 d''8-. r8 fis''8-. | % 18
  r8 cis''8-. r8 e''8-. | % 19
  fis'8-> a'8-. cis''8-. fis''8-. | % 20
  r8 a'8-.\< r8 d''8-. | % 21
  r8 e''8-. r8 gis''8-. | % 22
  r8 a'8-. r8 d''8-. | % 23
  gis'8->\! b'8-. e''8-. gis''8-. | % 24
  \break
  \mark \default r8 b'8-.\ff r8 e''8-. | % 25
  r8 e''8-. r8 a''8-. | % 26
  r8 a'8-. r8 cis''8-. | % 27
  fis'8-> a'8-. d''8-. fis''8-. | % 28
  r8 b'8-.\> r8 d''8-. | % 29
  r8 d''8-. r8 fis''8-. | % 30
  r8 b'8-.^\markup { \italic "rit." } r8 e''8-. | % 31
  a'8->\!\mp cis''8-. e''8-. a''8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 17" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 17" number = "17" opus = "Play the sparkle on the off-beats, short and bright, exactly between the beats." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Vivace" 4 = 108 \mark \default f''4-.\mf c''2-- a''4-. | % 1
  a''4-. e''2-- c'''4-. | % 2
  g''4-. d''2-- bes''4-. | % 3
  f''4-. d''2-- bes''4-. | % 4
  f''4-. c''2-- a''4-. | % 5
  g''4-. e''2-- c'''4-. | % 6
  g''4-. e''2-- c'''4-. | % 7
  f''4-. c''2-- a''4-. | % 8
  \break
  \key d \minor \mark \default r4 e''4-.\mp r4 a''4-. | % 9
  r4 f''4-. r4 d''4-. | % 10
  r4 d''4-. r4 g''4-. | % 11
  r4 a''4-. r4 e''4-. | % 12
  r4 d''4-.\< r4 f''4-. | % 13
  r4 g''4-. r4 d''4-. | % 14
  r4 d''4-. r4 f''4-. | % 15
  r4 f''4-.\! r4 d''4-. | % 16
  \break
  \key f \major \mark \default f''4-.\mf c''2-- a''4-. | % 17
  g''4-. e''2-- c'''4-. | % 18
  g''4-. e''2-- c'''4-. | % 19
  g''4-. e''2-- c'''4-. | % 20
  f''4-.\< d''2-- a''4-. | % 21
  f''4-. d''2-- a''4-. | % 22
  g''4-. d''2-- bes''4-. | % 23
  g''4-.\! e''2-- c'''4-. | % 24
  \break
  \mark \default f'4--\f a'4-- c''4-- f''4-- | % 25
  f''4-- c''4-- a'4-- f'4-- | % 26
  f'4-- bes'4-- d''4-- f''4-- | % 27
  g''4-- d''4-- bes'4-- g'4-- | % 28
  f'4--\> bes'4-- d''4-- f''4-- | % 29
  g''4-- d''4-- bes'4-- g'4-- | % 30
  g'4--^\markup { \italic "rit." } c''4-- e''4-- g''4-- | % 31
  f''4--\!\mp c''4-- a'4-- f'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 18" number = "18" opus = "Gentle figures above the ground bass; fit them between the other lines and let each note ring." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key bes \major \tempo "Adagio" 4 = 64 \mark \default f''2--\p d''4-- | % 1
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
  \tempo "Più mosso" 4 = 69 \mark \default f'4--\mf bes'4-- d''4-- | % 17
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
 } }

\bookpart {  \header { title = "No. 19" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 19" number = "19" opus = "Play the written figures steadily over the entries; stay quiet enough that the tune is always heard." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key b \minor \tempo "Allegro" 4 = 80 \mark \default fis''2--\mp d''2-- | % 1
  g''2-- b''2-- | % 2
  a''2-- e''2-- | % 3
  fis''2-- ais''2-- | % 4
  fis''2-- d''2-- | % 5
  g''2-- b''2-- | % 6
  a''2-- e''2-- | % 7
  fis''2-- ais''2-- | % 8
  \break
  \mark \default r4 d''4-. r4 fis''4-. | % 9
  r4 g''4-. r4 e''4-. | % 10
  r4 e''4-. r4 a''4-. | % 11
  r4 fis''4-. r4 cis''4-. | % 12
  r4 d''4-.\< r4 fis''4-. | % 13
  r4 g''4-. r4 e''4-. | % 14
  r4 e''4-. r4 a''4-. | % 15
  r4 fis''4-.\! r4 cis''4-. | % 16
  \break
  \mark \default fis'4--\mf b'4-- d''4-- fis''4-- | % 17
  g''4-- e''4-- b'4-- g'4-- | % 18
  a'4-- cis''4-- e''4-- a''4-- | % 19
  fis''4-- cis''4-- ais'4-- fis'4-- | % 20
  fis'4--\< b'4-- d''4-- fis''4-- | % 21
  g''4-- e''4-- b'4-- g'4-- | % 22
  a'4-- cis''4-- e''4-- a''4-- | % 23
  fis''4--\! cis''4-- ais'4-- fis'4-- | % 24
  \break
  \mark \default fis''4-.\f d''2-- b''4-. | % 25
  g''4-. e''2-- b''4-. | % 26
  a''4-. e''2-- cis'''4-. | % 27
  fis''4-. cis''2-- ais''4-. | % 28
  fis''4-.\> d''2-- b''4-. | % 29
  g''4-. e''2-- b''4-. | % 30
  fis''4-.^\markup { \italic "rit." } cis''2-- ais''4-. | % 31
  fis''4-.\!\mp d''2-- b''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 20" number = "20" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key aes \major \tempo "Tempo di valse" 4 = 108 \mark \default r4 c''4-.\mp ees''4-. | % 1
  r4 f'8-. aes'8-. des''8-. aes'8-. | % 2
  r4 bes'4-. des''4-. | % 3
  r4 g'8-. bes'8-. ees''8-. bes'8-. | % 4
  r4 c''4-. ees''4-. | % 5
  r4 f'8-. bes'8-. des''8-. bes'8-. | % 6
  r4 bes'4-. ees''4-. | % 7
  r4 aes'8-. c''8-. ees''8-. c''8-. | % 8
  \break
  \key ees \major \mark \default r4 bes'4-.\mf ees''4-. | % 9
  r4 g'8-. bes'8-. d''8-. bes'8-. | % 10
  r4 aes'4-. c''4-. | % 11
  r4 aes'8-. c''8-. ees''8-. c''8-. | % 12
  r4 bes'4-.\< ees''4-. | % 13
  r4 aes'8-. c''8-. ees''8-. c''8-. | % 14
  r4 bes'4-. ees''4-. | % 15
  r4 g'8-.\! bes'8-. ees''8-. bes'8-. | % 16
  \break
  \key aes \major \tempo "Più mosso" 4 = 116 \mark \default r4 c''4-.\f ees''4-. | % 17
  r4 f'8-. bes'8-. des''8-. bes'8-. | % 18
  r4 bes'4-. ees''4-. | % 19
  r4 aes'8-. c''8-. ees''8-. c''8-. | % 20
  r4 bes'4-.\< ees''4-. | % 21
  r4 aes'8-. c''8-. ees''8-. c''8-. | % 22
  r4 bes'4-. des''4-. | % 23
  r4 g'8-.\! bes'8-. ees''8-. bes'8-. | % 24
  \break
  \mark \default g''4--\mf r4 ees''4-- | % 25
  c'''4-- r4 aes''4-- | % 26
  f''4-- r4 c''4-- | % 27
  aes''4-- r4 f''4-- | % 28
  f''4--\> r4 des''4-- | % 29
  bes''4-- r4 f''4-- | % 30
  g''4--^\markup { \italic "rit." } r4 ees''4-- | % 31
  c'''4--\!\mp r4 aes''4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 21" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 21" number = "21" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key e \major \tempo "Driving rock" 4 = 120 \mark \default gis'8->\mf e''8-. gis'8-> e''8-. gis'8-> e''8-. b'8-> e''8-. | % 1
  b'8-> fis''8-. b'8-> fis''8-. b'8-> fis''8-. dis''8-> fis''8-. | % 2
  fis'8-> dis''8-. fis'8-> dis''8-. fis'8-> dis''8-. b'8-> dis''8-. | % 3
  a'8-> dis''8-. a'8-> dis''8-. a'8-> dis''8-. b'8-> dis''8-. | % 4
  gis'8-> e''8-. gis'8-> e''8-. gis'8-> e''8-. b'8-> e''8-. | % 5
  b'8-> fis''8-. b'8-> fis''8-. b'8-> fis''8-. dis''8-> fis''8-. | % 6
  fis'8-> b'8-. fis'8-> b'8-. fis'8-> b'8-. a'8-> b'8-. | % 7
  b'8-> gis''8-. b'8-> gis''8-. b'8-> gis''8-. e''8-> gis''8-. | % 8
  \break
  \mark \default fis'8->\mp dis''8-. fis'8-> dis''8-. fis'8-> dis''8-. b'8-> dis''8-. | % 9
  b'8-> gis''8-. b'8-> gis''8-. b'8-> gis''8-. e''8-> gis''8-. | % 10
  fis'8-> cis''8-. fis'8-> cis''8-. fis'8-> cis''8-. a'8-> cis''8-. | % 11
  a'8-> dis''8-. a'8-> dis''8-. a'8-> dis''8-. b'8-> dis''8-. | % 12
  gis'8->\< e''8-. gis'8-> e''8-. gis'8-> e''8-. b'8-> e''8-. | % 13
  cis''8-> a''8-. cis''8-> a''8-. cis''8-> a''8-. e''8-> a''8-. | % 14
  fis'8-> cis''8-. fis'8-> cis''8-. fis'8-> cis''8-. a'8-> cis''8-. | % 15
  b'8->\! fis''8-. b'8-> fis''8-. b'8-> fis''8-. dis''8-> fis''8-. | % 16
  \break
  \mark \default gis'8->\f e''8-. gis'8-> e''8-. gis'8-> e''8-. b'8-> e''8-. | % 17
  b'8-> fis''8-. b'8-> fis''8-. b'8-> fis''8-. dis''8-> fis''8-. | % 18
  fis'8-> dis''8-. fis'8-> dis''8-. fis'8-> dis''8-. b'8-> dis''8-. | % 19
  a'8-> dis''8-. a'8-> dis''8-. a'8-> dis''8-. b'8-> dis''8-. | % 20
  gis'8->\< e''8-. gis'8-> e''8-. gis'8-> e''8-. b'8-> e''8-. | % 21
  cis''8-> gis''8-. cis''8-> gis''8-. cis''8-> gis''8-. e''8-> gis''8-. | % 22
  fis'8-> cis''8-. fis'8-> cis''8-. fis'8-> cis''8-. a'8-> cis''8-. | % 23
  b'8->\! fis''8-. b'8-> fis''8-. b'8-> fis''8-. dis''8-> fis''8-. | % 24
  \break
  \key ges \major \mark \default ges'8->\ff ees''8-. ges'8-> ees''8-. ges'8-> ees''8-. ces''8-> ees''8-. | % 25
  ces''8-> aes''8-. ces''8-> aes''8-. ces''8-> aes''8-. ees''8-> aes''8-. | % 26
  f'8-> des''8-. f'8-> des''8-. f'8-> des''8-. aes'8-> des''8-. | % 27
  aes'8-> des''8-. aes'8-> des''8-. aes'8-> des''8-. ces''8-> des''8-. | % 28
  ges'8->\> ees''8-. ges'8-> ees''8-. ges'8-> ees''8-. bes'8-> ees''8-. | % 29
  ces''8-> aes''8-. ces''8-> aes''8-. ces''8-> aes''8-. ees''8-> aes''8-. | % 30
  f'8->^\markup { \italic "rit." } des''8-. f'8-> des''8-. f'8-> des''8-. aes'8-> des''8-. | % 31
  bes'8->\!\mp ges''8-. bes'8-> ges''8-. bes'8-> ges''8-. des''8-> ges''8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 22" number = "22" opus = "Single soft chimes, evenly spaced, like a music box; let each one ring before the next." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key f \major \tempo "Adagio" 4 = 50 \mark \default f''2--\pp c''4-- | % 1
  g''2-- c'''4-- | % 2
  g''2-- e''4-- | % 3
  e''2-- g''4-- | % 4
  f''2-- c''4-- | % 5
  g''2-- c'''4-- | % 6
  e''2-- c''4-- | % 7
  f''2-- a''4-- | % 8
  \break
  \key d \minor \mark \default r4 cis''4-.\p e''4-. | % 9
  r4 f'8-. a'8-. d''8-. a'8-. | % 10
  r4 bes'4-. d''4-. | % 11
  r4 g'8-. a'8-. cis''8-. a'8-. | % 12
  r4 a'4-.\< d''4-. | % 13
  r4 f'8-. bes'8-. d''8-. bes'8-. | % 14
  r4 bes'4-. d''4-. | % 15
  r4 f'8-.\! a'8-. d''8-. a'8-. | % 16
  \break
  \key f \major \tempo "Più mosso" 4 = 54 \mark \default r4 c''4-.\mp r4 | % 17
  r4 g''4-. r4 | % 18
  r4 e''4-. r4 | % 19
  r4 e''4-. r4 | % 20
  r4 c''4-.\< r4 | % 21
  r4 f''4-. r4 | % 22
  r4 d''4-. r4 | % 23
  r4 g''4-.\! r4 | % 24
  \break
  \mark \default e''2--\p c''4-- | % 25
  f''2-- a''4-- | % 26
  a''2-- e''4-- | % 27
  e''2-- g''4-- | % 28
  f''2--\> d''4-- | % 29
  g''2-- bes''4-- | % 30
  g''2--^\markup { \italic "rit." } e''4-- | % 31
  f''2--\!\mp a''4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 23" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 23" number = "23" opus = "Gentle figures above the ground bass; fit them between the other lines and let each note ring." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key bes \major \tempo "Moderato" 4 = 66 \mark \default f''2--\p d''4-- | % 1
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
\score { \header { piece = "No. 24" number = "24" opus = "Play the sparkle on the off-beats, short and bright, exactly between the beats." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Allegretto" 4 = 116 \mark \default g''4-.\mf ees''2-- bes''4-. | % 1
  aes''4-. ees''2-- c'''4-. | % 2
  f''4-. c''2-- aes''4-. | % 3
  f''4-. d''2-- bes''4-. | % 4
  g''4-. ees''2-- bes''4-. | % 5
  f''4-. c''2-- aes''4-. | % 6
  d''4-. bes'2-- f''4-. | % 7
  g''4-. ees''2-- bes''4-. | % 8
  \break
  \key g \major \mark \default r4 d''4-.\mp r4 g''4-. | % 9
  r4 a''4-. r4 e''4-. | % 10
  r4 c''4-. r4 d''4-. | % 11
  r4 g''4-. r4 d''4-. | % 12
  r4 c''4-.\< r4 d''4-. | % 13
  r4 g''4-. r4 e''4-. | % 14
  r4 e''4-. r4 g''4-. | % 15
  r4 g''4-.\! r4 d''4-. | % 16
  \break
  \key ees \major \tempo "Più mosso" 4 = 125 \mark \default g''4-.\mf ees''2-- bes''4-. | % 17
  f''4-. c''2-- aes''4-. | % 18
  d''4-. bes'2-- f''4-. | % 19
  g''4-. ees''2-- c'''4-. | % 20
  d''4-.\< bes'2-- f''4-. | % 21
  g''4-. ees''2-- bes''4-. | % 22
  f''4-. c''2-- aes''4-. | % 23
  f''4-.\! d''2-- bes''4-. | % 24
  \break
  \mark \default f'4--\f aes'4-- bes'4-- d''4-- | % 25
  g''4-- ees''4-- bes'4-- g'4-- | % 26
  g'4-- bes'4-- ees''4-- g''4-- | % 27
  aes''4-- ees''4-- c''4-- aes'4-- | % 28
  aes'4--\> c''4-- ees''4-- aes''4-- | % 29
  f''4-- c''4-- aes'4-- f'4-- | % 30
  f'4--^\markup { \italic "rit." } bes'4-- d''4-- f''4-- | % 31
  g''4--\!\mp ees''4-- bes'4-- g'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 25" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 25" number = "25" opus = "Play the written figures steadily over the entries; stay quiet enough that the tune is always heard." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key cis \minor \tempo "Allegro" 4 = 84 \mark \default gis''2--\mp e''2-- | % 1
  a''2-- cis'''2-- | % 2
  fis''2-- cis''2-- | % 3
  gis''2-- bis''2-- | % 4
  gis''2-- e''2-- | % 5
  a''2-- cis'''2-- | % 6
  fis''2-- cis''2-- | % 7
  gis''2-- bis''2-- | % 8
  \break
  \mark \default r4 e''4-. r4 gis''4-. | % 9
  r4 a''4-. r4 e''4-. | % 10
  r4 cis''4-. r4 fis''4-. | % 11
  r4 gis''4-. r4 dis''4-. | % 12
  r4 e''4-.\< r4 gis''4-. | % 13
  r4 a''4-. r4 e''4-. | % 14
  r4 cis''4-. r4 fis''4-. | % 15
  r4 gis''4-.\! r4 dis''4-. | % 16
  \break
  \mark \default gis'4--\mf cis''4-- e''4-- gis''4-- | % 17
  a''4-- e''4-- cis''4-- a'4-- | % 18
  fis'4-- a'4-- cis''4-- fis''4-- | % 19
  gis''4-- dis''4-- bis'4-- gis'4-- | % 20
  gis'4--\< cis''4-- e''4-- gis''4-- | % 21
  a''4-- e''4-- cis''4-- a'4-- | % 22
  fis'4-- a'4-- cis''4-- fis''4-- | % 23
  gis''4--\! dis''4-- bis'4-- gis'4-- | % 24
  \break
  \mark \default gis''4-.\f e''2-- cis'''4-. | % 25
  a''4-. e''2-- cis'''4-. | % 26
  fis''4-. cis''2-- a''4-. | % 27
  gis''4-. dis''2-- bis''4-. | % 28
  gis''4-.\> e''2-- cis'''4-. | % 29
  fis''4-. cis''2-- a''4-. | % 30
  gis''4-.^\markup { \italic "rit." } dis''2-- bis''4-. | % 31
  gis''4-.\!\mp e''2-- cis'''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 26" number = "26" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key des \major \tempo \markup { \bold "Swing!" \concat { "(" \note {8} #UP \note {8} #UP " = " \note {4} #UP \raise #1 \tiny "3" \note {8} #UP ")" } } 4 = 100 \mark \default r4. aes'8-.\mf r4. des''8-. | % 1
  r8 f'8-. r4. aes'8-. r8 des''8-. | % 2
  r4. des''8-. r8 bes'8-. r8 ees''8-. | % 3
  r4. aes'8-. r8 c''8-. ees''8-. c''8-. | % 4
  r4. aes'8-. r4. des''8-. | % 5
  r8 f'8-. r4. aes'8-. r8 des''8-. | % 6
  r4. ees''8-. r8 c''8-. r8 aes''8-. | % 7
  r4. aes'8-. r8 des''8-. f''8-. des''8-. | % 8
  \break
  \key ges \major \mark \default r4. bes'8-.\mp r4. des''8-. | % 9
  r8 ges'8-. r4. bes'8-. r8 ees''8-. | % 10
  r4. ees''8-. r8 ces''8-. r8 aes''8-. | % 11
  r4. aes'8-. r8 des''8-. f''8-. des''8-. | % 12
  r4. bes'8-.\< r4. des''8-. | % 13
  r8 f'8-. r4. aes'8-. r8 ces''8-. | % 14
  r4. des''8-. r8 bes'8-. r8 ges''8-. | % 15
  r4. bes'8-.\! r8 des''8-. ges''8-. des''8-. | % 16
  \break
  \key des \major \tempo "Più mosso" 4 = 108 \mark \default r4. aes'8-.\f r4. des''8-. | % 17
  r8 f'8-. r4. aes'8-. r8 des''8-. | % 18
  r4. ees''8-. r8 c''8-. r8 aes''8-. | % 19
  r4. aes'8-. r8 c''8-. ees''8-. c''8-. | % 20
  r4. bes'8-.\< r4. des''8-. | % 21
  r8 ges'8-. r4. bes'8-. r8 des''8-. | % 22
  r4. ees''8-. r8 bes'8-. r8 ges''8-. | % 23
  r4. c''8-.\! r8 ees''8-. aes''8-. ees''8-. | % 24
  \break
  \mark \default r4. aes'8-.\mf r4. des''8-. | % 25
  r8 f'8-. r4. bes'8-. r8 des''8-. | % 26
  r4. des''8-. r8 bes'8-. r8 ees''8-. | % 27
  r4. aes'8-. r8 c''8-. ees''8-. c''8-. | % 28
  r4. bes'8-.\> r4. des''8-. | % 29
  r8 ges'8-. r4. bes'8-. r8 ees''8-. | % 30
  r4. ees''8-.^\markup { \italic "rit." } r8 c''8-. r8 aes''8-. | % 31
  r4. aes'8-.\!\mp r8 des''8-. f''8-. des''8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 27" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 27" number = "27" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key bes \minor \tempo "Waltz" 4 = 104 \mark \default r4 bes'4-.\mp des''4-. | % 1
  r4 f'8-. bes'8-. des''8-. bes'8-. | % 2
  r4 bes'4-. des''4-. | % 3
  r4 ges'8-. bes'8-. ees''8-. bes'8-. | % 4
  r4 a'4-. c''4-. | % 5
  r4 f'8-. bes'8-. des''8-. bes'8-. | % 6
  r4 a'4-. c''4-. | % 7
  r4 f'8-. bes'8-. des''8-. bes'8-. | % 8
  \break
  \key ees \minor \mark \default r4 bes'4-.\mf ees''4-. | % 9
  r4 ges'8-. bes'8-. des''8-. bes'8-. | % 10
  r4 aes'4-. des''4-. | % 11
  r4 f'8-. aes'8-. des''8-. aes'8-. | % 12
  r4 bes'4-.\< des''4-. | % 13
  r4 aes'8-. ces''8-. ees''8-. ces''8-. | % 14
  r4 bes'4-. ees''4-. | % 15
  r4 ges'8-.\! bes'8-. ees''8-. bes'8-. | % 16
  \break
  \key bes \minor \mark \default r4 a'4-.\f c''4-. | % 17
  r4 f'8-. bes'8-. des''8-. bes'8-. | % 18
  r4 c''4-. ees''4-. | % 19
  r4 f'8-. aes'8-. des''8-. aes'8-. | % 20
  r4 c''4-.\< ees''4-. | % 21
  r4 f'8-. a'8-. c''8-. a'8-. | % 22
  r4 bes'4-. des''4-. | % 23
  r4 f'8-.\! a'8-. c''8-. a'8-. | % 24
  \break
  \mark \default ges''4--\mf r4 ees''4-- | % 25
  c'''4-- r4 aes''4-- | % 26
  ees''4-- r4 c''4-- | % 27
  bes''4-- r4 f''4-- | % 28
  ges''4--\> r4 des''4-- | % 29
  c'''4-- r4 aes''4-- | % 30
  ees''4--^\markup { \italic "rit." } r4 c''4-- | % 31
  bes''4--\!\mp r4 f''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 28" number = "28" opus = "Gentle figures above the ground bass; fit them between the other lines and let each note ring." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \minor \tempo "Andante" 4 = 66 \mark \default g''2--\p ees''2-- | % 1
  f''2-- aes''2-- | % 2
  f''2-- d''2-- | % 3
  g''2-- bes''2-- | % 4
  aes''2-- ees''2-- | % 5
  f''2-- aes''2-- | % 6
  g''2-- d''2-- | % 7
  g''2-- b''2-- | % 8
  \break
  \mark \default r4 ees''4-.\mp r4 g''4-. | % 9
  r4 f''4-. r4 c''4-. | % 10
  r4 d''4-. r4 f''4-. | % 11
  r4 g''4-. r4 ees''4-. | % 12
  r4 ees''4-.\< r4 aes''4-. | % 13
  r4 f''4-. r4 c''4-. | % 14
  r4 d''4-. r4 g''4-. | % 15
  r4 g''4-.\! r4 d''4-. | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default g'4--\mf c''4-- ees''4-- g''4-- | % 17
  f''4-- c''4-- aes'4-- f'4-- | % 18
  f'4-- bes'4-- d''4-- f''4-- | % 19
  g''4-- ees''4-- bes'4-- g'4-- | % 20
  aes'4--\< c''4-- ees''4-- aes''4-- | % 21
  f''4-- c''4-- aes'4-- f'4-- | % 22
  g'4-- b'4-- d''4-- g''4-- | % 23
  g''4--\! d''4-- b'4-- g'4-- | % 24
  \break
  \mark \default g''4-.\f ees''2-- c'''4-. | % 25
  f''4-. c''2-- aes''4-. | % 26
  f''4-. d''2-- bes''4-. | % 27
  g''4-. ees''2-- bes''4-. | % 28
  aes''4-.\> ees''2-- c'''4-. | % 29
  f''4-. c''2-- aes''4-. | % 30
  g''4-.^\markup { \italic "rit." } d''2-- b''4-. | % 31
  g''4-.\!\mp ees''2-- c'''4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 29" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 29" number = "29" opus = "Play the written figures steadily over the entries; stay quiet enough that the tune is always heard." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key aes \major \tempo "Allegretto" 4 = 92 \mark \default aes''2--\mp ees''2-- | % 1
  f''2-- aes''2-- | % 2
  f''2-- des''2-- | % 3
  g''2-- bes''2-- | % 4
  aes''2-- ees''2-- | % 5
  f''2-- aes''2-- | % 6
  f''2-- des''2-- | % 7
  g''2-- bes''2-- | % 8
  \break
  \mark \default r4 ees''4-. r4 aes''4-. | % 9
  r4 f''4-. r4 c''4-. | % 10
  r4 des''4-. r4 f''4-. | % 11
  r4 g''4-. r4 ees''4-. | % 12
  r4 ees''4-.\< r4 aes''4-. | % 13
  r4 f''4-. r4 c''4-. | % 14
  r4 des''4-. r4 f''4-. | % 15
  r4 g''4-.\! r4 ees''4-. | % 16
  \break
  \mark \default aes'4--\mf c''4-- ees''4-- aes''4-- | % 17
  f''4-- c''4-- aes'4-- f'4-- | % 18
  f'4-- aes'4-- des''4-- f''4-- | % 19
  g''4-- ees''4-- bes'4-- g'4-- | % 20
  aes'4--\< c''4-- ees''4-- aes''4-- | % 21
  f''4-- c''4-- aes'4-- f'4-- | % 22
  f'4-- aes'4-- des''4-- f''4-- | % 23
  g''4--\! ees''4-- bes'4-- g'4-- | % 24
  \break
  \mark \default aes''4-.\f ees''2-- c'''4-. | % 25
  f''4-. c''2-- aes''4-. | % 26
  f''4-. des''2-- aes''4-. | % 27
  g''4-. ees''2-- bes''4-. | % 28
  aes''4-.\> ees''2-- c'''4-. | % 29
  f''4-. des''2-- aes''4-. | % 30
  g''4-.^\markup { \italic "rit." } ees''2-- bes''4-. | % 31
  aes''4-.\!\mp ees''2-- c'''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 30" number = "30" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \minor \tempo "Andante" 4 = 76 \mark \default f''2--\p c''2-- | % 1
  f''2-- aes''2-- | % 2
  e''2-- c''2-- | % 3
  f''2-- aes''2-- | % 4
  f''2-- des''2-- | % 5
  f''2-- aes''2-- | % 6
  g''2-- e''2-- | % 7
  f''2-- aes''2-- | % 8
  \break
  \key aes \major \mark \default r4 ees''4-.\mp r4 aes''4-. | % 9
  r4 aes''4-. r4 ees''4-. | % 10
  r4 des''4-. r4 f''4-. | % 11
  r4 ees''4-. r4 des''4-. | % 12
  r4 ees''4-.\< r4 aes''4-. | % 13
  r4 f''4-. r4 des''4-. | % 14
  r4 des''4-. r4 f''4-. | % 15
  r4 aes''4-.\! r4 ees''4-. | % 16
  \break
  \key f \minor \tempo "Più mosso" 4 = 82 \mark \default f'4--\f aes'4-- c''4-- f''4-- | % 17
  f''4-- des''4-- aes'4-- f'4-- | % 18
  g'4-- bes'4-- c''4-- e''4-- | % 19
  f''4-- c''4-- aes'4-- f'4-- | % 20
  g'4--\< c''4-- e''4-- g''4-- | % 21
  f''4-- c''4-- aes'4-- f'4-- | % 22
  f'4-- bes'4-- des''4-- f''4-- | % 23
  g''4--\! e''4-- c''4-- g'4-- | % 24
  \break
  \mark \default g''4--\mf r4 e''4-- r4 | % 25
  g''4-- r4 e''4-- r4 | % 26
  f''4-- r4 c''4-- r4 | % 27
  aes''4-- r4 f''4-- r4 | % 28
  f''4--\> r4 des''4-- r4 | % 29
  bes''4-- r4 g''4-- r4 | % 30
  e''4--^\markup { \italic "rit." } r4 c''4-- r4 | % 31
  aes''4--\!\mp r4 f''4-- r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 31" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 31" number = "31" opus = "Play the sparkle on the off-beats, short and bright, exactly between the beats." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key gis \minor \tempo "Allegro moderato" 4 = 112 \mark \default gis''4-.\mf dis''2-- b''4-. | % 1
  gis''4-. e''2-- b''4-. | % 2
  fisis''4-. dis''2-- ais''4-. | % 3
  dis''4-. cis''2-- fisis''4-. | % 4
  gis''4-. dis''2-- b''4-. | % 5
  gis''4-. e''2-- b''4-. | % 6
  dis''4-. cis''2-- fisis''4-. | % 7
  gis''4-. dis''2-- b''4-. | % 8
  \break
  \mark \default r4 e''4-.\mp r4 gis''4-. | % 9
  r4 fis''4-. r4 dis''4-. | % 10
  r4 cis''4-. r4 fis''4-. | % 11
  r4 gis''4-. r4 e''4-. | % 12
  r4 dis''4-.\< r4 gis''4-. | % 13
  r4 dis''4-. r4 cis''4-. | % 14
  r4 e''4-. r4 gis''4-. | % 15
  r4 fisis''4-.\! r4 dis''4-. | % 16
  \break
  \key aes \minor \mark \default aes''4-.\mf ees''2-- ces'''4-. | % 17
  aes''4-. fes''2-- ces'''4-. | % 18
  g''4-. ees''2-- bes''4-. | % 19
  aes''4-. ees''2-- ces'''4-. | % 20
  aes''4-.\< fes''2-- ces'''4-. | % 21
  ees''4-. des''2-- g''4-. | % 22
  aes''4-. fes''2-- ces'''4-. | % 23
  g''4-.\! ees''2-- bes''4-. | % 24
  \break
  \mark \default g'4--\f bes'4-- ees''4-- g''4-- | % 25
  ees''4-- des''4-- bes'4-- g'4-- | % 26
  aes'4-- ces''4-- ees''4-- aes''4-- | % 27
  aes''4-- fes''4-- ces''4-- aes'4-- | % 28
  aes'4--\> ces''4-- fes''4-- aes''4-- | % 29
  ges''4-- des''4-- bes'4-- ges'4-- | % 30
  g'4--^\markup { \italic "rit." } bes'4-- des''4-- ees''4-- | % 31
  aes''4--\!\mp ees''4-- ces''4-- aes'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 32" number = "32" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 12/8 \key ges \major \tempo "Allegretto" 4. = 40 \mark \default ges'8->\mf bes'8-. des''8-. bes'8-> des''8-. bes'8-. r2. | % 1
  ges'8-> bes'8-. des''8-. bes'8-> des''8-. bes'8-. r2. | % 2
  aes'8-> ces''8-. ees''8-. ces''8-> ees''8-. ces''8-. r2. | % 3
  f'8-> aes'8-. ces''8-. des''8-> ces''8-. aes'8-. r2. | % 4
  ges'8-> bes'8-. des''8-. bes'8-> des''8-. bes'8-. r2. | % 5
  f'8-> aes'8-. des''8-. aes'8-> des''8-. aes'8-. r2. | % 6
  f'8-> aes'8-. ces''8-. aes'8-> ces''8-. aes'8-. r2. | % 7
  ges'8-> bes'8-. des''8-. ges''8-> des''8-. bes'8-. r2. | % 8
  \break
  \mark \default f''4--\mp r4 des''4-- r2. | % 9
  bes''4-- r4 ges''4-- r2. | % 10
  aes''4-- r4 ees''4-- r2. | % 11
  f''4-- r4 des''4-- r2. | % 12
  ges''4--\< r4 des''4-- r2. | % 13
  ces'''4-- r4 ges''4-- r2. | % 14
  ges''4-- r4 des''4-- r2. | % 15
  aes''4--\! r4 f''4-- r2. | % 16
  \break
  \key fis \major \tempo "Più mosso" 4. = 43 \mark \default fis'8->\f ais'8-. cis''8-. ais'8-> cis''8-. ais'8-. r2. | % 17
  fis'8-> ais'8-. cis''8-. ais'8-> cis''8-. ais'8-. r2. | % 18
  eis'8-> gis'8-. cis''8-. gis'8-> cis''8-. gis'8-. r2. | % 19
  eis'8-> gis'8-. b'8-. cis''8-> b'8-. gis'8-. r2. | % 20
  fis'8->\< ais'8-. dis''8-. ais'8-> dis''8-. ais'8-. r2. | % 21
  fis'8-> b'8-. dis''8-. b'8-> dis''8-. b'8-. r2. | % 22
  gis'8-> b'8-. dis''8-. b'8-> dis''8-. b'8-. r2. | % 23
  eis'8->\! gis'8-. cis''8-. eis''8-> cis''8-. gis'8-. r2. | % 24
  \break
  \mark \default eis'8->\mf gis'8-. b'8-. gis'8-> b'8-. gis'8-. r2. | % 25
  eis'8-> gis'8-. b'8-. gis'8-> b'8-. gis'8-. r2. | % 26
  fis'8-> ais'8-. cis''8-. ais'8-> cis''8-. ais'8-. r2. | % 27
  eis'8-> gis'8-. b'8-. cis''8-> b'8-. gis'8-. r2. | % 28
  fis'8->\> ais'8-. dis''8-. ais'8-> dis''8-. ais'8-. r2. | % 29
  gis'8-> b'8-. dis''8-. b'8-> dis''8-. b'8-. r2. | % 30
  eis'8->^\markup { \italic "rit." } gis'8-. cis''8-. gis'8-> cis''8-. gis'8-. r2. | % 31
  fis'8->\!\mp ais'8-. cis''8-. fis''8-> cis''8-. ais'8-. r2. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 33" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 33" number = "33" opus = "Gentle figures above the ground bass; fit them between the other lines and let each note ring." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \minor \tempo "Adagio" 4 = 76 \mark \default ges''2--\p ees''2-- | % 1
  aes''2-- ces'''2-- | % 2
  f''2-- des''2-- | % 3
  ges''2-- bes''2-- | % 4
  ges''2-- ees''2-- | % 5
  aes''2-- ces'''2-- | % 6
  f''2-- d''2-- | % 7
  f''2-- bes''2-- | % 8
  \break
  \mark \default r4 ees''4-.\mp r4 ges''4-. | % 9
  r4 aes''4-. r4 ees''4-. | % 10
  r4 des''4-. r4 f''4-. | % 11
  r4 ges''4-. r4 des''4-. | % 12
  r4 ees''4-.\< r4 ges''4-. | % 13
  r4 aes''4-. r4 ees''4-. | % 14
  r4 d''4-. r4 f''4-. | % 15
  r4 f''4-.\! r4 d''4-. | % 16
  \break
  \mark \default ges'4--\mf bes'4-- ees''4-- ges''4-- | % 17
  aes''4-- ees''4-- ces''4-- aes'4-- | % 18
  f'4-- aes'4-- des''4-- f''4-- | % 19
  ges''4-- des''4-- bes'4-- ges'4-- | % 20
  ges'4--\< ces''4-- ees''4-- ges''4-- | % 21
  aes''4-- ees''4-- ces''4-- aes'4-- | % 22
  f'4-- bes'4-- d''4-- f''4-- | % 23
  f''4--\! d''4-- bes'4-- f'4-- | % 24
  \break
  \mark \default ges''4-.\f ees''2-- bes''4-. | % 25
  aes''4-. ees''2-- ces'''4-. | % 26
  f''4-. des''2-- aes''4-. | % 27
  ges''4-. des''2-- bes''4-. | % 28
  ges''4-.\> ees''2-- ces'''4-. | % 29
  aes''4-. ees''2-- ces'''4-. | % 30
  f''4-.^\markup { \italic "rit." } d''2-- bes''4-. | % 31
  ges''4-.\!\mp ees''2-- bes''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 34" number = "34" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key fis \minor \tempo "Moderato waltz" 4 = 132 \mark \default r4 a'4-.\mp cis''4-. | % 1
  r4 fis'8-. a'8-. d''8-. a'8-. | % 2
  r4 b'4-. d''4-. | % 3
  r4 eis'8-. gis'8-. b'8-. gis'8-. | % 4
  r4 a'4-. cis''4-. | % 5
  r4 fis'8-. a'8-. d''8-. a'8-. | % 6
  r4 gis'4-. cis''4-. | % 7
  r4 fis'8-. a'8-. cis''8-. a'8-. | % 8
  \break
  \key d \major \mark \default r4 a'4-.\mf d''4-. | % 9
  r4 fis'8-. b'8-. d''8-. b'8-. | % 10
  r4 b'4-. e''4-. | % 11
  r4 a'8-. cis''8-. e''8-. cis''8-. | % 12
  r4 a'4-.\< d''4-. | % 13
  r4 g'8-. b'8-. d''8-. b'8-. | % 14
  r4 b'4-. d''4-. | % 15
  r4 fis'8-.\! a'8-. d''8-. a'8-. | % 16
  \break
  \key fis \minor \tempo "Più mosso" 4 = 142 \mark \default r4 a'4-.\f cis''4-. | % 17
  r4 fis'8-. a'8-. d''8-. a'8-. | % 18
  r4 gis'4-. b'4-. | % 19
  r4 fis'8-. a'8-. cis''8-. a'8-. | % 20
  r4 a'4-.\< d''4-. | % 21
  r4 fis'8-. b'8-. d''8-. b'8-. | % 22
  r4 b'4-. d''4-. | % 23
  r4 eis'8-.\! gis'8-. cis''8-. gis'8-. | % 24
  \break
  \mark \default eis''4--\mf r4 cis''4-- | % 25
  eis''4-- r4 cis''4-- | % 26
  fis''4-- r4 cis''4-- | % 27
  a''4-- r4 fis''4-- | % 28
  fis''4--\> r4 d''4-- | % 29
  b''4-- r4 gis''4-- | % 30
  cis''4--^\markup { \italic "rit." } r4 b'4-- | % 31
  a''4--\!\mp r4 fis''4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 35" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 35" number = "35" opus = "Play the written figures steadily over the entries; stay quiet enough that the tune is always heard." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key des \major \tempo "Allegretto" 4 = 96 \mark \default f''2--\mp des''2-- | % 1
  aes''2-- c'''2-- | % 2
  f''2-- des''2-- | % 3
  ges''2-- bes''2-- | % 4
  f''2-- des''2-- | % 5
  aes''2-- c'''2-- | % 6
  f''2-- des''2-- | % 7
  ges''2-- bes''2-- | % 8
  \break
  \mark \default r4 des''4-. r4 f''4-. | % 9
  r4 aes''4-. r4 ees''4-. | % 10
  r4 des''4-. r4 f''4-. | % 11
  r4 ges''4-. r4 des''4-. | % 12
  r4 des''4-.\< r4 f''4-. | % 13
  r4 aes''4-. r4 ees''4-. | % 14
  r4 des''4-. r4 f''4-. | % 15
  r4 ges''4-.\! r4 des''4-. | % 16
  \break
  \mark \default f'4--\mf aes'4-- des''4-- f''4-- | % 17
  aes''4-- ees''4-- c''4-- aes'4-- | % 18
  f'4-- bes'4-- des''4-- f''4-- | % 19
  ges''4-- des''4-- bes'4-- ges'4-- | % 20
  f'4--\< aes'4-- des''4-- f''4-- | % 21
  aes''4-- ees''4-- c''4-- aes'4-- | % 22
  f'4-- bes'4-- des''4-- f''4-- | % 23
  ges''4--\! des''4-- bes'4-- ges'4-- | % 24
  \break
  \mark \default f''4-.\f des''2-- aes''4-. | % 25
  aes''4-. ees''2-- c'''4-. | % 26
  f''4-. des''2-- bes''4-. | % 27
  ges''4-. des''2-- bes''4-. | % 28
  f''4-.\> des''2-- aes''4-. | % 29
  ges''4-. des''2-- bes''4-. | % 30
  aes''4-.^\markup { \italic "rit." } ees''2-- c'''4-. | % 31
  f''4-.\!\mp des''2-- aes''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 36" number = "36" opus = "Bright, accented notes that ring above the band; play the written figures exactly in time with the brass." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key bes \minor \tempo "Maestoso" 2 = 50 \mark \default f''4--\f r4 des''4-- r4 | % 1
  bes''4-- r4 ges''4-- r4 | % 2
  ges''4-- r4 ees''4-- r4 | % 3
  f''4-- r4 ees''4-- r4 | % 4
  f''4-- r4 des''4-- r4 | % 5
  bes''4-- r4 ges''4-- r4 | % 6
  f''4-- r4 c''4-- r4 | % 7
  bes''4-- r4 f''4-- r4 | % 8
  \break
  \mark \default ges''4-.\mp des''2-- bes''4-. | % 9
  f''4-. c''2-- a''4-. | % 10
  ees''4-. c''2-- f''4-. | % 11
  f''4-. des''2-- bes''4-. | % 12
  f''4-.\< des''2-- bes''4-. | % 13
  ges''4-. ees''2-- bes''4-. | % 14
  f''4-. des''2-- bes''4-. | % 15
  f''4-.\! c''2-- a''4-. | % 16
  \break
  \key ais \minor \tempo "Più mosso" 2 = 54 \mark \default eis'4--\f ais'4-- cis''4-- eis''4-- | % 17
  gis''4-- dis''4-- bis'4-- gis'4-- | % 18
  eis'4-- gis'4-- cis''4-- eis''4-- | % 19
  fis''4-- cis''4-- ais'4-- fis'4-- | % 20
  fis'4--\< ais'4-- dis''4-- fis''4-- | % 21
  dis''4-- bis'4-- gisis'4-- eis'4-- | % 22
  fis'4-- ais'4-- cis''4-- fis''4-- | % 23
  eis''4--\! bis'4-- gisis'4-- eis'4-- | % 24
  \break
  \mark \default r4 ais'4-.\ff r4 cis''4-. | % 25
  r4 cis''4-. r4 eis''4-. | % 26
  r4 gisis'4-. r4 bis'4-. | % 27
  eis'4-> gisis'4-. bis'4-. dis''4-. | % 28
  r4 ais'4-.\> r4 cis''4-. | % 29
  r4 dis''4-. r4 gis''4-. | % 30
  r4 gisis'4-.^\markup { \italic "rit." } r4 bis'4-. | % 31
  eis'4->\!\mp ais'4-. cis''4-. eis''4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 37" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 37" number = "37" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key b \major \tempo "Adagio" 4 = 60 \mark \default fis''2--\p dis''2-- | % 1
  fis''2-- b''2-- | % 2
  gis''2-- e''2-- | % 3
  gis''2-- b''2-- | % 4
  fis''2-- dis''2-- | % 5
  fis''2-- b''2-- | % 6
  fis''2-- cis''2-- | % 7
  fis''2-- b''2-- | % 8
  \break
  \mark \default r4 dis''4-.\mp r4 fis''4-. | % 9
  r4 gis''4-. r4 dis''4-. | % 10
  r4 e''4-. r4 gis''4-. | % 11
  r4 fis''4-. r4 cis''4-. | % 12
  r4 dis''4-.\< r4 fis''4-. | % 13
  r4 e''4-. r4 cis''4-. | % 14
  r4 dis''4-. r4 fis''4-. | % 15
  r4 fis''4-.\! r4 cis''4-. | % 16
  \break
  \key ces \major \mark \default ges'4--\f ces''4-- ees''4-- ges''4-- | % 17
  ges''4-- ees''4-- ces''4-- ges'4-- | % 18
  ges'4-- ces''4-- ees''4-- ges''4-- | % 19
  ges''4-- des''4-- bes'4-- ges'4-- | % 20
  ges'4--\< bes'4-- des''4-- ges''4-- | % 21
  fes''4-- des''4-- bes'4-- ges'4-- | % 22
  aes'4-- ces''4-- fes''4-- aes''4-- | % 23
  ges''4--\! des''4-- bes'4-- ges'4-- | % 24
  \break
  \mark \default ges''4--\mf r4 ees''4-- r4 | % 25
  ces'''4-- r4 ges''4-- r4 | % 26
  ges''4-- r4 des''4-- r4 | % 27
  ges''4-- r4 fes''4-- r4 | % 28
  aes''4--\> r4 ees''4-- r4 | % 29
  des'''4-- r4 aes''4-- r4 | % 30
  ges''4--^\markup { \italic "rit." } r4 des''4-- r4 | % 31
  ces'''4--\!\mp r4 ges''4-- r4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 38" number = "38" opus = "Gentle figures above the ground bass; fit them between the other lines and let each note ring." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key e \major \tempo "Moderato" 4 = 58 \mark \default gis''2--\p e''2-- r4 | % 1
  a''2-- cis'''2-- r4 | % 2
  gis''2-- e''2-- r4 | % 3
  fis''2-- b''2-- r4 | % 4
  gis''2-- e''2-- r4 | % 5
  a''2-- cis'''2-- r4 | % 6
  fis''2-- cis''2-- r4 | % 7
  fis''2-- b''2-- r4 | % 8
  \break
  \mark \default gis'4--\mp b'4-- e''4-- gis''4-- b''4-- | % 9
  a''4-- e''4-- cis''4-- a'4-- cis'''4-- | % 10
  gis'4-- cis''4-- e''4-- gis''4-- cis'''4-- | % 11
  fis''4-- dis''4-- b'4-- fis'4-- b''4-- | % 12
  gis'4--\< b'4-- e''4-- gis''4-- b''4-- | % 13
  a''4-- e''4-- cis''4-- a'4-- cis'''4-- | % 14
  fis'4-- a'4-- cis''4-- fis''4-- a''4-- | % 15
  fis''4--\! dis''4-- b'4-- fis'4-- b''4-- | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default gis'4--\mf b'4-- e''4-- gis''4-- b''4-- | % 17
  a''4-- e''4-- cis''4-- a'4-- cis'''4-- | % 18
  gis'4-- cis''4-- e''4-- gis''4-- cis'''4-- | % 19
  fis''4-- dis''4-- b'4-- fis'4-- b''4-- | % 20
  gis'4--\< b'4-- e''4-- gis''4-- b''4-- | % 21
  a''4-- e''4-- cis''4-- a'4-- cis'''4-- | % 22
  fis'4-- a'4-- cis''4-- fis''4-- a''4-- | % 23
  fis''4--\! dis''4-- b'4-- fis'4-- b''4-- | % 24
  \break
  \mark \default gis'4--\f b'4-- e''4-- gis''4-- b''4-- | % 25
  a''4-- e''4-- cis''4-- a'4-- cis'''4-- | % 26
  gis'4-- cis''4-- e''4-- gis''4-- cis'''4-- | % 27
  fis''4-- dis''4-- b'4-- fis'4-- b''4-- | % 28
  gis'4--\> b'4-- e''4-- gis''4-- b''4-- | % 29
  a''4-- e''4-- cis''4-- a'4-- cis'''4-- | % 30
  fis'4--^\markup { \italic "rit." } b'4-- dis''4-- fis''4-- b''4-- | % 31
  gis''4--\!\mp e''4-- b'4-- gis'4-- b''4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 39" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 39" number = "39" opus = "Play the written figures steadily over the entries; stay quiet enough that the tune is always heard." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key aes \major \tempo "Moderato" 4 = 94 \mark \default aes''2--\mp ees''2-- | % 1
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
  \mark \default aes''4-.\f ees''2-- c'''4-. | % 25
  g''4-. ees''2-- bes''4-. | % 26
  f''4-. des''2-- aes''4-. | % 27
  g''4-. ees''2-- bes''4-. | % 28
  aes''4-.\> ees''2-- c'''4-. | % 29
  f''4-. des''2-- aes''4-. | % 30
  g''4-.^\markup { \italic "rit." } ees''2-- bes''4-. | % 31
  aes''4-.\!\mp ees''2-- c'''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 40" number = "40" opus = "Single soft chimes, evenly spaced, like a music box; let each one ring before the next." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key ees \major \tempo "Adagio" 4 = 52 \mark \default g''2--\pp ees''4-- | % 1
  f''2-- aes''4-- | % 2
  d''2-- bes'4-- | % 3
  g''2-- bes''4-- | % 4
  g''2-- ees''4-- | % 5
  f''2-- aes''4-- | % 6
  f''2-- d''4-- | % 7
  g''2-- bes''4-- | % 8
  \break
  \key bes \major \mark \default r4 bes'4-.\p d''4-. | % 9
  r4 g'8-. bes'8-. ees''8-. bes'8-. | % 10
  r4 c''4-. ees''4-. | % 11
  r4 f'8-. a'8-. c''8-. a'8-. | % 12
  r4 bes'4-.\< d''4-. | % 13
  r4 g'8-. bes'8-. ees''8-. bes'8-. | % 14
  r4 bes'4-. d''4-. | % 15
  r4 f'8-.\! bes'8-. d''8-. bes'8-. | % 16
  \break
  \key ees \major \tempo "Più mosso" 4 = 56 \mark \default r4 ees''4-.\mp r4 | % 17
  r4 f''4-. r4 | % 18
  r4 bes'4-. r4 | % 19
  r4 g''4-. r4 | % 20
  r4 ees''4-.\< r4 | % 21
  r4 g''4-. r4 | % 22
  r4 c''4-. r4 | % 23
  r4 f''4-.\! r4 | % 24
  \break
  \mark \default d''2--\p bes'4-- | % 25
  g''2-- bes''4-- | % 26
  f''2-- d''4-- | % 27
  d''2-- f''4-- | % 28
  g''2--\> ees''4-- | % 29
  f''2-- aes''4-- | % 30
  f''2--^\markup { \italic "rit." } d''4-- | % 31
  g''2--\!\mp bes''4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 41" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 41" number = "41" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key ges \major \tempo "Tempo di valse" 4 = 120 \mark \default r4 bes'4-.\mp des''4-. | % 1
  r4 ges'8-. bes'8-. ees''8-. bes'8-. | % 2
  r4 ces''4-. ees''4-. | % 3
  r4 f'8-. aes'8-. ces''8-. aes'8-. | % 4
  r4 bes'4-. des''4-. | % 5
  r4 ges'8-. bes'8-. des''8-. bes'8-. | % 6
  r4 aes'4-. ces''4-. | % 7
  r4 ges'8-. bes'8-. des''8-. bes'8-. | % 8
  \break
  \mark \default r4 bes'4-.\mf des''4-. | % 9
  r4 ges'8-. bes'8-. des''8-. bes'8-. | % 10
  r4 ces''4-. ees''4-. | % 11
  r4 f'8-. aes'8-. ces''8-. aes'8-. | % 12
  r4 bes'4-.\< des''4-. | % 13
  r4 ges'8-. ces''8-. ees''8-. ces''8-. | % 14
  r4 ces''4-. ees''4-. | % 15
  r4 f'8-.\! aes'8-. des''8-. aes'8-. | % 16
  \break
  \key fis \major \mark \default r4 ais'4-.\f cis''4-. | % 17
  r4 fis'8-. ais'8-. cis''8-. ais'8-. | % 18
  r4 gis'4-. b'4-. | % 19
  r4 fis'8-. ais'8-. cis''8-. ais'8-. | % 20
  r4 gis'4-.\< cis''4-. | % 21
  r4 fis'8-. ais'8-. cis''8-. ais'8-. | % 22
  r4 b'4-. dis''4-. | % 23
  r4 eis'8-.\! gis'8-. cis''8-. gis'8-. | % 24
  \break
  \mark \default eis''4--\mf r4 cis''4-- | % 25
  eis''4-- r4 cis''4-- | % 26
  fis''4-- r4 cis''4-- | % 27
  ais''4-- r4 fis''4-- | % 28
  fis''4--\> r4 dis''4-- | % 29
  b''4-- r4 gis''4-- | % 30
  eis''4--^\markup { \italic "rit." } r4 cis''4-- | % 31
  ais''4--\!\mp r4 fis''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 42" number = "42" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \minor \tempo "Allegretto" 4 = 88 \mark \default r4 ees''4-.\mf r4 ges''4-. | % 1
  r4 d''4-. r4 bes'4-. | % 2
  r4 ees''4-. r4 ges''4-. | % 3
  r4 f''4-. r4 d''4-. | % 4
  r4 ees''4-. r4 ges''4-. | % 5
  r4 aes''4-. r4 ees''4-. | % 6
  r4 d''4-. r4 f''4-. | % 7
  r4 ges''4-. r4 ees''4-. | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 88 \mark \default r4 aes'4-.\mp bes'4-. | % 9
  r4 ges'8-. ces''8-. ees''8-. ces''8-. | % 10
  r4 ces''4-. ees''4-. | % 11
  r4 f'8-. aes'8-. bes'8-. aes'8-. | % 12
  r4 bes'4-.\< ees''4-. | % 13
  r4 aes'8-. ces''8-. ees''8-. ces''8-. | % 14
  r4 bes'4-. ees''4-. | % 15
  r4 f'8-.\! bes'8-. d''8-. bes'8-. | % 16
  \break
  \time 4/4 \key dis \minor \tempo "Più mosso" 4 = 95 \mark \default fis'4--\mf ais'4-- dis''4-- fis''4-- | % 17
  eis''4-- cis''4-- gis'4-- eis'4-- | % 18
  fis'4-- ais'4-- cis''4-- fis''4-- | % 19
  gis''4-- dis''4-- b'4-- gis'4-- | % 20
  fis'4--\< ais'4-- dis''4-- fis''4-- | % 21
  fis''4-- cis''4-- ais'4-- fis'4-- | % 22
  gis'4-- b'4-- dis''4-- gis''4-- | % 23
  eis''4--\! cisis''4-- ais'4-- eis'4-- | % 24
  \break
  \mark \default cisis''2--\f ais'2-- | % 25
  fis''2-- ais''2-- | % 26
  cisis''2-- ais'2-- | % 27
  cisis''2-- eis''2-- | % 28
  fis''2--\> dis''2-- | % 29
  eis''2-- gis''2-- | % 30
  cisis''2--^\markup { \italic "rit." } ais'2-- | % 31
  fis''2--\!\mp ais''2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 43" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 43" number = "43" opus = "Gentle figures above the ground bass; fit them between the other lines and let each note ring." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key e \major \tempo "Andante" 4 = 76 \mark \default gis''2--\p e''4-- | % 1
  fis''2-- b''4-- | % 2
  gis''2-- e''4-- | % 3
  gis''2-- b''4-- | % 4
  a''2-- e''4-- | % 5
  gis''2-- b''4-- | % 6
  a''2-- e''4-- | % 7
  fis''2-- b''4-- | % 8
  \break
  \mark \default gis'4--\mp b'4-- e''4-- | % 9
  fis''4-- dis''4-- b'4-- | % 10
  gis'4-- cis''4-- e''4-- | % 11
  gis''4-- dis''4-- b'4-- | % 12
  a'4--\< cis''4-- e''4-- | % 13
  gis''4-- e''4-- b'4-- | % 14
  a'4-- cis''4-- e''4-- | % 15
  fis''4--\! dis''4-- b'4-- | % 16
  \break
  \mark \default gis'4--\mf b'4-- e''4-- | % 17
  fis''4-- dis''4-- b'4-- | % 18
  gis'4-- cis''4-- e''4-- | % 19
  gis''4-- dis''4-- b'4-- | % 20
  a'4--\< cis''4-- e''4-- | % 21
  gis''4-- e''4-- b'4-- | % 22
  a'4-- cis''4-- e''4-- | % 23
  fis''4--\! dis''4-- b'4-- | % 24
  \break
  \mark \default gis'4--\f b'4-- e''4-- | % 25
  fis''4-- dis''4-- b'4-- | % 26
  gis'4-- cis''4-- e''4-- | % 27
  gis''4-- dis''4-- b'4-- | % 28
  a'4--\> cis''4-- e''4-- | % 29
  gis''4-- e''4-- b'4-- | % 30
  fis'4--^\markup { \italic "rit." } b'4-- dis''4-- | % 31
  gis''4--\!\mp e''4-- b'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 44" number = "44" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key bes \major \tempo "Moderato" 4 = 72 \mark \default f''2--\p d''2-- r4 | % 1
  g''2-- bes''2-- r4 | % 2
  g''2-- ees''2-- r4 | % 3
  f''2-- a''2-- r4 | % 4
  f''2-- d''2-- r4 | % 5
  g''2-- bes''2-- r4 | % 6
  f''2-- c''2-- r4 | % 7
  f''2-- bes''2-- r4 | % 8
  \break
  \key d \major \mark \default r4 d''4-.\mp r4 fis''4-. r4 | % 9
  r4 g''4-. r4 e''4-. r4 | % 10
  r4 cis''4-. r4 e''4-. r4 | % 11
  r4 fis''4-. r4 d''4-. r4 | % 12
  r4 cis''4-.\< r4 e''4-. r4 | % 13
  r4 fis''4-. r4 d''4-. r4 | % 14
  r4 d''4-. r4 g''4-. r4 | % 15
  r4 fis''4-.\! r4 d''4-. r4 | % 16
  \break
  \key bes \major \tempo "Più mosso" 4 = 77 \mark \default f'4--\f bes'4-- d''4-- f''4-- bes''4-- | % 17
  g''4-- ees''4-- bes'4-- g'4-- bes''4-- | % 18
  f'4-- a'4-- c''4-- f''4-- a''4-- | % 19
  f''4-- d''4-- bes'4-- f'4-- bes''4-- | % 20
  f'4--\< a'4-- c''4-- f''4-- a''4-- | % 21
  f''4-- d''4-- bes'4-- f'4-- bes''4-- | % 22
  g'4-- c''4-- ees''4-- g''4-- c'''4-- | % 23
  f''4--\! c''4-- a'4-- f'4-- c'''4-- | % 24
  \break
  \mark \default ees''4--\mf r4 c''4-- r2 | % 25
  f''4-- r4 ees''4-- r2 | % 26
  f''4-- r4 d''4-- r2 | % 27
  bes''4-- r4 g''4-- r2 | % 28
  g''4--\> r4 ees''4-- r2 | % 29
  c'''4-- r4 g''4-- r2 | % 30
  f''4--^\markup { \italic "rit." } r4 c''4-- r2 | % 31
  bes''4--\!\mp r4 f''4-- r2 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 45" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 45" number = "45" opus = "Play the written figures steadily over the entries; stay quiet enough that the tune is always heard." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key b \major \tempo "Moderato" 4 = 98 \mark \default fis''2--\mp dis''2-- | % 1
  fis''2-- ais''2-- | % 2
  gis''2-- dis''2-- | % 3
  gis''2-- b''2-- | % 4
  fis''2-- dis''2-- | % 5
  fis''2-- ais''2-- | % 6
  gis''2-- dis''2-- | % 7
  gis''2-- b''2-- | % 8
  \break
  \mark \default r4 dis''4-. r4 fis''4-. | % 9
  r4 fis''4-. r4 cis''4-. | % 10
  r4 dis''4-. r4 gis''4-. | % 11
  r4 gis''4-. r4 e''4-. | % 12
  r4 dis''4-.\< r4 fis''4-. | % 13
  r4 fis''4-. r4 cis''4-. | % 14
  r4 dis''4-. r4 gis''4-. | % 15
  r4 gis''4-.\! r4 e''4-. | % 16
  \break
  \mark \default fis'4--\mf b'4-- dis''4-- fis''4-- | % 17
  fis''4-- cis''4-- ais'4-- fis'4-- | % 18
  gis'4-- b'4-- dis''4-- gis''4-- | % 19
  gis''4-- e''4-- b'4-- gis'4-- | % 20
  fis'4--\< b'4-- dis''4-- fis''4-- | % 21
  fis''4-- cis''4-- ais'4-- fis'4-- | % 22
  gis'4-- b'4-- dis''4-- gis''4-- | % 23
  gis''4--\! e''4-- b'4-- gis'4-- | % 24
  \break
  \mark \default fis''4-.\f dis''2-- b''4-. | % 25
  fis''4-. cis''2-- ais''4-. | % 26
  gis''4-. dis''2-- b''4-. | % 27
  gis''4-. e''2-- b''4-. | % 28
  fis''4-.\> dis''2-- b''4-. | % 29
  gis''4-. e''2-- b''4-. | % 30
  fis''4-.^\markup { \italic "rit." } cis''2-- ais''4-. | % 31
  fis''4-.\!\mp dis''2-- b''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 46" number = "46" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key aes \major \tempo "Rock" 4 = 118 \mark \default aes'8->\mf ees''8-. aes'8-> ees''8-. aes'8-> ees''8-. c''8-> ees''8-. | % 1
  bes'8-> g''8-. bes'8-> g''8-. bes'8-> g''8-. ees''8-> g''8-. | % 2
  g'8-> des''8-. g'8-> des''8-. g'8-> des''8-. bes'8-> des''8-. | % 3
  c''8-> aes''8-. c''8-> aes''8-. c''8-> aes''8-. ees''8-> aes''8-. | % 4
  f'8-> c''8-. f'8-> c''8-. f'8-> c''8-. aes'8-> c''8-. | % 5
  bes'8-> f''8-. bes'8-> f''8-. bes'8-> f''8-. des''8-> f''8-. | % 6
  g'8-> des''8-. g'8-> des''8-. g'8-> des''8-. bes'8-> des''8-. | % 7
  c''8-> aes''8-. c''8-> aes''8-. c''8-> aes''8-. ees''8-> aes''8-. | % 8
  \break
  \key des \major \mark \default f'8->\mp des''8-. f'8-> des''8-. f'8-> des''8-. aes'8-> des''8-. | % 9
  bes'8-> ges''8-. bes'8-> ges''8-. bes'8-> ges''8-. ees''8-> ges''8-. | % 10
  ges'8-> c''8-. ges'8-> c''8-. ges'8-> c''8-. aes'8-> c''8-. | % 11
  aes'8-> f''8-. aes'8-> f''8-. aes'8-> f''8-. des''8-> f''8-. | % 12
  f'8->\< des''8-. f'8-> des''8-. f'8-> des''8-. aes'8-> des''8-. | % 13
  aes'8-> ees''8-. aes'8-> ees''8-. aes'8-> ees''8-. c''8-> ees''8-. | % 14
  f'8-> des''8-. f'8-> des''8-. f'8-> des''8-. aes'8-> des''8-. | % 15
  aes'8->\! f''8-. aes'8-> f''8-. aes'8-> f''8-. des''8-> f''8-. | % 16
  \break
  \key aes \major \tempo "Più mosso" 4 = 127 \mark \default aes'8->\f ees''8-. aes'8-> ees''8-. aes'8-> ees''8-. c''8-> ees''8-. | % 17
  bes'8-> g''8-. bes'8-> g''8-. bes'8-> g''8-. ees''8-> g''8-. | % 18
  aes'8-> ees''8-. aes'8-> ees''8-. aes'8-> ees''8-. c''8-> ees''8-. | % 19
  aes'8-> f''8-. aes'8-> f''8-. aes'8-> f''8-. des''8-> f''8-. | % 20
  f'8->\< des''8-. f'8-> des''8-. f'8-> des''8-. aes'8-> des''8-. | % 21
  c''8-> aes''8-. c''8-> aes''8-. c''8-> aes''8-. ees''8-> aes''8-. | % 22
  f'8-> des''8-. f'8-> des''8-. f'8-> des''8-. bes'8-> des''8-. | % 23
  bes'8->\! g''8-. bes'8-> g''8-. bes'8-> g''8-. ees''8-> g''8-. | % 24
  \break
  \mark \default aes'8->\ff ees''8-. aes'8-> ees''8-. aes'8-> ees''8-. c''8-> ees''8-. | % 25
  aes'8-> f''8-. aes'8-> f''8-. aes'8-> f''8-. des''8-> f''8-. | % 26
  f'8-> des''8-. f'8-> des''8-. f'8-> des''8-. bes'8-> des''8-. | % 27
  bes'8-> ees''8-. bes'8-> ees''8-. bes'8-> ees''8-. des''8-> ees''8-. | % 28
  f'8->\> c''8-. f'8-> c''8-. f'8-> c''8-. aes'8-> c''8-. | % 29
  bes'8-> f''8-. bes'8-> f''8-. bes'8-> f''8-. des''8-> f''8-. | % 30
  g'8->^\markup { \italic "rit." } ees''8-. g'8-> ees''8-. g'8-> ees''8-. bes'8-> ees''8-. | % 31
  c''8->\!\mp aes''8-. c''8-> aes''8-. c''8-> aes''8-. ees''8-> aes''8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 47" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 47" number = "47" opus = "Single soft chimes, evenly spaced, like a music box; let each one ring before the next." } \new Staff { \clef treble \compressMMRests { \time 12/8 \key cis \minor \tempo "Andante" 4. = 36 \mark \default gis''2--\pp e''2-- r2 | % 1
  gis''2-- b''2-- r2 | % 2
  fis''2-- dis''2-- r2 | % 3
  fis''2-- a''2-- r2 | % 4
  gis''2-- e''2-- r2 | % 5
  gis''2-- bis''2-- r2 | % 6
  dis''2-- bis'2-- r2 | % 7
  gis''2-- cis'''2-- r2 | % 8
  \break
  \mark \default a''2--\p e''2-- r2 | % 9
  fis''2-- b''2-- r2 | % 10
  dis''2-- bis'2-- r2 | % 11
  gis''2-- cis'''2-- r2 | % 12
  a''2--\< e''2-- r2 | % 13
  dis''2-- fis''2-- r2 | % 14
  gis''2-- e''2-- r2 | % 15
  gis''2--\! bis''2-- r2 | % 16
  \break
  \mark \default r4 e''4-.\mp r4 gis''4-. r2 | % 17
  r4 gis''4-. r4 dis''4-. r2 | % 18
  r4 e''4-. r4 gis''4-. r2 | % 19
  r4 fis''4-. r4 dis''4-. r2 | % 20
  r4 cis''4-.\< r4 fis''4-. r2 | % 21
  r4 gis''4-. r4 e''4-. r2 | % 22
  r4 cis''4-. r4 fis''4-. r2 | % 23
  r4 gis''4-.\! r4 dis''4-. r2 | % 24
  \break
  \key ees \minor \mark \default f''2--\p d''2-- r2 | % 25
  aes''2-- ces'''2-- r2 | % 26
  ges''2-- ees''2-- r2 | % 27
  d''2-- f''2-- r2 | % 28
  ges''2--\> ees''2-- r2 | % 29
  f''2-- aes''2-- r2 | % 30
  d''2--^\markup { \italic "rit." } bes'2-- r2 | % 31
  ges''2--\!\mp bes''2-- r2 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 48" number = "48" opus = "Gentle figures above the ground bass; fit them between the other lines and let each note ring." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key des \major \tempo "Adagio" 4 = 62 \mark \default f''2--\p des''2-- | % 1
  f''2-- bes''2-- | % 2
  ges''2-- des''2-- | % 3
  aes''2-- c'''2-- | % 4
  f''2-- des''2-- | % 5
  f''2-- bes''2-- | % 6
  ges''2-- des''2-- | % 7
  aes''2-- c'''2-- | % 8
  \break
  \mark \default r4 des''4-.\mp r4 f''4-. | % 9
  r4 f''4-. r4 des''4-. | % 10
  r4 des''4-. r4 ges''4-. | % 11
  r4 aes''4-. r4 ees''4-. | % 12
  r4 des''4-.\< r4 f''4-. | % 13
  r4 f''4-. r4 des''4-. | % 14
  r4 des''4-. r4 ges''4-. | % 15
  r4 aes''4-.\! r4 ees''4-. | % 16
  \break
  \tempo "Più mosso" 4 = 66 \mark \default f'4--\mf aes'4-- des''4-- f''4-- | % 17
  f''4-- des''4-- bes'4-- f'4-- | % 18
  ges'4-- bes'4-- des''4-- ges''4-- | % 19
  aes''4-- ees''4-- c''4-- aes'4-- | % 20
  f'4--\< aes'4-- des''4-- f''4-- | % 21
  f''4-- des''4-- bes'4-- f'4-- | % 22
  ges'4-- bes'4-- des''4-- ges''4-- | % 23
  aes''4--\! ees''4-- c''4-- aes'4-- | % 24
  \break
  \mark \default f''4-.\f des''2-- aes''4-. | % 25
  f''4-. des''2-- bes''4-. | % 26
  ges''4-. des''2-- bes''4-. | % 27
  aes''4-. ees''2-- c'''4-. | % 28
  f''4-.\> des''2-- aes''4-. | % 29
  f''4-. des''2-- bes''4-. | % 30
  aes''4-.^\markup { \italic "rit." } ees''2-- c'''4-. | % 31
  f''4-.\!\mp des''2-- aes''4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 49" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 49" number = "49" opus = "Play the written figures steadily over the entries; stay quiet enough that the tune is always heard." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key gis \minor \tempo "Allegro" 4 = 100 \mark \default gis''2--\mp dis''2-- | % 1
  gis''2-- cis'''2-- | % 2
  fis''2-- cis''2-- | % 3
  fisis''2-- ais''2-- | % 4
  gis''2-- dis''2-- | % 5
  gis''2-- cis'''2-- | % 6
  fis''2-- cis''2-- | % 7
  fisis''2-- ais''2-- | % 8
  \break
  \mark \default r4 dis''4-. r4 gis''4-. | % 9
  r4 gis''4-. r4 e''4-. | % 10
  r4 cis''4-. r4 fis''4-. | % 11
  r4 fisis''4-. r4 dis''4-. | % 12
  r4 dis''4-.\< r4 gis''4-. | % 13
  r4 gis''4-. r4 e''4-. | % 14
  r4 cis''4-. r4 fis''4-. | % 15
  r4 fisis''4-.\! r4 dis''4-. | % 16
  \break
  \mark \default gis'4--\mf b'4-- dis''4-- gis''4-- | % 17
  gis''4-- e''4-- cis''4-- gis'4-- | % 18
  fis'4-- ais'4-- cis''4-- fis''4-- | % 19
  fisis''4-- dis''4-- ais'4-- fisis'4-- | % 20
  gis'4--\< b'4-- dis''4-- gis''4-- | % 21
  gis''4-- e''4-- cis''4-- gis'4-- | % 22
  fis'4-- ais'4-- cis''4-- fis''4-- | % 23
  fisis''4--\! dis''4-- ais'4-- fisis'4-- | % 24
  \break
  \mark \default gis''4-.\f dis''2-- b''4-. | % 25
  gis''4-. e''2-- cis'''4-. | % 26
  fis''4-. cis''2-- ais''4-. | % 27
  fisis''4-. dis''2-- ais''4-. | % 28
  gis''4-.\> dis''2-- b''4-. | % 29
  gis''4-. e''2-- cis'''4-. | % 30
  fisis''4-.^\markup { \italic "rit." } dis''2-- ais''4-. | % 31
  gis''4-.\!\mp dis''2-- b''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 50" number = "50" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key fis \minor \tempo "Allegretto" 4. = 66 \mark \default fis'8->\mf a'8-. cis''8-. a'8-> cis''8-. a'8-. | % 1
  eis'8-> gis'8-. cis''8-. gis'8-> cis''8-. gis'8-. | % 2
  fis'8-> a'8-. cis''8-. a'8-> cis''8-. a'8-. | % 3
  eis'8-> gis'8-. b'8-. cis''8-> b'8-. gis'8-. | % 4
  fis'8-> a'8-. cis''8-. a'8-> cis''8-. a'8-. | % 5
  eis'8-> gis'8-. cis''8-. gis'8-> cis''8-. gis'8-. | % 6
  eis'8-> gis'8-. b'8-. gis'8-> b'8-. gis'8-. | % 7
  fis'8-> a'8-. cis''8-. fis''8-> cis''8-. a'8-. | % 8
  \break
  \key a \major \mark \default a''4--\mp r4 e''4-- | % 9
  b''4-- r4 fis''4-- | % 10
  gis''4-- r4 e''4-- | % 11
  cis'''4-- r4 a''4-- | % 12
  fis''4--\< r4 cis''4-- | % 13
  gis''4-- r4 e''4-- | % 14
  a''4-- r4 e''4-- | % 15
  cis'''4--\! r4 a''4-- | % 16
  \break
  \key fis \minor \tempo "Più mosso" 4. = 71 \mark \default fis'8->\f a'8-. cis''8-. a'8-> cis''8-. a'8-. | % 17
  eis'8-> gis'8-. cis''8-. gis'8-> cis''8-. gis'8-. | % 18
  fis'8-> a'8-. cis''8-. a'8-> cis''8-. a'8-. | % 19
  fis'8-> b'8-. d''8-. fis''8-> d''8-. b'8-. | % 20
  fis'8->\< b'8-. d''8-. b'8-> d''8-. b'8-. | % 21
  fis'8-> a'8-. cis''8-. a'8-> cis''8-. a'8-. | % 22
  fis'8-> b'8-. d''8-. b'8-> d''8-. b'8-. | % 23
  eis'8->\! gis'8-. cis''8-. eis''8-> cis''8-. gis'8-. | % 24
  \break
  \mark \default eis'8->\mf gis'8-. b'8-. gis'8-> b'8-. gis'8-. | % 25
  fis'8-> a'8-. cis''8-. a'8-> cis''8-. a'8-. | % 26
  fis'8-> a'8-. d''8-. a'8-> d''8-. a'8-. | % 27
  eis'8-> gis'8-. b'8-. cis''8-> b'8-. gis'8-. | % 28
  fis'8->\> a'8-. d''8-. a'8-> d''8-. a'8-. | % 29
  gis'8-> b'8-. e''8-. b'8-> e''8-. b'8-. | % 30
  eis'8->^\markup { \italic "rit." } gis'8-. b'8-. gis'8-> b'8-. gis'8-. | % 31
  fis'8->\!\mp a'8-. cis''8-. fis''8-> cis''8-. a'8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 51" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 51" number = "51" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ges \major \tempo "Andante" 4 = 58 \mark \default ges''2--\p des''2-- | % 1
  ges''2-- bes''2-- | % 2
  f''2-- des''2-- | % 3
  des''2-- f''2-- | % 4
  ges''2-- des''2-- | % 5
  ges''2-- bes''2-- | % 6
  des''2-- ces''2-- | % 7
  ges''2-- bes''2-- | % 8
  \break
  \mark \default r4 ees''4-.\mp r4 ges''4-. | % 9
  r4 aes''4-. r4 ees''4-. | % 10
  r4 des''4-. r4 f''4-. | % 11
  r4 ges''4-. r4 des''4-. | % 12
  r4 ces''4-.\< r4 ees''4-. | % 13
  r4 des''4-. r4 ces''4-. | % 14
  r4 ees''4-. r4 ges''4-. | % 15
  r4 des''4-.\! r4 ces''4-. | % 16
  \break
  \key fis \major \mark \default fis'4--\f ais'4-- cis''4-- fis''4-- | % 17
  fis''4-- dis''4-- ais'4-- fis'4-- | % 18
  eis'4-- ais'4-- cis''4-- eis''4-- | % 19
  cis''4-- b'4-- gis'4-- eis'4-- | % 20
  fis'4--\< ais'4-- cis''4-- fis''4-- | % 21
  eis''4-- cis''4-- ais'4-- eis'4-- | % 22
  gis'4-- b'4-- dis''4-- gis''4-- | % 23
  eis''4--\! cis''4-- gis'4-- eis'4-- | % 24
  \break
  \mark \default eis''4--\mf r4 cis''4-- r4 | % 25
  eis''4-- r4 cis''4-- r4 | % 26
  fis''4-- r4 cis''4-- r4 | % 27
  ais''4-- r4 fis''4-- r4 | % 28
  fis''4--\> r4 dis''4-- r4 | % 29
  b''4-- r4 gis''4-- r4 | % 30
  eis''4--^\markup { \italic "rit." } r4 cis''4-- r4 | % 31
  ais''4--\!\mp r4 fis''4-- r4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 52" number = "52" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key b \major \tempo "Bossa nova" 4 = 116 \mark \default r8 b'8-.\mf r8 dis''8-. r8 b'8-. r8 fis''8-. | % 1
  r8 cis''8-. r8 ais'8-. r4 fis''8-. cis''8-. | % 2
  r8 ais'8-. r8 cis''8-. r8 ais'8-. r8 fis''8-. | % 3
  r8 cis''8-. r8 ais'8-. r4 e''8-. cis''8-. | % 4
  r8 b'8-. r8 dis''8-. r8 b'8-. r8 fis''8-. | % 5
  r8 cis''8-. r8 ais'8-. r4 fis''8-. cis''8-. | % 6
  r8 ais'8-. r8 cis''8-. r8 ais'8-. r8 e''8-. | % 7
  r8 dis''8-. r8 b'8-. r4 fis''8-. dis''8-. | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 116 \mark \default r4 ais'4-.\mp cis''4-. | % 9
  r4 fis'8-. b'8-. dis''8-. b'8-. | % 10
  r4 cis''4-. e''4-. | % 11
  r4 fis'8-. ais'8-. cis''8-. ais'8-. | % 12
  r4 b'4-.\< dis''4-. | % 13
  r4 gis'8-. b'8-. e''8-. b'8-. | % 14
  r4 b'4-. dis''4-. | % 15
  r4 fis'8-.\! ais'8-. cis''8-. ais'8-. | % 16
  \break
  \time 4/4 \key ces \major \tempo "Più mosso" 4 = 125 \mark \default r8 ces''8-.\mf r8 ees''8-. r8 ces''8-. r8 ges''8-. | % 17
  r8 des''8-. r8 bes'8-. r4 ges''8-. des''8-. | % 18
  r8 bes'8-. r8 des''8-. r8 bes'8-. r8 ges''8-. | % 19
  r8 des''8-. r8 bes'8-. r4 fes''8-. des''8-. | % 20
  r8 ces''8-.\< r8 ees''8-. r8 ces''8-. r8 aes''8-. | % 21
  r8 ees''8-. r8 ces''8-. r4 ges''8-. ees''8-. | % 22
  r8 des''8-. r8 fes''8-. r8 des''8-. r8 aes''8-. | % 23
  r8 des''8-.\! r8 bes'8-. r4 ges''8-. des''8-. | % 24
  \break
  \mark \default r8 ces''8-.\f r8 ees''8-. r8 ces''8-. r8 ges''8-. | % 25
  r8 ees''8-. r8 ces''8-. r4 aes''8-. ees''8-. | % 26
  r8 des''8-. r8 fes''8-. r8 des''8-. r8 aes''8-. | % 27
  r8 des''8-. r8 bes'8-. r4 fes''8-. des''8-. | % 28
  r8 ces''8-.\> r8 ees''8-. r8 ces''8-. r8 aes''8-. | % 29
  r8 fes''8-. r8 des''8-. r4 aes''8-. fes''8-. | % 30
  r8 bes'8-.^\markup { \italic "rit." } r8 des''8-. r8 bes'8-. r8 ges''8-. | % 31
  r8 ees''8-.\!\mp r8 ces''8-. r4 ges''8-. ees''8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 53" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 53" number = "53" opus = "Gentle figures above the ground bass; fit them between the other lines and let each note ring." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key fis \minor \tempo "Moderato" 4 = 72 \mark \default fis''2--\p cis''2-- r4 | % 1
  fis''2-- b''2-- r4 | % 2
  gis''2-- e''2-- r4 | % 3
  a''2-- cis'''2-- r4 | % 4
  fis''2-- d''2-- r4 | % 5
  fis''2-- b''2-- r4 | % 6
  eis''2-- cis''2-- r4 | % 7
  eis''2-- gis''2-- r4 | % 8
  \break
  \mark \default fis'4--\mp a'4-- cis''4-- fis''4-- a''4-- | % 9
  fis''4-- d''4-- b'4-- fis'4-- d'''4-- | % 10
  gis'4-- b'4-- e''4-- gis''4-- b''4-- | % 11
  a''4-- e''4-- cis''4-- a'4-- cis'''4-- | % 12
  fis'4--\< a'4-- d''4-- fis''4-- a''4-- | % 13
  fis''4-- d''4-- b'4-- fis'4-- d'''4-- | % 14
  eis'4-- gis'4-- cis''4-- eis''4-- gis''4-- | % 15
  eis''4--\! cis''4-- gis'4-- eis'4-- cis'''4-- | % 16
  \break
  \mark \default fis'4--\mf a'4-- cis''4-- fis''4-- a''4-- | % 17
  fis''4-- d''4-- b'4-- fis'4-- d'''4-- | % 18
  gis'4-- b'4-- e''4-- gis''4-- b''4-- | % 19
  a''4-- e''4-- cis''4-- a'4-- cis'''4-- | % 20
  fis'4--\< a'4-- d''4-- fis''4-- a''4-- | % 21
  fis''4-- d''4-- b'4-- fis'4-- d'''4-- | % 22
  eis'4-- gis'4-- cis''4-- eis''4-- gis''4-- | % 23
  eis''4--\! cis''4-- gis'4-- eis'4-- cis'''4-- | % 24
  \break
  \mark \default fis'4--\f a'4-- cis''4-- fis''4-- a''4-- | % 25
  fis''4-- d''4-- b'4-- fis'4-- d'''4-- | % 26
  gis'4-- b'4-- e''4-- gis''4-- b''4-- | % 27
  a''4-- e''4-- cis''4-- a'4-- cis'''4-- | % 28
  fis'4--\> a'4-- d''4-- fis''4-- a''4-- | % 29
  fis''4-- d''4-- b'4-- fis'4-- d'''4-- | % 30
  eis'4--^\markup { \italic "rit." } gis'4-- cis''4-- eis''4-- gis''4-- | % 31
  fis''4--\!\mp cis''4-- a'4-- fis'4-- cis'''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 54" number = "54" opus = "Single soft chimes, evenly spaced, like a music box; let each one ring before the next." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key cis \major \tempo "Lento" 4 = 50 \mark \default eis''2--\pp cis''2-- | % 1
  gis''2-- bis''2-- | % 2
  dis''2-- bis'2-- | % 3
  eis''2-- ais''2-- | % 4
  eis''2-- cis''2-- | % 5
  eis''2-- gis''2-- | % 6
  dis''2-- bis'2-- | % 7
  eis''2-- gis''2-- | % 8
  \break
  \mark \default eis''2--\p cis''2-- | % 9
  fis''2-- ais''2-- | % 10
  fis''2-- dis''2-- | % 11
  gis''2-- bis''2-- | % 12
  eis''2--\< cis''2-- | % 13
  fis''2-- ais''2-- | % 14
  fis''2-- dis''2-- | % 15
  gis''2--\! bis''2-- | % 16
  \break
  \key des \major \tempo "Più mosso" 4 = 54 \mark \default r4 des''4-.\mp r4 f''4-. | % 17
  r4 aes''4-. r4 ees''4-. | % 18
  r4 des''4-. r4 f''4-. | % 19
  r4 f''4-. r4 c''4-. | % 20
  r4 c''4-.\< r4 f''4-. | % 21
  r4 ges''4-. r4 ees''4-. | % 22
  r4 ees''4-. r4 ges''4-. | % 23
  r4 aes''4-.\! r4 ees''4-. | % 24
  \break
  \mark \default f''2--\p des''2-- | % 25
  f''2-- bes''2-- | % 26
  ees''2-- des''2-- | % 27
  ees''2-- ges''2-- | % 28
  f''2--\> des''2-- | % 29
  ges''2-- bes''2-- | % 30
  aes''2--^\markup { \italic "rit." } ees''2-- | % 31
  f''2--\!\mp aes''2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 55" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 55" number = "55" opus = "Play the written figures steadily over the entries; stay quiet enough that the tune is always heard." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ais \minor \tempo "Allegro" 4 = 82 \mark \default eis''2--\mp cis''2-- | % 1
  gis''2-- bis''2-- | % 2
  fis''2-- cis''2-- | % 3
  eis''2-- gisis''2-- | % 4
  eis''2-- cis''2-- | % 5
  gis''2-- bis''2-- | % 6
  fis''2-- cis''2-- | % 7
  eis''2-- gisis''2-- | % 8
  \break
  \mark \default r4 cis''4-. r4 eis''4-. | % 9
  r4 gis''4-. r4 dis''4-. | % 10
  r4 cis''4-. r4 fis''4-. | % 11
  r4 eis''4-. r4 bis'4-. | % 12
  r4 cis''4-.\< r4 eis''4-. | % 13
  r4 gis''4-. r4 dis''4-. | % 14
  r4 cis''4-. r4 fis''4-. | % 15
  r4 eis''4-.\! r4 bis'4-. | % 16
  \break
  \mark \default eis'4--\mf ais'4-- cis''4-- eis''4-- | % 17
  gis''4-- dis''4-- bis'4-- gis'4-- | % 18
  fis'4-- ais'4-- cis''4-- fis''4-- | % 19
  eis''4-- bis'4-- gisis'4-- eis'4-- | % 20
  eis'4--\< ais'4-- cis''4-- eis''4-- | % 21
  gis''4-- dis''4-- bis'4-- gis'4-- | % 22
  fis'4-- ais'4-- cis''4-- fis''4-- | % 23
  eis''4--\! bis'4-- gisis'4-- eis'4-- | % 24
  \break
  \mark \default eis''4-.\f cis''2-- ais''4-. | % 25
  gis''4-. dis''2-- bis''4-. | % 26
  fis''4-. cis''2-- ais''4-. | % 27
  eis''4-. bis'2-- gisis''4-. | % 28
  eis''4-.\> cis''2-- ais''4-. | % 29
  fis''4-. dis''2-- ais''4-. | % 30
  eis''4-.^\markup { \italic "rit." } bis'2-- gisis''4-. | % 31
  eis''4-.\!\mp cis''2-- ais''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 56" number = "56" opus = "Play the sparkle on the off-beats, short and bright, exactly between the beats." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key gis \minor \tempo "Vivace" 4 = 98 \mark \default gis''4-.\mf dis''2-- b''4-. r4 | % 1
  gis''4-. e''2-- b''4-. r4 | % 2
  gis''4-. e''2-- cis'''4-. r4 | % 3
  dis''4-. cis''2-- fisis''4-. r4 | % 4
  gis''4-. dis''2-- b''4-. r4 | % 5
  gis''4-. e''2-- b''4-. r4 | % 6
  dis''4-. cis''2-- fisis''4-. r4 | % 7
  gis''4-. dis''2-- b''4-. r4 | % 8
  \break
  \mark \default r4 e''4-.\mp r4 gis''4-. r4 | % 9
  r4 fis''4-. r4 dis''4-. r4 | % 10
  r4 cis''4-. r4 fis''4-. r4 | % 11
  r4 gis''4-. r4 e''4-. r4 | % 12
  r4 dis''4-.\< r4 gis''4-. r4 | % 13
  r4 dis''4-. r4 cis''4-. r4 | % 14
  r4 dis''4-. r4 gis''4-. r4 | % 15
  r4 fisis''4-.\! r4 dis''4-. r4 | % 16
  \break
  \key aes \minor \tempo "Più mosso" 4 = 105 \mark \default aes''4-.\mf ees''2-- ces'''4-. r4 | % 17
  aes''4-. fes''2-- ces'''4-. r4 | % 18
  g''4-. ees''2-- bes''4-. r4 | % 19
  aes''4-. ees''2-- ces'''4-. r4 | % 20
  aes''4-.\< fes''2-- des'''4-. r4 | % 21
  ees''4-. des''2-- g''4-. r4 | % 22
  aes''4-. fes''2-- ces'''4-. r4 | % 23
  g''4-.\! ees''2-- bes''4-. r4 | % 24
  \break
  \mark \default g'4--\f bes'4-- ees''4-- g''4-- bes''4-- | % 25
  ees''4-- des''4-- bes'4-- g'4-- des'''4-- | % 26
  aes'4-- ces''4-- ees''4-- aes''4-- ces'''4-- | % 27
  aes''4-- fes''4-- ces''4-- aes'4-- ces'''4-- | % 28
  aes'4--\> des''4-- fes''4-- aes''4-- des'''4-- | % 29
  ges''4-- des''4-- bes'4-- ges'4-- des'''4-- | % 30
  g'4--^\markup { \italic "rit." } bes'4-- des''4-- ees''4-- g''4-- | % 31
  aes''4--\!\mp ees''4-- ces''4-- aes'4-- ces'''4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 57" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 57" number = "57" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key fis \major \tempo "Jig tempo" 4. = 76 \mark \default fis'8->\mf ais'8-. cis''8-. ais'8-> cis''8-. ais'8-. | % 1
  eis'8-> gis'8-. cis''8-. gis'8-> cis''8-. gis'8-. | % 2
  fis'8-> ais'8-. cis''8-. ais'8-> cis''8-. ais'8-. | % 3
  eis'8-> gis'8-. b'8-. cis''8-> b'8-. gis'8-. | % 4
  fis'8-> ais'8-. dis''8-. ais'8-> dis''8-. ais'8-. | % 5
  eis'8-> ais'8-. cis''8-. ais'8-> cis''8-. ais'8-. | % 6
  eis'8-> gis'8-. b'8-. gis'8-> b'8-. gis'8-. | % 7
  fis'8-> ais'8-. cis''8-. fis''8-> cis''8-. ais'8-. | % 8
  \break
  \mark \default eis''4--\mp r4 cis''4-- | % 9
  b''4-- r4 fis''4-- | % 10
  gis''4-- r4 dis''4-- | % 11
  eis''4-- r4 cis''4-- | % 12
  fis''4--\< r4 dis''4-- | % 13
  eis''4-- r4 cis''4-- | % 14
  fis''4-- r4 cis''4-- | % 15
  eis''4--\! r4 cis''4-- | % 16
  \break
  \key ges \major \mark \default ges'8->\f bes'8-. ees''8-. bes'8-> ees''8-. bes'8-. | % 17
  f'8-> aes'8-. ces''8-. aes'8-> ces''8-. aes'8-. | % 18
  ges'8-> bes'8-. des''8-. bes'8-> des''8-. bes'8-. | % 19
  f'8-> bes'8-. des''8-. f''8-> des''8-. bes'8-. | % 20
  aes'8->\< ces''8-. ees''8-. ces''8-> ees''8-. ces''8-. | % 21
  ges'8-> ces''8-. ees''8-. ces''8-> ees''8-. ces''8-. | % 22
  aes'8-> ces''8-. ees''8-. ces''8-> ees''8-. ces''8-. | % 23
  f'8->\! aes'8-. des''8-. f''8-> des''8-. aes'8-. | % 24
  \break
  \mark \default f'8->\mf aes'8-. ces''8-. aes'8-> ces''8-. aes'8-. | % 25
  f'8-> aes'8-. ces''8-. aes'8-> ces''8-. aes'8-. | % 26
  ges'8-> bes'8-. ees''8-. bes'8-> ees''8-. bes'8-. | % 27
  f'8-> aes'8-. ces''8-. des''8-> ces''8-. aes'8-. | % 28
  ges'8->\> bes'8-. ees''8-. bes'8-> ees''8-. bes'8-. | % 29
  aes'8-> ces''8-. ees''8-. ces''8-> ees''8-. ces''8-. | % 30
  f'8->^\markup { \italic "rit." } aes'8-. des''8-. aes'8-> des''8-. aes'8-. | % 31
  ges'8->\!\mp bes'8-. des''8-. ges''8-> des''8-. bes'8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 58" number = "58" opus = "Gentle figures above the ground bass; fit them between the other lines and let each note ring." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key ees \minor \tempo "Andante" 4 = 62 \mark \default ges''2--\p ees''4-- | % 1
  f''2-- aes''4-- | % 2
  ges''2-- ees''4-- | % 3
  f''2-- bes''4-- | % 4
  ges''2-- ees''4-- | % 5
  aes''2-- ces'''4-- | % 6
  ges''2-- ees''4-- | % 7
  f''2-- bes''4-- | % 8
  \break
  \mark \default ges'4--\mp bes'4-- ees''4-- | % 9
  f''4-- des''4-- aes'4-- | % 10
  ges'4-- ces''4-- ees''4-- | % 11
  f''4-- d''4-- bes'4-- | % 12
  ges'4--\< bes'4-- ees''4-- | % 13
  aes''4-- ees''4-- ces''4-- | % 14
  ges'4-- ces''4-- ees''4-- | % 15
  f''4--\! d''4-- bes'4-- | % 16
  \break
  \tempo "Più mosso" 4 = 66 \mark \default ges'4--\mf bes'4-- ees''4-- | % 17
  f''4-- des''4-- aes'4-- | % 18
  ges'4-- ces''4-- ees''4-- | % 19
  f''4-- d''4-- bes'4-- | % 20
  ges'4--\< bes'4-- ees''4-- | % 21
  aes''4-- ees''4-- ces''4-- | % 22
  ges'4-- ces''4-- ees''4-- | % 23
  f''4--\! d''4-- bes'4-- | % 24
  \break
  \mark \default ges'4--\f bes'4-- ees''4-- | % 25
  f''4-- des''4-- aes'4-- | % 26
  ges'4-- ces''4-- ees''4-- | % 27
  f''4-- d''4-- bes'4-- | % 28
  ges'4--\> bes'4-- ees''4-- | % 29
  aes''4-- ees''4-- ces''4-- | % 30
  f'4--^\markup { \italic "rit." } bes'4-- d''4-- | % 31
  ges''4--\!\mp ees''4-- bes'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 59" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 59" number = "59" opus = "Play the written figures steadily over the entries; stay quiet enough that the tune is always heard." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key des \major \tempo "Allegretto" 4 = 80 \mark \default f''2--\mp des''2-- | % 1
  aes''2-- c'''2-- | % 2
  f''2-- des''2-- | % 3
  ges''2-- bes''2-- | % 4
  f''2-- des''2-- | % 5
  aes''2-- c'''2-- | % 6
  f''2-- des''2-- | % 7
  ges''2-- bes''2-- | % 8
  \break
  \mark \default r4 des''4-. r4 f''4-. | % 9
  r4 aes''4-. r4 ees''4-. | % 10
  r4 des''4-. r4 f''4-. | % 11
  r4 ges''4-. r4 des''4-. | % 12
  r4 des''4-.\< r4 f''4-. | % 13
  r4 aes''4-. r4 ees''4-. | % 14
  r4 des''4-. r4 f''4-. | % 15
  r4 ges''4-.\! r4 des''4-. | % 16
  \break
  \mark \default f'4--\mf aes'4-- des''4-- f''4-- | % 17
  aes''4-- ees''4-- c''4-- aes'4-- | % 18
  f'4-- bes'4-- des''4-- f''4-- | % 19
  ges''4-- des''4-- bes'4-- ges'4-- | % 20
  f'4--\< aes'4-- des''4-- f''4-- | % 21
  aes''4-- ees''4-- c''4-- aes'4-- | % 22
  f'4-- bes'4-- des''4-- f''4-- | % 23
  ges''4--\! des''4-- bes'4-- ges'4-- | % 24
  \break
  \mark \default f''4-.\f des''2-- aes''4-. | % 25
  aes''4-. ees''2-- c'''4-. | % 26
  f''4-. des''2-- bes''4-. | % 27
  ges''4-. des''2-- bes''4-. | % 28
  f''4-.\> des''2-- aes''4-. | % 29
  ges''4-. des''2-- bes''4-. | % 30
  aes''4-.^\markup { \italic "rit." } ees''2-- c'''4-. | % 31
  f''4-.\!\mp des''2-- aes''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 60" number = "60" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key aes \minor \tempo "Allegretto" 4 = 88 \mark \default r4 ees''4-.\mf r4 aes''4-. | % 1
  r4 ges''4-. r4 ees''4-. | % 2
  r4 fes''4-. r4 aes''4-. | % 3
  r4 ges''4-. r4 des''4-. | % 4
  r4 des''4-. r4 ees''4-. | % 5
  r4 aes''4-. r4 ees''4-. | % 6
  r4 ees''4-. r4 g''4-. | % 7
  r4 aes''4-. r4 ees''4-. | % 8
  \break
  \mark \default aes''4-.\mp ees''2-- ces'''4-. | % 9
  ges''4-. ees''2-- ces'''4-. | % 10
  aes''4-. fes''2-- des'''4-. | % 11
  aes''4-. fes''2-- des'''4-. | % 12
  aes''4-.\< ees''2-- ces'''4-. | % 13
  aes''4-. fes''2-- des'''4-. | % 14
  aes''4-. ees''2-- ces'''4-. | % 15
  g''4-.\! ees''2-- bes''4-. | % 16
  \break
  \key gis \minor \tempo "Più mosso" 4 = 95 \mark \default fisis'4--\mf ais'4-- cis''4-- dis''4-- | % 17
  gis''4-- dis''4-- b'4-- gis'4-- | % 18
  fisis'4-- ais'4-- dis''4-- fisis''4-- | % 19
  dis''4-- cis''4-- ais'4-- fisis'4-- | % 20
  gis'4--\< b'4-- dis''4-- gis''4-- | % 21
  gis''4-- e''4-- b'4-- gis'4-- | % 22
  gis'4-- cis''4-- e''4-- gis''4-- | % 23
  fisis''4--\! dis''4-- ais'4-- fisis'4-- | % 24
  \break
  \mark \default dis''2--\f cis''2-- | % 25
  dis''2-- fisis''2-- | % 26
  gis''2-- dis''2-- | % 27
  fis''2-- b''2-- | % 28
  gis''2--\> e''2-- | % 29
  fis''2-- ais''2-- | % 30
  dis''2--^\markup { \italic "rit." } cis''2-- | % 31
  gis''2--\!\mp b''2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 61" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 61" number = "61" opus = "Single soft chimes, evenly spaced, like a music box; let each one ring before the next." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key dis \minor \tempo "Adagio" 4 = 56 \mark \default fis''2--\pp dis''4-- | % 1
  cisis''2-- eis''4-- | % 2
  fis''2-- dis''4-- | % 3
  eis''2-- ais''4-- | % 4
  fis''2-- dis''4-- | % 5
  fis''2-- ais''4-- | % 6
  eis''2-- cisis''4-- | % 7
  fis''2-- ais''4-- | % 8
  \break
  \mark \default r4 b'4-.\p dis''4-. | % 9
  r4 fis'8-. ais'8-. dis''8-. ais'8-. | % 10
  r4 ais'4-. cisis''4-. | % 11
  r4 eis'8-. gis'8-. ais'8-. gis'8-. | % 12
  r4 ais'4-.\< dis''4-. | % 13
  r4 eis'8-. gis'8-. ais'8-. gis'8-. | % 14
  r4 ais'4-. dis''4-. | % 15
  r4 eis'8-.\! ais'8-. cisis''8-. ais'8-. | % 16
  \break
  \key ees \minor \mark \default r4 ees''4-.\mp r4 | % 17
  r4 d''4-. r4 | % 18
  r4 ees''4-. r4 | % 19
  r4 f''4-. r4 | % 20
  r4 des''4-.\< r4 | % 21
  r4 d''4-. r4 | % 22
  r4 ees''4-. r4 | % 23
  r4 f''4-.\! r4 | % 24
  \break
  \mark \default f''2--\p d''4-- | % 25
  d''2-- f''4-- | % 26
  ges''2-- ees''4-- | % 27
  d''2-- f''4-- | % 28
  ges''2--\> ees''4-- | % 29
  f''2-- aes''4-- | % 30
  d''2--^\markup { \italic "rit." } bes'4-- | % 31
  ges''2--\!\mp bes''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 62" number = "62" opus = "Bright, short strokes on the off-beats, with an accent where marked. Keep the tempo exactly with the snare." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ais \minor \tempo "Tempo di marcia" 4 = 102 \mark \default r4 ais'4-.\mf r4 cis''4-. | % 1
  r4 bis'4-. r4 dis''4-. | % 2
  r4 ais'4-. r4 cis''4-. | % 3
  fis'4-> ais'4-. dis''4-. fis''4-. | % 4
  r4 ais'4-. r4 cis''4-. | % 5
  r4 bis'4-. r4 eis''4-. | % 6
  r4 gisis'4-. r4 bis'4-. | % 7
  eis'4-> ais'4-. cis''4-. eis''4-. | % 8
  \break
  \time 3/4 \key ees \minor \tempo "Tempo" 4 = 102 \mark \default r4 bes'4-.\f d''4-. | % 9
  r4 ges'8-. bes'8-. ees''8-. bes'8-. | % 10
  r4 ces''4-. ees''4-. | % 11
  r4 f'8-. aes'8-. bes'8-. aes'8-. | % 12
  r4 bes'4-.\< ees''4-. | % 13
  r4 ges'8-. ces''8-. ees''8-. ces''8-. | % 14
  r4 ces''4-. ees''4-. | % 15
  r4 ges'8-.\! bes'8-. ees''8-. bes'8-. | % 16
  \break
  \time 4/4 \key bes \minor \tempo "Più mosso" 4 = 110 \mark \default r4 bes'4-. r4 des''4-. | % 17
  r4 des''4-. r4 f''4-. | % 18
  r4 c''4-. r4 ees''4-. | % 19
  f'4-> a'4-. c''4-. f''4-. | % 20
  r4 a'4-.\< r4 c''4-. | % 21
  r4 c''4-. r4 ees''4-. | % 22
  r4 bes'4-. r4 des''4-. | % 23
  f'4->\! a'4-. c''4-. f''4-. | % 24
  \break
  \mark \default r4 a'4-.\ff r4 c''4-. | % 25
  r4 ees''4-. r4 ges''4-. | % 26
  r4 bes'4-. r4 des''4-. | % 27
  f'4-> a'4-. c''4-. ees''4-. | % 28
  r4 bes'4-.\> r4 des''4-. | % 29
  r4 ees''4-. r4 aes''4-. | % 30
  r4 a'4-.^\markup { \italic "rit." } r4 c''4-. | % 31
  f'4->\!\mp bes'4-. des''4-. f''4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 63" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 63" number = "63" opus = "Gentle figures above the ground bass; fit them between the other lines and let each note ring." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key cis \major \tempo "Adagio" 4 = 60 \mark \default eis''2--\p cis''2-- | % 1
  eis''2-- ais''2-- | % 2
  fis''2-- cis''2-- | % 3
  gis''2-- bis''2-- | % 4
  eis''2-- cis''2-- | % 5
  eis''2-- ais''2-- | % 6
  fis''2-- cis''2-- | % 7
  gis''2-- bis''2-- | % 8
  \break
  \mark \default r4 cis''4-.\mp r4 eis''4-. | % 9
  r4 eis''4-. r4 cis''4-. | % 10
  r4 cis''4-. r4 fis''4-. | % 11
  r4 gis''4-. r4 dis''4-. | % 12
  r4 cis''4-.\< r4 eis''4-. | % 13
  r4 eis''4-. r4 cis''4-. | % 14
  r4 cis''4-. r4 fis''4-. | % 15
  r4 gis''4-.\! r4 dis''4-. | % 16
  \break
  \mark \default eis'4--\mf gis'4-- cis''4-- eis''4-- | % 17
  eis''4-- cis''4-- ais'4-- eis'4-- | % 18
  fis'4-- ais'4-- cis''4-- fis''4-- | % 19
  gis''4-- dis''4-- bis'4-- gis'4-- | % 20
  eis'4--\< gis'4-- cis''4-- eis''4-- | % 21
  eis''4-- cis''4-- ais'4-- eis'4-- | % 22
  fis'4-- ais'4-- cis''4-- fis''4-- | % 23
  gis''4--\! dis''4-- bis'4-- gis'4-- | % 24
  \break
  \mark \default eis''4-.\f cis''2-- gis''4-. | % 25
  eis''4-. cis''2-- ais''4-. | % 26
  fis''4-. cis''2-- ais''4-. | % 27
  gis''4-. dis''2-- bis''4-. | % 28
  eis''4-.\> cis''2-- gis''4-. | % 29
  eis''4-. cis''2-- ais''4-. | % 30
  gis''4-.^\markup { \italic "rit." } dis''2-- bis''4-. | % 31
  eis''4-.\!\mp cis''2-- gis''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 64" number = "64" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key ges \major \tempo "Allegro" 4. = 64 \mark \default ges'8->\mf bes'8-. des''8-. bes'8-> des''8-. bes'8-. | % 1
  ges'8-> bes'8-. des''8-. bes'8-> des''8-. bes'8-. | % 2
  aes'8-> ces''8-. ees''8-. ces''8-> ees''8-. ces''8-. | % 3
  f'8-> aes'8-. ces''8-. des''8-> ces''8-. aes'8-. | % 4
  ges'8-> bes'8-. des''8-. bes'8-> des''8-. bes'8-. | % 5
  f'8-> aes'8-. des''8-. aes'8-> des''8-. aes'8-. | % 6
  f'8-> aes'8-. ces''8-. aes'8-> ces''8-. aes'8-. | % 7
  ges'8-> bes'8-. des''8-. ges''8-> des''8-. bes'8-. | % 8
  \break
  \key bes \major \mark \default f''4--\mp r4 d''4-- | % 9
  g''4-- r4 ees''4-- | % 10
  f''4-- r4 c''4-- | % 11
  f''4-- r4 ees''4-- | % 12
  f''4--\< r4 d''4-- | % 13
  bes''4-- r4 g''4-- | % 14
  f''4-- r4 d''4-- | % 15
  bes''4--\! r4 f''4-- | % 16
  \break
  \key fis \major \tempo "Più mosso" 4. = 69 \mark \default fis'8->\f ais'8-. cis''8-. ais'8-> cis''8-. ais'8-. | % 17
  fis'8-> ais'8-. cis''8-. ais'8-> cis''8-. ais'8-. | % 18
  eis'8-> gis'8-. cis''8-. gis'8-> cis''8-. gis'8-. | % 19
  eis'8-> gis'8-. b'8-. cis''8-> b'8-. gis'8-. | % 20
  fis'8->\< ais'8-. dis''8-. ais'8-> dis''8-. ais'8-. | % 21
  fis'8-> b'8-. dis''8-. b'8-> dis''8-. b'8-. | % 22
  gis'8-> b'8-. dis''8-. b'8-> dis''8-. b'8-. | % 23
  eis'8->\! gis'8-. cis''8-. eis''8-> cis''8-. gis'8-. | % 24
  \break
  \mark \default eis'8->\mf gis'8-. b'8-. gis'8-> b'8-. gis'8-. | % 25
  eis'8-> gis'8-. b'8-. gis'8-> b'8-. gis'8-. | % 26
  fis'8-> ais'8-. cis''8-. ais'8-> cis''8-. ais'8-. | % 27
  eis'8-> gis'8-. b'8-. cis''8-> b'8-. gis'8-. | % 28
  fis'8->\> ais'8-. dis''8-. ais'8-> dis''8-. ais'8-. | % 29
  gis'8-> b'8-. dis''8-. b'8-> dis''8-. b'8-. | % 30
  eis'8->^\markup { \italic "rit." } gis'8-. cis''8-. gis'8-> cis''8-. gis'8-. | % 31
  fis'8->\!\mp ais'8-. cis''8-. fis''8-> cis''8-. ais'8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 65" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 65" number = "65" opus = "Play the written figures steadily over the entries; stay quiet enough that the tune is always heard." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key aes \minor \tempo "Allegretto" 4 = 98 \mark \default aes''2--\mp ees''2-- | % 1
  ges''2-- bes''2-- | % 2
  aes''2-- fes''2-- | % 3
  g''2-- bes''2-- | % 4
  aes''2-- ees''2-- | % 5
  ges''2-- bes''2-- | % 6
  aes''2-- fes''2-- | % 7
  g''2-- bes''2-- | % 8
  \break
  \mark \default r4 ees''4-. r4 aes''4-. | % 9
  r4 ges''4-. r4 des''4-. | % 10
  r4 fes''4-. r4 aes''4-. | % 11
  r4 g''4-. r4 ees''4-. | % 12
  r4 ees''4-.\< r4 aes''4-. | % 13
  r4 ges''4-. r4 des''4-. | % 14
  r4 fes''4-. r4 aes''4-. | % 15
  r4 g''4-.\! r4 ees''4-. | % 16
  \break
  \mark \default aes'4--\mf ces''4-- ees''4-- aes''4-- | % 17
  ges''4-- des''4-- bes'4-- ges'4-- | % 18
  aes'4-- ces''4-- fes''4-- aes''4-- | % 19
  g''4-- ees''4-- bes'4-- g'4-- | % 20
  aes'4--\< ces''4-- ees''4-- aes''4-- | % 21
  ges''4-- des''4-- bes'4-- ges'4-- | % 22
  aes'4-- ces''4-- fes''4-- aes''4-- | % 23
  g''4--\! ees''4-- bes'4-- g'4-- | % 24
  \break
  \mark \default aes''4-.\f ees''2-- ces'''4-. | % 25
  ges''4-. des''2-- bes''4-. | % 26
  aes''4-. fes''2-- ces'''4-. | % 27
  g''4-. ees''2-- bes''4-. | % 28
  aes''4-.\> ees''2-- ces'''4-. | % 29
  aes''4-. fes''2-- des'''4-. | % 30
  g''4-.^\markup { \italic "rit." } ees''2-- bes''4-. | % 31
  aes''4-.\!\mp ees''2-- ces'''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 66" number = "66" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key des \major \tempo "Waltz" 4 = 134 \mark \default r4 aes'4-.\mp des''4-. | % 1
  r4 f'8-. bes'8-. des''8-. bes'8-. | % 2
  r4 bes'4-. ees''4-. | % 3
  r4 ges'8-. aes'8-. c''8-. aes'8-. | % 4
  r4 aes'4-. des''4-. | % 5
  r4 f'8-. aes'8-. des''8-. aes'8-. | % 6
  r4 c''4-. ees''4-. | % 7
  r4 f'8-. aes'8-. des''8-. aes'8-. | % 8
  \break
  \key ges \major \mark \default r4 bes'4-.\mf des''4-. | % 9
  r4 f'8-. bes'8-. des''8-. bes'8-. | % 10
  r4 ces''4-. ees''4-. | % 11
  r4 ges'8-. ces''8-. ees''8-. ces''8-. | % 12
  r4 bes'4-.\< des''4-. | % 13
  r4 ges'8-. ces''8-. ees''8-. ces''8-. | % 14
  r4 ces''4-. ees''4-. | % 15
  r4 ges'8-.\! bes'8-. des''8-. bes'8-. | % 16
  \break
  \key cis \major \tempo "Più mosso" 4 = 144 \mark \default r4 gis'4-.\f cis''4-. | % 17
  r4 eis'8-. gis'8-. cis''8-. gis'8-. | % 18
  r4 bis'4-. dis''4-. | % 19
  r4 eis'8-. gis'8-. cis''8-. gis'8-. | % 20
  r4 ais'4-.\< cis''4-. | % 21
  r4 fis'8-. ais'8-. cis''8-. ais'8-. | % 22
  r4 ais'4-. dis''4-. | % 23
  r4 gis'8-.\! bis'8-. dis''8-. bis'8-. | % 24
  \break
  \mark \default dis''4--\mf r4 bis'4-- | % 25
  fis''4-- r4 dis''4-- | % 26
  eis''4-- r4 cis''4-- | % 27
  gis''4-- r4 eis''4-- | % 28
  fis''4--\> r4 cis''4-- | % 29
  ais''4-- r4 fis''4-- | % 30
  gis''4--^\markup { \italic "rit." } r4 dis''4-- | % 31
  gis''4--\!\mp r4 eis''4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 67" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 67" number = "67" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key fis \major \tempo "Andante" 4 = 84 \mark \default r4 cis''4-.\mf | % 1
  r4 dis''4-. | % 2
  r4 cis''4-. | % 3
  r4 cis''4-. | % 4
  r4 cis''4-. | % 5
  r4 dis''4-. | % 6
  r4 b'4-. | % 7
  r4 fis''4-. | % 8
  \break
  \mark \default fis''4-.\mp cis''4-- | % 9
  fis''4-. cis''4-- | % 10
  gis''4-. dis''4-- | % 11
  cis''4-. b'4-- | % 12
  fis''4-.\< cis''4-- | % 13
  cis''4-. b'4-- | % 14
  fis''4-. cis''4-- | % 15
  eis''4-.\! cis''4-- | % 16
  \break
  \key ges \major \mark \default ges'4--\mf bes'4-- | % 17
  ges''4-- ees''4-- | % 18
  ges'4-- bes'4-- | % 19
  ges''4-- ees''4-- | % 20
  f'4--\< aes'4-- | % 21
  ges''4-- des''4-- | % 22
  aes'4-- ces''4-- | % 23
  f''4--\! des''4-- | % 24
  \break
  \mark \default f''2--\f | % 25
  des''2-- | % 26
  ges''2-- | % 27
  ges''2-- | % 28
  ges''2--\> | % 29
  aes''2-- | % 30
  f''2--^\markup { \italic "rit." } | % 31
  ges''2--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 68" number = "68" opus = "Gentle figures above the ground bass; fit them between the other lines and let each note ring." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key gis \minor \tempo "Moderato" 4 = 64 \mark \default gis''2--\p dis''2-- r4 | % 1
  gis''2-- cis'''2-- r4 | % 2
  fis''2-- cis''2-- r4 | % 3
  fis''2-- b''2-- r4 | % 4
  gis''2-- e''2-- r4 | % 5
  gis''2-- cis'''2-- r4 | % 6
  fisis''2-- dis''2-- r4 | % 7
  fisis''2-- ais''2-- r4 | % 8
  \break
  \mark \default gis'4--\mp b'4-- dis''4-- gis''4-- b''4-- | % 9
  gis''4-- e''4-- cis''4-- gis'4-- cis'''4-- | % 10
  fis'4-- ais'4-- cis''4-- fis''4-- ais''4-- | % 11
  fis''4-- dis''4-- b'4-- fis'4-- b''4-- | % 12
  gis'4--\< b'4-- e''4-- gis''4-- b''4-- | % 13
  gis''4-- e''4-- cis''4-- gis'4-- cis'''4-- | % 14
  fisis'4-- ais'4-- dis''4-- fisis''4-- ais''4-- | % 15
  fisis''4--\! dis''4-- ais'4-- fisis'4-- ais''4-- | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default gis'4--\mf b'4-- dis''4-- gis''4-- b''4-- | % 17
  gis''4-- e''4-- cis''4-- gis'4-- cis'''4-- | % 18
  fis'4-- ais'4-- cis''4-- fis''4-- ais''4-- | % 19
  fis''4-- dis''4-- b'4-- fis'4-- b''4-- | % 20
  gis'4--\< b'4-- e''4-- gis''4-- b''4-- | % 21
  gis''4-- e''4-- cis''4-- gis'4-- cis'''4-- | % 22
  fisis'4-- ais'4-- dis''4-- fisis''4-- ais''4-- | % 23
  fisis''4--\! dis''4-- ais'4-- fisis'4-- ais''4-- | % 24
  \break
  \mark \default gis'4--\f b'4-- dis''4-- gis''4-- b''4-- | % 25
  gis''4-- e''4-- cis''4-- gis'4-- cis'''4-- | % 26
  fis'4-- ais'4-- cis''4-- fis''4-- ais''4-- | % 27
  fis''4-- dis''4-- b'4-- fis'4-- b''4-- | % 28
  gis'4--\> b'4-- e''4-- gis''4-- b''4-- | % 29
  gis''4-- e''4-- cis''4-- gis'4-- cis'''4-- | % 30
  fisis'4--^\markup { \italic "rit." } ais'4-- dis''4-- fisis''4-- ais''4-- | % 31
  gis''4--\!\mp dis''4-- b'4-- gis'4-- b''4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 69" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 69" number = "69" opus = "Play the written figures steadily over the entries; stay quiet enough that the tune is always heard." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key bes \minor \tempo "Moderato" 4 = 100 \mark \default f''2--\mp des''2-- | % 1
  aes''2-- c'''2-- | % 2
  ges''2-- des''2-- | % 3
  f''2-- a''2-- | % 4
  f''2-- des''2-- | % 5
  aes''2-- c'''2-- | % 6
  ges''2-- des''2-- | % 7
  f''2-- a''2-- | % 8
  \break
  \mark \default r4 des''4-. r4 f''4-. | % 9
  r4 aes''4-. r4 ees''4-. | % 10
  r4 des''4-. r4 ges''4-. | % 11
  r4 f''4-. r4 c''4-. | % 12
  r4 des''4-.\< r4 f''4-. | % 13
  r4 aes''4-. r4 ees''4-. | % 14
  r4 des''4-. r4 ges''4-. | % 15
  r4 f''4-.\! r4 c''4-. | % 16
  \break
  \mark \default f'4--\mf bes'4-- des''4-- f''4-- | % 17
  aes''4-- ees''4-- c''4-- aes'4-- | % 18
  ges'4-- bes'4-- des''4-- ges''4-- | % 19
  f''4-- c''4-- a'4-- f'4-- | % 20
  f'4--\< bes'4-- des''4-- f''4-- | % 21
  aes''4-- ees''4-- c''4-- aes'4-- | % 22
  ges'4-- bes'4-- des''4-- ges''4-- | % 23
  f''4--\! c''4-- a'4-- f'4-- | % 24
  \break
  \mark \default f''4-.\f des''2-- bes''4-. | % 25
  aes''4-. ees''2-- c'''4-. | % 26
  ges''4-. des''2-- bes''4-. | % 27
  f''4-. c''2-- a''4-. | % 28
  f''4-.\> des''2-- bes''4-. | % 29
  ges''4-. ees''2-- bes''4-. | % 30
  f''4-.^\markup { \italic "rit." } c''2-- a''4-. | % 31
  f''4-.\!\mp des''2-- bes''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 70" number = "70" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ces \major \tempo "Bossa nova" 4 = 106 \mark \default r8 ces''8-.\mf r8 ees''8-. r8 ces''8-. r8 ges''8-. | % 1
  r8 des''8-. r8 bes'8-. r4 ges''8-. des''8-. | % 2
  r8 bes'8-. r8 des''8-. r8 bes'8-. r8 fes''8-. | % 3
  r8 ees''8-. r8 ces''8-. r4 aes''8-. ees''8-. | % 4
  r8 ces''8-. r8 ees''8-. r8 ces''8-. r8 ges''8-. | % 5
  r8 des''8-. r8 bes'8-. r4 ges''8-. des''8-. | % 6
  r8 bes'8-. r8 des''8-. r8 bes'8-. r8 fes''8-. | % 7
  r8 ees''8-. r8 ces''8-. r4 ges''8-. ees''8-. | % 8
  \break
  \key ges \major \mark \default r8 bes'8-.\mp r8 des''8-. r8 bes'8-. r8 ges''8-. | % 9
  r8 ees''8-. r8 ces''8-. r4 aes''8-. ees''8-. | % 10
  r8 aes'8-. r8 des''8-. r8 aes'8-. r8 f''8-. | % 11
  r8 des''8-. r8 bes'8-. r4 ges''8-. des''8-. | % 12
  r8 bes'8-.\< r8 ees''8-. r8 bes'8-. r8 ges''8-. | % 13
  r8 ces''8-. r8 aes'8-. r4 des''8-. ces''8-. | % 14
  r8 bes'8-. r8 des''8-. r8 bes'8-. r8 ges''8-. | % 15
  r8 des''8-.\! r8 bes'8-. r4 ges''8-. des''8-. | % 16
  \break
  \key b \major \tempo "Più mosso" 4 = 114 \mark \default r8 b'8-.\mf r8 dis''8-. r8 b'8-. r8 fis''8-. | % 17
  r8 cis''8-. r8 ais'8-. r4 fis''8-. cis''8-. | % 18
  r8 b'8-. r8 dis''8-. r8 b'8-. r8 fis''8-. | % 19
  r8 e''8-. r8 cis''8-. r4 gis''8-. e''8-. | % 20
  r8 ais'8-.\< r8 dis''8-. r8 ais'8-. r8 fis''8-. | % 21
  r8 e''8-. r8 b'8-. r4 gis''8-. e''8-. | % 22
  r8 cis''8-. r8 e''8-. r8 cis''8-. r8 gis''8-. | % 23
  r8 cis''8-.\! r8 ais'8-. r4 fis''8-. cis''8-. | % 24
  \break
  \mark \default r8 ais'8-.\f r8 cis''8-. r8 ais'8-. r8 e''8-. | % 25
  r8 dis''8-. r8 b'8-. r4 gis''8-. dis''8-. | % 26
  r8 ais'8-. r8 dis''8-. r8 ais'8-. r8 fis''8-. | % 27
  r8 cis''8-. r8 ais'8-. r4 e''8-. cis''8-. | % 28
  r8 b'8-.\> r8 dis''8-. r8 b'8-. r8 gis''8-. | % 29
  r8 e''8-. r8 cis''8-. r4 gis''8-. e''8-. | % 30
  r8 ais'8-.^\markup { \italic "rit." } r8 cis''8-. r8 ais'8-. r8 fis''8-. | % 31
  r8 dis''8-.\!\mp r8 b'8-. r4 fis''8-. dis''8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 71" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 71" number = "71" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key ees \minor \tempo "Allegretto" 4. = 62 \mark \default ges'8->\mf bes'8-. ees''8-. bes'8-> ees''8-. bes'8-. | % 1
  f'8-> bes'8-. d''8-. bes'8-> d''8-. bes'8-. | % 2
  f'8-> aes'8-. bes'8-. aes'8-> bes'8-. aes'8-. | % 3
  f'8-> aes'8-. bes'8-. d''8-> bes'8-. aes'8-. | % 4
  ges'8-> bes'8-. ees''8-. bes'8-> ees''8-. bes'8-. | % 5
  f'8-> bes'8-. d''8-. bes'8-> d''8-. bes'8-. | % 6
  f'8-> aes'8-. bes'8-. aes'8-> bes'8-. aes'8-. | % 7
  ges'8-> bes'8-. ees''8-. ges''8-> ees''8-. bes'8-. | % 8
  \break
  \mark \default d''4--\mp r4 bes'4-- | % 9
  bes''4-- r4 ges''4-- | % 10
  aes''4-- r4 ees''4-- | % 11
  f''4-- r4 d''4-- | % 12
  ges''4--\< r4 ees''4-- | % 13
  ces'''4-- r4 aes''4-- | % 14
  ges''4-- r4 ees''4-- | % 15
  bes''4--\! r4 f''4-- | % 16
  \break
  \key dis \minor \mark \default fis'8->\f ais'8-. dis''8-. ais'8-> dis''8-. ais'8-. | % 17
  fis'8-> ais'8-. dis''8-. ais'8-> dis''8-. ais'8-. | % 18
  fis'8-> ais'8-. cis''8-. ais'8-> cis''8-. ais'8-. | % 19
  eis'8-> gis'8-. cis''8-. eis''8-> cis''8-. gis'8-. | % 20
  eis'8->\< gis'8-. ais'8-. gis'8-> ais'8-. gis'8-. | % 21
  eis'8-> gis'8-. ais'8-. gis'8-> ais'8-. gis'8-. | % 22
  fis'8-> b'8-. dis''8-. b'8-> dis''8-. b'8-. | % 23
  eis'8->\! ais'8-. cisis''8-. eis''8-> cisis''8-. ais'8-. | % 24
  \break
  \mark \default eis'8->\mf gis'8-. ais'8-. gis'8-> ais'8-. gis'8-. | % 25
  eis'8-> gis'8-. ais'8-. gis'8-> ais'8-. gis'8-. | % 26
  fis'8-> ais'8-. dis''8-. ais'8-> dis''8-. ais'8-. | % 27
  eis'8-> gis'8-. ais'8-. cisis''8-> ais'8-. gis'8-. | % 28
  fis'8->\> b'8-. dis''8-. b'8-> dis''8-. b'8-. | % 29
  eis'8-> gis'8-. cis''8-. gis'8-> cis''8-. gis'8-. | % 30
  eis'8->^\markup { \italic "rit." } gis'8-. ais'8-. gis'8-> ais'8-. gis'8-. | % 31
  fis'8->\!\mp ais'8-. dis''8-. fis''8-> dis''8-. ais'8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 72" number = "72" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key aes \major \tempo "Medium swing" 4 = 122 \mark \default r4. c''8-.\mf r4. ees''8-. | % 1
  r8 f'8-. r4. aes'8-. r8 des''8-. | % 2
  r4. ees''8-. r8 c''8-. r8 g''8-. | % 3
  r4. aes'8-. r8 des''8-. f''8-. des''8-. | % 4
  r4. c''8-. r4. ees''8-. | % 5
  r8 f'8-. r4. bes'8-. r8 des''8-. | % 6
  r4. des''8-. r8 bes'8-. r8 ees''8-. | % 7
  r4. c''8-. r8 ees''8-. aes''8-. ees''8-. | % 8
  \break
  \time 3/4 \key f \minor \tempo "Tempo" 4 = 122 \mark \default r4 aes'4-.\mp c''4-. | % 9
  r4 g'8-. c''8-. e''8-. c''8-. | % 10
  r4 bes'4-. c''4-. | % 11
  r4 f'8-. aes'8-. des''8-. aes'8-. | % 12
  r4 aes'4-.\< c''4-. | % 13
  r4 f'8-. bes'8-. des''8-. bes'8-. | % 14
  r4 bes'4-. des''4-. | % 15
  r4 f'8-.\! aes'8-. c''8-. aes'8-. | % 16
  \break
  \time 4/4 \key aes \major \tempo "Più mosso" 4 = 131 \mark \default r4. c''8-.\f r4. ees''8-. | % 17
  r8 f'8-. r4. bes'8-. r8 des''8-. | % 18
  r4. des''8-. r8 bes'8-. r8 ees''8-. | % 19
  r4. aes'8-. r8 c''8-. f''8-. c''8-. | % 20
  r4. aes'8-.\< r4. des''8-. | % 21
  r8 g'8-. r4. bes'8-. r8 ees''8-. | % 22
  r4. des''8-. r8 aes'8-. r8 f''8-. | % 23
  r4. bes'8-.\! r8 ees''8-. g''8-. ees''8-. | % 24
  \break
  \key bes \major \mark \default r4. bes'8-.\mf r4. d''8-. | % 25
  r8 f'8-. r4. bes'8-. r8 d''8-. | % 26
  r4. c''8-. r8 a'8-. r8 f''8-. | % 27
  r4. a'8-. r8 c''8-. ees''8-. c''8-. | % 28
  r4. bes'8-.\> r4. d''8-. | % 29
  r8 g'8-. r4. c''8-. r8 ees''8-. | % 30
  r4. c''8-.^\markup { \italic "rit." } r8 a'8-. r8 f''8-. | % 31
  r4. bes'8-.\!\mp r8 d''8-. f''8-. d''8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 73" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 73" number = "73" opus = "Gentle figures above the ground bass; fit them between the other lines and let each note ring." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key fis \major \tempo "Andante" 4 = 62 \mark \default fis''2--\p cis''4-- | % 1
  fis''2-- ais''4-- | % 2
  fis''2-- dis''4-- | % 3
  eis''2-- gis''4-- | % 4
  fis''2-- cis''4-- | % 5
  fis''2-- ais''4-- | % 6
  fis''2-- dis''4-- | % 7
  eis''2-- gis''4-- | % 8
  \break
  \mark \default fis'4--\mp ais'4-- cis''4-- | % 9
  fis''4-- dis''4-- ais'4-- | % 10
  fis'4-- b'4-- dis''4-- | % 11
  eis''4-- cis''4-- gis'4-- | % 12
  fis'4--\< ais'4-- cis''4-- | % 13
  fis''4-- dis''4-- ais'4-- | % 14
  fis'4-- b'4-- dis''4-- | % 15
  eis''4--\! cis''4-- gis'4-- | % 16
  \break
  \mark \default fis'4--\mf ais'4-- cis''4-- | % 17
  fis''4-- dis''4-- ais'4-- | % 18
  fis'4-- b'4-- dis''4-- | % 19
  eis''4-- cis''4-- gis'4-- | % 20
  fis'4--\< ais'4-- cis''4-- | % 21
  fis''4-- dis''4-- ais'4-- | % 22
  fis'4-- b'4-- dis''4-- | % 23
  eis''4--\! cis''4-- gis'4-- | % 24
  \break
  \mark \default fis'4--\f ais'4-- cis''4-- | % 25
  fis''4-- dis''4-- ais'4-- | % 26
  fis'4-- b'4-- dis''4-- | % 27
  eis''4-- cis''4-- gis'4-- | % 28
  fis'4--\> ais'4-- cis''4-- | % 29
  fis''4-- dis''4-- ais'4-- | % 30
  eis'4--^\markup { \italic "rit." } gis'4-- cis''4-- | % 31
  fis''4--\!\mp cis''4-- ais'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 74" number = "74" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key dis \minor \tempo "Moderato" 4 = 100 \mark \default r4 dis''4-.\mf r4 fis''4-. r4 | % 1
  r4 cisis''4-. r4 ais'4-. r4 | % 2
  r4 dis''4-. r4 fis''4-. r4 | % 3
  r4 gis''4-. r4 dis''4-. r4 | % 4
  r4 dis''4-. r4 fis''4-. r4 | % 5
  r4 cisis''4-. r4 ais'4-. r4 | % 6
  r4 ais'4-. r4 cisis''4-. r4 | % 7
  r4 fis''4-. r4 dis''4-. r4 | % 8
  \break
  \key b \major \mark \default fis''4-.\mp dis''2-- b''4-. r4 | % 9
  e''4-. cis''2-- gis''4-. r4 | % 10
  fis''4-. cis''2-- ais''4-. r4 | % 11
  fis''4-. dis''2-- b''4-. r4 | % 12
  gis''4-.\< dis''2-- b''4-. r4 | % 13
  gis''4-. e''2-- b''4-. r4 | % 14
  gis''4-. e''2-- b''4-. r4 | % 15
  fis''4-.\! dis''2-- b''4-. r4 | % 16
  \break
  \key ees \minor \tempo "Più mosso" 4 = 108 \mark \default ges'4--\mf bes'4-- ees''4-- ges''4-- bes''4-- | % 17
  d''4-- bes'4-- aes'4-- f'4-- d'''4-- | % 18
  ges'4-- bes'4-- ees''4-- ges''4-- bes''4-- | % 19
  ges''4-- ees''4-- ces''4-- ges'4-- ces'''4-- | % 20
  aes'4--\< ces''4-- ees''4-- aes''4-- ces'''4-- | % 21
  ges''4-- des''4-- bes'4-- ges'4-- des'''4-- | % 22
  aes'4-- ces''4-- ees''4-- aes''4-- ces'''4-- | % 23
  f''4--\! d''4-- bes'4-- f'4-- d'''4-- | % 24
  \break
  \mark \default d''2--\f bes'2-- r4 | % 25
  ges''2-- bes''2-- r4 | % 26
  ges''2-- ees''2-- r4 | % 27
  d''2-- f''2-- r4 | % 28
  ges''2--\> ees''2-- r4 | % 29
  f''2-- aes''2-- r4 | % 30
  d''2--^\markup { \italic "rit." } bes'2-- r4 | % 31
  ges''2--\!\mp bes''2-- r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 75" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 75" number = "75" opus = "Play the written figures steadily over the entries; stay quiet enough that the tune is always heard." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key e \major \tempo "Moderato" 4 = 88 \mark \default gis''2--\mp e''2-- | % 1
  fis''2-- b''2-- | % 2
  a''2-- e''2-- | % 3
  fis''2-- b''2-- | % 4
  gis''2-- e''2-- | % 5
  fis''2-- b''2-- | % 6
  a''2-- e''2-- | % 7
  fis''2-- b''2-- | % 8
  \break
  \mark \default r4 e''4-. r4 gis''4-. | % 9
  r4 fis''4-. r4 dis''4-. | % 10
  r4 e''4-. r4 a''4-. | % 11
  r4 fis''4-. r4 dis''4-. | % 12
  r4 e''4-.\< r4 gis''4-. | % 13
  r4 fis''4-. r4 dis''4-. | % 14
  r4 e''4-. r4 a''4-. | % 15
  r4 fis''4-.\! r4 dis''4-. | % 16
  \break
  \mark \default gis'4--\mf b'4-- e''4-- gis''4-- | % 17
  fis''4-- dis''4-- b'4-- fis'4-- | % 18
  a'4-- cis''4-- e''4-- a''4-- | % 19
  fis''4-- dis''4-- b'4-- fis'4-- | % 20
  gis'4--\< b'4-- e''4-- gis''4-- | % 21
  fis''4-- dis''4-- b'4-- fis'4-- | % 22
  a'4-- cis''4-- e''4-- a''4-- | % 23
  fis''4--\! dis''4-- b'4-- fis'4-- | % 24
  \break
  \mark \default gis''4-.\f e''2-- b''4-. | % 25
  fis''4-. dis''2-- b''4-. | % 26
  a''4-. e''2-- cis'''4-. | % 27
  fis''4-. dis''2-- b''4-. | % 28
  gis''4-.\> e''2-- b''4-. | % 29
  a''4-. e''2-- cis'''4-. | % 30
  fis''4-.^\markup { \italic "rit." } dis''2-- b''4-. | % 31
  gis''4-.\!\mp e''2-- b''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 76" number = "76" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key ges \major \tempo "Adagio" 4 = 64 \mark \default ges''2--\p des''2-- | % 1
  ees''2-- ges''2-- | % 2
  des''2-- ces''2-- | % 3
  ges''2-- bes''2-- | % 4
  ges''2-- ees''2-- | % 5
  ees''2-- ges''2-- | % 6
  f''2-- des''2-- | % 7
  ges''2-- bes''2-- | % 8
  \break
  \key b \major \mark \default r4 dis''4-.\mp r4 fis''4-. | % 9
  r4 fis''4-. r4 dis''4-. | % 10
  r4 e''4-. r4 gis''4-. | % 11
  r4 e''4-. r4 cis''4-. | % 12
  r4 dis''4-.\< r4 fis''4-. | % 13
  r4 gis''4-. r4 e''4-. | % 14
  r4 e''4-. r4 gis''4-. | % 15
  r4 fis''4-.\! r4 dis''4-. | % 16
  \break
  \key fis \major \tempo "Più mosso" 4 = 69 \mark \default fis'4--\f ais'4-- cis''4-- fis''4-- | % 17
  dis''4-- b'4-- gis'4-- fis'4-- | % 18
  eis'4-- gis'4-- b'4-- cis''4-- | % 19
  fis''4-- cis''4-- ais'4-- fis'4-- | % 20
  fis'4--\< ais'4-- dis''4-- fis''4-- | % 21
  fis''4-- dis''4-- b'4-- fis'4-- | % 22
  gis'4-- b'4-- dis''4-- gis''4-- | % 23
  eis''4--\! cis''4-- gis'4-- eis'4-- | % 24
  \break
  \mark \default eis''4--\mf r4 cis''4-- r4 | % 25
  eis''4-- r4 cis''4-- r4 | % 26
  fis''4-- r4 cis''4-- r4 | % 27
  ais''4-- r4 fis''4-- r4 | % 28
  fis''4--\> r4 dis''4-- r4 | % 29
  b''4-- r4 gis''4-- r4 | % 30
  eis''4--^\markup { \italic "rit." } r4 cis''4-- r4 | % 31
  ais''4--\!\mp r4 fis''4-- r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 77" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 77" number = "77" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key gis \minor \tempo "Rhumba" 4 = 110 \mark \default r8 b'8-.\mf r8 dis''8-. r8 b'8-. r8 gis''8-. | % 1
  r8 dis''8-. r8 b'8-. r4 fis''8-. dis''8-. | % 2
  r8 ais'8-. r8 cis''8-. r8 ais'8-. r8 fis''8-. | % 3
  r8 dis''8-. r8 b'8-. r4 fis''8-. dis''8-. | % 4
  r8 ais'8-. r8 cis''8-. r8 ais'8-. r8 dis''8-. | % 5
  r8 dis''8-. r8 b'8-. r4 gis''8-. dis''8-. | % 6
  r8 ais'8-. r8 dis''8-. r8 ais'8-. r8 fisis''8-. | % 7
  r8 dis''8-. r8 b'8-. r4 gis''8-. dis''8-. | % 8
  \break
  \mark \default r8 ais'8-.\mp r8 dis''8-. r8 ais'8-. r8 fisis''8-. | % 9
  r8 dis''8-. r8 b'8-. r4 gis''8-. dis''8-. | % 10
  r8 cis''8-. r8 e''8-. r8 cis''8-. r8 gis''8-. | % 11
  r8 cis''8-. r8 ais'8-. r4 dis''8-. cis''8-. | % 12
  r8 b'8-.\< r8 dis''8-. r8 b'8-. r8 gis''8-. | % 13
  r8 e''8-. r8 cis''8-. r4 gis''8-. e''8-. | % 14
  r8 b'8-. r8 dis''8-. r8 b'8-. r8 gis''8-. | % 15
  r8 dis''8-.\! r8 ais'8-. r4 fisis''8-. dis''8-. | % 16
  \break
  \key aes \minor \mark \default r8 bes'8-.\mf r8 des''8-. r8 bes'8-. r8 ees''8-. | % 17
  r8 ees''8-. r8 ces''8-. r4 aes''8-. ees''8-. | % 18
  r8 bes'8-. r8 ees''8-. r8 bes'8-. r8 g''8-. | % 19
  r8 des''8-. r8 bes'8-. r4 ees''8-. des''8-. | % 20
  r8 ces''8-.\< r8 ees''8-. r8 ces''8-. r8 aes''8-. | % 21
  r8 fes''8-. r8 ces''8-. r4 aes''8-. fes''8-. | % 22
  r8 des''8-. r8 fes''8-. r8 des''8-. r8 aes''8-. | % 23
  r8 ees''8-.\! r8 bes'8-. r4 g''8-. ees''8-. | % 24
  \break
  \mark \default r8 bes'8-.\f r8 des''8-. r8 bes'8-. r8 ees''8-. | % 25
  r8 des''8-. r8 bes'8-. r4 ees''8-. des''8-. | % 26
  r8 ces''8-. r8 ees''8-. r8 ces''8-. r8 aes''8-. | % 27
  r8 des''8-. r8 bes'8-. r4 ees''8-. des''8-. | % 28
  r8 ces''8-.\> r8 fes''8-. r8 ces''8-. r8 aes''8-. | % 29
  r8 des''8-. r8 bes'8-. r4 ges''8-. des''8-. | % 30
  r8 bes'8-.^\markup { \italic "rit." } r8 des''8-. r8 bes'8-. r8 ees''8-. | % 31
  r8 ees''8-.\!\mp r8 ces''8-. r4 aes''8-. ees''8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 78" number = "78" opus = "Gentle figures above the ground bass; fit them between the other lines and let each note ring." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key aes \minor \tempo "Adagio" 4 = 58 \mark \default aes''2--\p ees''2-- | % 1
  aes''2-- des'''2-- | % 2
  ges''2-- des''2-- | % 3
  ges''2-- ces'''2-- | % 4
  aes''2-- fes''2-- | % 5
  aes''2-- des'''2-- | % 6
  g''2-- ees''2-- | % 7
  g''2-- bes''2-- | % 8
  \break
  \mark \default r4 ees''4-.\mp r4 aes''4-. | % 9
  r4 aes''4-. r4 fes''4-. | % 10
  r4 des''4-. r4 ges''4-. | % 11
  r4 ges''4-. r4 ees''4-. | % 12
  r4 fes''4-.\< r4 aes''4-. | % 13
  r4 aes''4-. r4 fes''4-. | % 14
  r4 ees''4-. r4 g''4-. | % 15
  r4 g''4-.\! r4 ees''4-. | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default aes'4--\mf ces''4-- ees''4-- aes''4-- | % 17
  aes''4-- fes''4-- des''4-- aes'4-- | % 18
  ges'4-- bes'4-- des''4-- ges''4-- | % 19
  ges''4-- ees''4-- ces''4-- ges'4-- | % 20
  aes'4--\< ces''4-- fes''4-- aes''4-- | % 21
  aes''4-- fes''4-- des''4-- aes'4-- | % 22
  g'4-- bes'4-- ees''4-- g''4-- | % 23
  g''4--\! ees''4-- bes'4-- g'4-- | % 24
  \break
  \mark \default aes''4-.\f ees''2-- ces'''4-. | % 25
  aes''4-. fes''2-- des'''4-. | % 26
  ges''4-. des''2-- bes''4-. | % 27
  ges''4-. ees''2-- ces'''4-. | % 28
  aes''4-.\> fes''2-- ces'''4-. | % 29
  aes''4-. fes''2-- des'''4-. | % 30
  g''4-.^\markup { \italic "rit." } ees''2-- bes''4-. | % 31
  aes''4-.\!\mp ees''2-- ces'''4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 79" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 79" number = "79" opus = "Play the written figures steadily over the entries; stay quiet enough that the tune is always heard." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key b \major \tempo "Allegro" 4 = 90 \mark \default fis''2--\mp dis''2-- | % 1
  fis''2-- ais''2-- | % 2
  gis''2-- dis''2-- | % 3
  gis''2-- b''2-- | % 4
  fis''2-- dis''2-- | % 5
  fis''2-- ais''2-- | % 6
  gis''2-- dis''2-- | % 7
  gis''2-- b''2-- | % 8
  \break
  \mark \default r4 dis''4-. r4 fis''4-. | % 9
  r4 fis''4-. r4 cis''4-. | % 10
  r4 dis''4-. r4 gis''4-. | % 11
  r4 gis''4-. r4 e''4-. | % 12
  r4 dis''4-.\< r4 fis''4-. | % 13
  r4 fis''4-. r4 cis''4-. | % 14
  r4 dis''4-. r4 gis''4-. | % 15
  r4 gis''4-.\! r4 e''4-. | % 16
  \break
  \mark \default fis'4--\mf b'4-- dis''4-- fis''4-- | % 17
  fis''4-- cis''4-- ais'4-- fis'4-- | % 18
  gis'4-- b'4-- dis''4-- gis''4-- | % 19
  gis''4-- e''4-- b'4-- gis'4-- | % 20
  fis'4--\< b'4-- dis''4-- fis''4-- | % 21
  fis''4-- cis''4-- ais'4-- fis'4-- | % 22
  gis'4-- b'4-- dis''4-- gis''4-- | % 23
  gis''4--\! e''4-- b'4-- gis'4-- | % 24
  \break
  \mark \default fis''4-.\f dis''2-- b''4-. | % 25
  fis''4-. cis''2-- ais''4-. | % 26
  gis''4-. dis''2-- b''4-. | % 27
  gis''4-. e''2-- b''4-. | % 28
  fis''4-.\> dis''2-- b''4-. | % 29
  gis''4-. e''2-- b''4-. | % 30
  fis''4-.^\markup { \italic "rit." } cis''2-- ais''4-. | % 31
  fis''4-.\!\mp dis''2-- b''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 80" number = "80" opus = "Bright, short strokes on the off-beats, with an accent where marked. Keep the tempo exactly with the snare." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key des \major \tempo "Tempo di marcia" 4 = 112 \mark \default r4 aes'4-.\mf r4 des''4-. | % 1
  r4 ees''4-. r4 ges''4-. | % 2
  r4 aes'4-. r4 c''4-. | % 3
  f'4-> aes'4-. des''4-. f''4-. | % 4
  r4 aes'4-. r4 des''4-. | % 5
  r4 ees''4-. r4 ges''4-. | % 6
  r4 c''4-. r4 ees''4-. | % 7
  f'4-> aes'4-. des''4-. f''4-. | % 8
  \break
  \key aes \major \mark \default r4 c''4-.\f r4 ees''4-. | % 9
  r4 des''4-. r4 f''4-. | % 10
  r4 bes'4-. r4 des''4-. | % 11
  aes'4-> c''4-. ees''4-. aes''4-. | % 12
  r4 bes'4-.\< r4 des''4-. | % 13
  r4 c''4-. r4 f''4-. | % 14
  r4 aes'4-. r4 des''4-. | % 15
  aes'4->\! c''4-. ees''4-. aes''4-. | % 16
  \break
  \key cis \major \tempo "Più mosso" 4 = 120 \mark \default r4 gis'4-. r4 cis''4-. | % 17
  r4 dis''4-. r4 fis''4-. | % 18
  r4 gis'4-. r4 bis'4-. | % 19
  eis'4-> ais'4-. cis''4-. eis''4-. | % 20
  r4 ais'4-.\< r4 cis''4-. | % 21
  r4 dis''4-. r4 gis''4-. | % 22
  r4 ais'4-. r4 dis''4-. | % 23
  gis'4->\! bis'4-. dis''4-. gis''4-. | % 24
  \break
  \mark \default r4 gis'4-.\ff r4 bis'4-. | % 25
  r4 cis''4-. r4 eis''4-. | % 26
  r4 gis'4-. r4 bis'4-. | % 27
  fis'4-> gis'4-. bis'4-. dis''4-. | % 28
  r4 ais'4-.\> r4 cis''4-. | % 29
  r4 dis''4-. r4 fis''4-. | % 30
  r4 bis'4-.^\markup { \italic "rit." } r4 dis''4-. | % 31
  eis'4->\!\mp gis'4-. cis''4-. eis''4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 81" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 81" number = "81" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ges \major \tempo "Allegretto" 4 = 94 \mark \default r4 des''4-.\mf r4 ges''4-. | % 1
  r4 f''4-. r4 des''4-. | % 2
  r4 des''4-. r4 ges''4-. | % 3
  r4 des''4-. r4 ces''4-. | % 4
  r4 des''4-. r4 ges''4-. | % 5
  r4 f''4-. r4 des''4-. | % 6
  r4 ces''4-. r4 des''4-. | % 7
  r4 ges''4-. r4 des''4-. | % 8
  \break
  \mark \default ges''4-.\mp ees''2-- bes''4-. | % 9
  ges''4-. ees''2-- ces'''4-. | % 10
  aes''4-. ees''2-- ces'''4-. | % 11
  f''4-. des''2-- bes''4-. | % 12
  ges''4-.\< ees''2-- bes''4-. | % 13
  ges''4-. ees''2-- ces'''4-. | % 14
  aes''4-. ees''2-- ces'''4-. | % 15
  f''4-.\! des''2-- aes''4-. | % 16
  \break
  \key fis \major \mark \default fis'4--\mf ais'4-- cis''4-- fis''4-- | % 17
  eis''4-- cis''4-- gis'4-- eis'4-- | % 18
  fis'4-- ais'4-- cis''4-- fis''4-- | % 19
  cis''4-- b'4-- gis'4-- eis'4-- | % 20
  eis'4--\< gis'4-- b'4-- cis''4-- | % 21
  fis''4-- dis''4-- ais'4-- fis'4-- | % 22
  gis'4-- b'4-- dis''4-- gis''4-- | % 23
  eis''4--\! cis''4-- gis'4-- eis'4-- | % 24
  \break
  \mark \default fis''2--\f cis''2-- | % 25
  fis''2-- ais''2-- | % 26
  gis''2-- dis''2-- | % 27
  cis''2-- eis''2-- | % 28
  fis''2--\> dis''2-- | % 29
  gis''2-- b''2-- | % 30
  eis''2--^\markup { \italic "rit." } cis''2-- | % 31
  fis''2--\!\mp ais''2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 82" number = "82" opus = "Bright, accented notes that ring above the band; play the written figures exactly in time with the brass." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key cis \major \tempo "Allegro maestoso" 2 = 48 \mark \default eis''4--\f r4 cis''4-- r4 | % 1
  gis''4-- r4 eis''4-- r4 | % 2
  gis''4-- r4 dis''4-- r4 | % 3
  fis''4-- r4 dis''4-- r4 | % 4
  eis''4-- r4 cis''4-- r4 | % 5
  gis''4-- r4 eis''4-- r4 | % 6
  gis''4-- r4 dis''4-- r4 | % 7
  gis''4-- r4 eis''4-- r4 | % 8
  \break
  \time 3/4 \key bes \minor \tempo "Tempo" 4 = 48 \mark \default r4 a'4-.\mp c''4-. | % 9
  r4 f'8-. aes'8-. des''8-. aes'8-. | % 10
  r4 bes'4-. ees''4-. | % 11
  r4 ges'8-. bes'8-. ees''8-. bes'8-. | % 12
  r4 bes'4-.\< des''4-. | % 13
  r4 ges'8-. bes'8-. ees''8-. bes'8-. | % 14
  r4 bes'4-. ees''4-. | % 15
  r4 f'8-.\! bes'8-. des''8-. bes'8-. | % 16
  \break
  \time 4/4 \key des \major \tempo "Più mosso" 2 = 51 \mark \default f'4--\f aes'4-- des''4-- f''4-- | % 17
  f''4-- des''4-- aes'4-- f'4-- | % 18
  aes'4-- c''4-- ees''4-- aes''4-- | % 19
  ees''4-- c''4-- aes'4-- ges'4-- | % 20
  f'4--\< bes'4-- des''4-- f''4-- | % 21
  ges''4-- des''4-- bes'4-- ges'4-- | % 22
  ges'4-- bes'4-- ees''4-- ges''4-- | % 23
  aes''4--\! ees''4-- c''4-- aes'4-- | % 24
  \break
  \mark \default r4 aes'4-.\ff r4 des''4-. | % 25
  r4 des''4-. r4 f''4-. | % 26
  r4 bes'4-. r4 ees''4-. | % 27
  ges'4-> aes'4-. c''4-. ees''4-. | % 28
  r4 bes'4-.\> r4 des''4-. | % 29
  r4 ees''4-. r4 ges''4-. | % 30
  r4 c''4-.^\markup { \italic "rit." } r4 ees''4-. | % 31
  f'4->\!\mp aes'4-. des''4-. f''4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 83" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 83" number = "83" opus = "Gentle figures above the ground bass; fit them between the other lines and let each note ring." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key ais \minor \tempo "Moderato" 4 = 60 \mark \default eis''2--\p cis''2-- r4 | % 1
  fis''2-- ais''2-- r4 | % 2
  gis''2-- dis''2-- r4 | % 3
  eis''2-- gis''2-- r4 | % 4
  fis''2-- cis''2-- r4 | % 5
  fis''2-- ais''2-- r4 | % 6
  eis''2-- bis'2-- r4 | % 7
  eis''2-- gisis''2-- r4 | % 8
  \break
  \mark \default eis'4--\mp ais'4-- cis''4-- eis''4-- ais''4-- | % 9
  fis''4-- dis''4-- ais'4-- fis'4-- ais''4-- | % 10
  gis'4-- bis'4-- dis''4-- gis''4-- bis''4-- | % 11
  eis''4-- cis''4-- gis'4-- eis'4-- cis'''4-- | % 12
  fis'4--\< ais'4-- cis''4-- fis''4-- ais''4-- | % 13
  fis''4-- dis''4-- ais'4-- fis'4-- ais''4-- | % 14
  eis'4-- gisis'4-- bis'4-- eis''4-- gisis''4-- | % 15
  eis''4--\! bis'4-- gisis'4-- eis'4-- bis''4-- | % 16
  \break
  \mark \default eis'4--\mf ais'4-- cis''4-- eis''4-- ais''4-- | % 17
  fis''4-- dis''4-- ais'4-- fis'4-- ais''4-- | % 18
  gis'4-- bis'4-- dis''4-- gis''4-- bis''4-- | % 19
  eis''4-- cis''4-- gis'4-- eis'4-- cis'''4-- | % 20
  fis'4--\< ais'4-- cis''4-- fis''4-- ais''4-- | % 21
  fis''4-- dis''4-- ais'4-- fis'4-- ais''4-- | % 22
  eis'4-- gisis'4-- bis'4-- eis''4-- gisis''4-- | % 23
  eis''4--\! bis'4-- gisis'4-- eis'4-- bis''4-- | % 24
  \break
  \mark \default eis'4--\f ais'4-- cis''4-- eis''4-- ais''4-- | % 25
  fis''4-- dis''4-- ais'4-- fis'4-- ais''4-- | % 26
  gis'4-- bis'4-- dis''4-- gis''4-- bis''4-- | % 27
  eis''4-- cis''4-- gis'4-- eis'4-- cis'''4-- | % 28
  fis'4--\> ais'4-- cis''4-- fis''4-- ais''4-- | % 29
  fis''4-- dis''4-- ais'4-- fis'4-- ais''4-- | % 30
  eis'4--^\markup { \italic "rit." } gisis'4-- bis'4-- eis''4-- gisis''4-- | % 31
  eis''4--\!\mp cis''4-- ais'4-- eis'4-- cis'''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 84" number = "84" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key gis \minor \tempo "Latin groove" 4 = 110 \mark \default r8 b'8-.\mf r8 dis''8-. r8 b'8-. r8 gis''8-. | % 1
  r8 e''8-. r8 b'8-. r4 gis''8-. e''8-. | % 2
  r8 ais'8-. r8 cis''8-. r8 ais'8-. r8 dis''8-. | % 3
  r8 dis''8-. r8 b'8-. r4 gis''8-. dis''8-. | % 4
  r8 b'8-. r8 e''8-. r8 b'8-. r8 gis''8-. | % 5
  r8 dis''8-. r8 b'8-. r4 gis''8-. dis''8-. | % 6
  r8 ais'8-. r8 cis''8-. r8 ais'8-. r8 dis''8-. | % 7
  r8 dis''8-. r8 b'8-. r4 gis''8-. dis''8-. | % 8
  \break
  \key e \major \mark \default r8 b'8-.\mp r8 e''8-. r8 b'8-. r8 gis''8-. | % 9
  r8 e''8-. r8 b'8-. r4 gis''8-. e''8-. | % 10
  r8 a'8-. r8 cis''8-. r8 a'8-. r8 fis''8-. | % 11
  r8 b'8-. r8 a'8-. r4 dis''8-. b'8-. | % 12
  r8 b'8-.\< r8 e''8-. r8 b'8-. r8 gis''8-. | % 13
  r8 e''8-. r8 cis''8-. r4 a''8-. e''8-. | % 14
  r8 cis''8-. r8 e''8-. r8 cis''8-. r8 a''8-. | % 15
  r8 e''8-.\! r8 b'8-. r4 gis''8-. e''8-. | % 16
  \break
  \key aes \minor \tempo "Più mosso" 4 = 118 \mark \default r8 ces''8-.\mf r8 ees''8-. r8 ces''8-. r8 aes''8-. | % 17
  r8 fes''8-. r8 ces''8-. r4 aes''8-. fes''8-. | % 18
  r8 bes'8-. r8 des''8-. r8 bes'8-. r8 ees''8-. | % 19
  r8 ees''8-. r8 ces''8-. r4 aes''8-. ees''8-. | % 20
  r8 ces''8-.\< r8 fes''8-. r8 ces''8-. r8 aes''8-. | % 21
  r8 fes''8-. r8 des''8-. r4 aes''8-. fes''8-. | % 22
  r8 des''8-. r8 fes''8-. r8 des''8-. r8 aes''8-. | % 23
  r8 ees''8-.\! r8 bes'8-. r4 g''8-. ees''8-. | % 24
  \break
  \mark \default r8 bes'8-.\f r8 ees''8-. r8 bes'8-. r8 g''8-. | % 25
  r8 des''8-. r8 bes'8-. r4 ees''8-. des''8-. | % 26
  r8 ces''8-. r8 ees''8-. r8 ces''8-. r8 aes''8-. | % 27
  r8 fes''8-. r8 ces''8-. r4 aes''8-. fes''8-. | % 28
  r8 des''8-.\> r8 fes''8-. r8 des''8-. r8 aes''8-. | % 29
  r8 des''8-. r8 bes'8-. r4 ges''8-. des''8-. | % 30
  r8 bes'8-.^\markup { \italic "rit." } r8 des''8-. r8 bes'8-. r8 ees''8-. | % 31
  r8 ees''8-.\!\mp r8 ces''8-. r4 aes''8-. ees''8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 85" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 85" number = "85" opus = "Play the written figures steadily over the entries; stay quiet enough that the tune is always heard." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key ces \major \tempo "Allegro" 4 = 92 \mark \default ges''2--\mp ees''2-- | % 1
  ges''2-- bes''2-- | % 2
  aes''2-- ees''2-- | % 3
  aes''2-- ces'''2-- | % 4
  ges''2-- ees''2-- | % 5
  ges''2-- bes''2-- | % 6
  aes''2-- ees''2-- | % 7
  aes''2-- ces'''2-- | % 8
  \break
  \mark \default r4 ees''4-. r4 ges''4-. | % 9
  r4 ges''4-. r4 des''4-. | % 10
  r4 ees''4-. r4 aes''4-. | % 11
  r4 aes''4-. r4 fes''4-. | % 12
  r4 ees''4-.\< r4 ges''4-. | % 13
  r4 ges''4-. r4 des''4-. | % 14
  r4 ees''4-. r4 aes''4-. | % 15
  r4 aes''4-.\! r4 fes''4-. | % 16
  \break
  \mark \default ges'4--\mf ces''4-- ees''4-- ges''4-- | % 17
  ges''4-- des''4-- bes'4-- ges'4-- | % 18
  aes'4-- ces''4-- ees''4-- aes''4-- | % 19
  aes''4-- fes''4-- ces''4-- aes'4-- | % 20
  ges'4--\< ces''4-- ees''4-- ges''4-- | % 21
  ges''4-- des''4-- bes'4-- ges'4-- | % 22
  aes'4-- ces''4-- ees''4-- aes''4-- | % 23
  aes''4--\! fes''4-- ces''4-- aes'4-- | % 24
  \break
  \mark \default ges''4-.\f ees''2-- ces'''4-. | % 25
  ges''4-. des''2-- bes''4-. | % 26
  aes''4-. ees''2-- ces'''4-. | % 27
  aes''4-. fes''2-- ces'''4-. | % 28
  ges''4-.\> ees''2-- ces'''4-. | % 29
  aes''4-. fes''2-- ces'''4-. | % 30
  ges''4-.^\markup { \italic "rit." } des''2-- bes''4-. | % 31
  ges''4-.\!\mp ees''2-- ces'''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 86" number = "86" opus = "Single soft chimes, evenly spaced, like a music box; let each one ring before the next." } \new Staff { \clef treble \compressMMRests { \time 12/8 \key fis \major \tempo "Andante" 4. = 38 \mark \default fis''2--\pp cis''2-- r2 | % 1
  eis''2-- gis''2-- r2 | % 2
  cis''2-- b'2-- r2 | % 3
  fis''2-- ais''2-- r2 | % 4
  eis''2-- cis''2-- r2 | % 5
  eis''2-- ais''2-- r2 | % 6
  cis''2-- b'2-- r2 | % 7
  fis''2-- ais''2-- r2 | % 8
  \break
  \key b \major \mark \default fis''2--\p dis''2-- r2 | % 9
  gis''2-- b''2-- r2 | % 10
  fis''2-- cis''2-- r2 | % 11
  e''2-- fis''2-- r2 | % 12
  fis''2--\< dis''2-- r2 | % 13
  gis''2-- b''2-- r2 | % 14
  fis''2-- dis''2-- r2 | % 15
  fis''2--\! b''2-- r2 | % 16
  \break
  \key ges \major \tempo "Più mosso" 4. = 41 \mark \default r4 des''4-.\mp r4 ges''4-. r2 | % 17
  r4 f''4-. r4 des''4-. r2 | % 18
  r4 des''4-. r4 f''4-. r2 | % 19
  r4 des''4-. r4 ces''4-. r2 | % 20
  r4 ees''4-.\< r4 ges''4-. r2 | % 21
  r4 ges''4-. r4 ees''4-. r2 | % 22
  r4 ees''4-. r4 aes''4-. r2 | % 23
  r4 f''4-.\! r4 des''4-. r2 | % 24
  \break
  \mark \default des''2--\p ces''2-- r2 | % 25
  ges''2-- bes''2-- r2 | % 26
  f''2-- des''2-- r2 | % 27
  des''2-- f''2-- r2 | % 28
  ges''2--\> ees''2-- r2 | % 29
  aes''2-- ces'''2-- r2 | % 30
  f''2--^\markup { \italic "rit." } des''2-- r2 | % 31
  ges''2--\!\mp bes''2-- r2 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 87" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 87" number = "87" opus = "Bright, short strokes on the off-beats, with an accent where marked. Keep the tempo exactly with the snare." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key dis \minor \tempo "March" 4 = 104 \mark \default r4 ais'4-.\mf r4 dis''4-. | % 1
  r4 ais'4-. r4 cisis''4-. | % 2
  r4 b'4-. r4 dis''4-. | % 3
  gis'4-> b'4-. dis''4-. gis''4-. | % 4
  r4 ais'4-. r4 dis''4-. | % 5
  r4 cisis''4-. r4 eis''4-. | % 6
  r4 gis'4-. r4 ais'4-. | % 7
  fis'4-> ais'4-. dis''4-. fis''4-. | % 8
  \break
  \mark \default r4 gis'4-.\f r4 ais'4-. | % 9
  r4 dis''4-. r4 fis''4-. | % 10
  r4 gis'4-. r4 cis''4-. | % 11
  eis'4-> gis'4-. ais'4-. cisis''4-. | % 12
  r4 ais'4-.\< r4 dis''4-. | % 13
  r4 dis''4-. r4 fis''4-. | % 14
  r4 b'4-. r4 dis''4-. | % 15
  eis'4->\! ais'4-. cisis''4-. eis''4-. | % 16
  \break
  \key ees \minor \mark \default r4 bes'4-. r4 ees''4-. | % 17
  r4 des''4-. r4 ges''4-. | % 18
  r4 aes'4-. r4 des''4-. | % 19
  f'4-> aes'4-. des''4-. f''4-. | % 20
  r4 aes'4-.\< r4 des''4-. | % 21
  r4 bes'4-. r4 d''4-. | % 22
  r4 ces''4-. r4 ees''4-. | % 23
  f'4->\! bes'4-. d''4-. f''4-. | % 24
  \break
  \mark \default r4 bes'4-.\ff r4 ees''4-. | % 25
  r4 d''4-. r4 f''4-. | % 26
  r4 aes'4-. r4 bes'4-. | % 27
  aes'4-> ces''4-. ees''4-. aes''4-. | % 28
  r4 ces''4-.\> r4 ees''4-. | % 29
  r4 ees''4-. r4 aes''4-. | % 30
  r4 bes'4-.^\markup { \italic "rit." } r4 d''4-. | % 31
  ges'4->\!\mp bes'4-. ees''4-. ges''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 88" number = "88" opus = "Gentle figures above the ground bass; fit them between the other lines and let each note ring." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key b \major \tempo "Andante" 4 = 66 \mark \default fis''2--\p dis''4-- | % 1
  gis''2-- b''4-- | % 2
  gis''2-- dis''4-- | % 3
  fis''2-- ais''4-- | % 4
  fis''2-- dis''4-- | % 5
  gis''2-- b''4-- | % 6
  gis''2-- e''4-- | % 7
  fis''2-- ais''4-- | % 8
  \break
  \mark \default fis'4--\mp b'4-- dis''4-- | % 9
  gis''4-- e''4-- b'4-- | % 10
  gis'4-- b'4-- dis''4-- | % 11
  fis''4-- cis''4-- ais'4-- | % 12
  fis'4--\< b'4-- dis''4-- | % 13
  gis''4-- e''4-- b'4-- | % 14
  gis'4-- cis''4-- e''4-- | % 15
  fis''4--\! cis''4-- ais'4-- | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default fis'4--\mf b'4-- dis''4-- | % 17
  gis''4-- e''4-- b'4-- | % 18
  gis'4-- b'4-- dis''4-- | % 19
  fis''4-- cis''4-- ais'4-- | % 20
  fis'4--\< b'4-- dis''4-- | % 21
  gis''4-- e''4-- b'4-- | % 22
  gis'4-- cis''4-- e''4-- | % 23
  fis''4--\! cis''4-- ais'4-- | % 24
  \break
  \mark \default fis'4--\f b'4-- dis''4-- | % 25
  gis''4-- e''4-- b'4-- | % 26
  gis'4-- b'4-- dis''4-- | % 27
  fis''4-- cis''4-- ais'4-- | % 28
  fis'4--\> b'4-- dis''4-- | % 29
  gis''4-- e''4-- b'4-- | % 30
  fis'4--^\markup { \italic "rit." } ais'4-- cis''4-- | % 31
  fis''4--\!\mp dis''4-- b'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 89" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 89" number = "89" opus = "Play the written figures steadily over the entries; stay quiet enough that the tune is always heard." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key des \major \tempo "Allegretto" 4 = 86 \mark \default f''2--\mp des''2-- | % 1
  aes''2-- c'''2-- | % 2
  ges''2-- des''2-- | % 3
  aes''2-- c'''2-- | % 4
  f''2-- des''2-- | % 5
  aes''2-- c'''2-- | % 6
  ges''2-- des''2-- | % 7
  aes''2-- c'''2-- | % 8
  \break
  \mark \default r4 des''4-. r4 f''4-. | % 9
  r4 aes''4-. r4 ees''4-. | % 10
  r4 des''4-. r4 ges''4-. | % 11
  r4 aes''4-. r4 ees''4-. | % 12
  r4 des''4-.\< r4 f''4-. | % 13
  r4 aes''4-. r4 ees''4-. | % 14
  r4 des''4-. r4 ges''4-. | % 15
  r4 aes''4-.\! r4 ees''4-. | % 16
  \break
  \mark \default f'4--\mf aes'4-- des''4-- f''4-- | % 17
  aes''4-- ees''4-- c''4-- aes'4-- | % 18
  ges'4-- bes'4-- des''4-- ges''4-- | % 19
  aes''4-- ees''4-- c''4-- aes'4-- | % 20
  f'4--\< aes'4-- des''4-- f''4-- | % 21
  aes''4-- ees''4-- c''4-- aes'4-- | % 22
  ges'4-- bes'4-- des''4-- ges''4-- | % 23
  aes''4--\! ees''4-- c''4-- aes'4-- | % 24
  \break
  \mark \default f''4-.\f des''2-- aes''4-. | % 25
  aes''4-. ees''2-- c'''4-. | % 26
  ges''4-. des''2-- bes''4-. | % 27
  aes''4-. ees''2-- c'''4-. | % 28
  f''4-.\> des''2-- aes''4-. | % 29
  ges''4-. des''2-- bes''4-. | % 30
  aes''4-.^\markup { \italic "rit." } ees''2-- c'''4-. | % 31
  f''4-.\!\mp des''2-- aes''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 90" number = "90" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \minor \tempo "Medium swing" 4 = 112 \mark \default r4. bes'8-.\mf r4. des''8-. | % 1
  r8 f'8-. r4. a'8-. r8 c''8-. | % 2
  r4. c''8-. r8 a'8-. r8 ees''8-. | % 3
  r4. bes'8-. r8 des''8-. ges''8-. des''8-. | % 4
  r4. a'8-. r4. c''8-. | % 5
  r8 f'8-. r4. a'8-. r8 c''8-. | % 6
  r4. c''8-. r8 a'8-. r8 ees''8-. | % 7
  r4. bes'8-. r8 des''8-. f''8-. des''8-. | % 8
  \break
  \key des \major \mark \default r4. aes'8-.\mp r4. des''8-. | % 9
  r8 ges'8-. r4. bes'8-. r8 des''8-. | % 10
  r4. ees''8-. r8 bes'8-. r8 ges''8-. | % 11
  r4. aes'8-. r8 c''8-. ees''8-. c''8-. | % 12
  r4. aes'8-.\< r4. des''8-. | % 13
  r8 ges'8-. r4. bes'8-. r8 des''8-. | % 14
  r4. des''8-. r8 aes'8-. r8 f''8-. | % 15
  r4. aes'8-.\! r8 des''8-. f''8-. des''8-. | % 16
  \break
  \key ais \minor \tempo "Più mosso" 4 = 120 \mark \default r4. ais'8-.\f r4. cis''8-. | % 17
  r8 eis'8-. r4. gisis'8-. r8 bis'8-. | % 18
  r4. bis'8-. r8 gisis'8-. r8 dis''8-. | % 19
  r4. ais'8-. r8 cis''8-. fis''8-. cis''8-. | % 20
  r4. gisis'8-.\< r4. bis'8-. | % 21
  r8 eis'8-. r4. ais'8-. r8 cis''8-. | % 22
  r4. dis''8-. r8 ais'8-. r8 fis''8-. | % 23
  r4. gisis'8-.\! r8 bis'8-. eis''8-. bis'8-. | % 24
  \break
  \mark \default r4. gisis'8-.\mf r4. bis'8-. | % 25
  r8 eis'8-. r4. ais'8-. r8 cis''8-. | % 26
  r4. dis''8-. r8 ais'8-. r8 fis''8-. | % 27
  r4. gisis'8-. r8 bis'8-. dis''8-. bis'8-. | % 28
  r4. ais'8-.\> r4. cis''8-. | % 29
  r8 gis'8-. r4. bis'8-. r8 dis''8-. | % 30
  r4. bis'8-.^\markup { \italic "rit." } r8 gisis'8-. r8 dis''8-. | % 31
  r4. ais'8-.\!\mp r8 cis''8-. eis''8-. cis''8-. | % 32
 \bar "|." } }
 } }

\bookpart { \paper { system-system-spacing = #'((basic-distance . 11.5) (minimum-distance . 8) (padding . 1.5) (stretchability . 1)) } \header { title = "No. 91" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 91" number = "91" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key fis \major \tempo "Bossa nova" 4 = 106 \mark \default r8 ais'8-.\mf r8 cis''8-. r8 ais'8-. r8 fis''8-. | % 1
  r8 dis''8-. r8 b'8-. r4 gis''8-. dis''8-. | % 2
  r8 gis'8-. r8 cis''8-. r8 gis'8-. r8 eis''8-. | % 3
  r8 cis''8-. r8 ais'8-. r4 fis''8-. cis''8-. | % 4
  r8 ais'8-. r8 cis''8-. r8 ais'8-. r8 fis''8-. | % 5
  r8 dis''8-. r8 b'8-. r4 gis''8-. dis''8-. | % 6
  r8 gis'8-. r8 cis''8-. r8 gis'8-. r8 eis''8-. | % 7
  r8 cis''8-. r8 ais'8-. r4 fis''8-. cis''8-. | % 8
  \break
  \mark \default r8 gis'8-.\mp r8 cis''8-. r8 gis'8-. r8 eis''8-. | % 9
  r8 b'8-. r8 gis'8-. r4 cis''8-. b'8-. | % 10
  r8 gis'8-. r8 b'8-. r8 gis'8-. r8 cis''8-. | % 11
  r8 cis''8-. r8 ais'8-. r4 fis''8-. cis''8-. | % 12
  r8 gis'8-.\< r8 b'8-. r8 gis'8-. r8 cis''8-. | % 13
  r8 dis''8-. r8 ais'8-. r4 fis''8-. dis''8-. | % 14
  r8 b'8-. r8 dis''8-. r8 b'8-. r8 gis''8-. | % 15
  r8 cis''8-.\! r8 gis'8-. r4 eis''8-. cis''8-. | % 16
  \break
  \key ges \major \mark \default r8 bes'8-.\mf r8 des''8-. r8 bes'8-. r8 ges''8-. | % 17
  r8 ees''8-. r8 ces''8-. r4 aes''8-. ees''8-. | % 18
  r8 aes'8-. r8 des''8-. r8 aes'8-. r8 f''8-. | % 19
  r8 des''8-. r8 bes'8-. r4 ges''8-. des''8-. | % 20
  r8 ces''8-.\< r8 ees''8-. r8 ces''8-. r8 ges''8-. | % 21
  r8 ces''8-. r8 aes'8-. r4 ees''8-. ces''8-. | % 22
  r8 ces''8-. r8 ees''8-. r8 ces''8-. r8 aes''8-. | % 23
  r8 des''8-.\! r8 aes'8-. r4 f''8-. des''8-. | % 24
  \break
  \mark \default r8 aes'8-.\f r8 ces''8-. r8 aes'8-. r8 des''8-. | % 25
  r8 des''8-. r8 bes'8-. r4 ges''8-. des''8-. | % 26
  r8 ces''8-. r8 ees''8-. r8 ces''8-. r8 aes''8-. | % 27
  r8 ces''8-. r8 aes'8-. r4 des''8-. ces''8-. | % 28
  r8 bes'8-.\> r8 ees''8-. r8 bes'8-. r8 ges''8-. | % 29
  r8 ees''8-. r8 ces''8-. r4 aes''8-. ees''8-. | % 30
  r8 aes'8-.^\markup { \italic "rit." } r8 des''8-. r8 aes'8-. r8 f''8-. | % 31
  r8 des''8-.\!\mp r8 bes'8-. r4 ges''8-. des''8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 92" number = "92" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key cis \major \tempo "Straight eighths" 4 = 122 \mark \default eis'8->\mf cis''8-. eis'8-> cis''8-. eis'8-> cis''8-. gis'8-> cis''8-. | % 1
  gis'8-> eis''8-. gis'8-> eis''8-. gis'8-> eis''8-. bis'8-> eis''8-. | % 2
  fis'8-> cis''8-. fis'8-> cis''8-. fis'8-> cis''8-. ais'8-> cis''8-. | % 3
  ais'8-> fis''8-. ais'8-> fis''8-. ais'8-> fis''8-. cis''8-> fis''8-. | % 4
  eis'8-> cis''8-. eis'8-> cis''8-. eis'8-> cis''8-. gis'8-> cis''8-. | % 5
  bis'8-> gis''8-. bis'8-> gis''8-. bis'8-> gis''8-. dis''8-> gis''8-. | % 6
  fis'8-> bis'8-. fis'8-> bis'8-. fis'8-> bis'8-. gis'8-> bis'8-. | % 7
  gis'8-> eis''8-. gis'8-> eis''8-. gis'8-> eis''8-. cis''8-> eis''8-. | % 8
  \break
  \time 3/4 \key bes \minor \tempo "Tempo" 4 = 122 \mark \default r4 a''4-.\mp c'''4-. | % 9
  r4 f''8-. bes''8-. des'''8-. bes''8-. | % 10
  r4 bes''4-. ees'''4-. | % 11
  r4 f''8-. a''8-. c'''8-. a''8-. | % 12
  r4 bes''4-.\< des'''4-. | % 13
  r4 ges''8-. bes''8-. ees'''8-. bes''8-. | % 14
  r4 bes''4-. ees'''4-. | % 15
  r4 f''8-.\! bes''8-. des'''8-. bes''8-. | % 16
  \break
  \time 4/4 \key des \major \tempo "Più mosso" 4 = 131 \mark \default f'8->\f des''8-. f'8-> des''8-. f'8-> des''8-. aes'8-> des''8-. | % 17
  c''8-> aes''8-. c''8-> aes''8-. c''8-> aes''8-. ees''8-> aes''8-. | % 18
  aes'8-> ees''8-. aes'8-> ees''8-. aes'8-> ees''8-. c''8-> ees''8-. | % 19
  c''8-> aes''8-. c''8-> aes''8-. c''8-> aes''8-. ees''8-> aes''8-. | % 20
  aes'8->\< ees''8-. aes'8-> ees''8-. aes'8-> ees''8-. c''8-> ees''8-. | % 21
  aes'8-> ees''8-. aes'8-> ees''8-. aes'8-> ees''8-. c''8-> ees''8-. | % 22
  f'8-> des''8-. f'8-> des''8-. f'8-> des''8-. bes'8-> des''8-. | % 23
  aes'8->\! ees''8-. aes'8-> ees''8-. aes'8-> ees''8-. c''8-> ees''8-. | % 24
  \break
  \mark \default f'8->\ff des''8-. f'8-> des''8-. f'8-> des''8-. aes'8-> des''8-. | % 25
  aes'8-> f''8-. aes'8-> f''8-. aes'8-> f''8-. des''8-> f''8-. | % 26
  ges'8-> ees''8-. ges'8-> ees''8-. ges'8-> ees''8-. bes'8-> ees''8-. | % 27
  aes'8-> ees''8-. aes'8-> ees''8-. aes'8-> ees''8-. c''8-> ees''8-. | % 28
  f'8->\> des''8-. f'8-> des''8-. f'8-> des''8-. bes'8-> des''8-. | % 29
  bes'8-> ges''8-. bes'8-> ges''8-. bes'8-> ges''8-. ees''8-> ges''8-. | % 30
  aes'8->^\markup { \italic "rit." } ees''8-. aes'8-> ees''8-. aes'8-> ees''8-. c''8-> ees''8-. | % 31
  aes'8->\!\mp f''8-. aes'8-> f''8-. aes'8-> f''8-. des''8-> f''8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 93" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 93" number = "93" opus = "Gentle figures above the ground bass; fit them between the other lines and let each note ring." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key aes \minor \tempo "Adagio" 4 = 62 \mark \default aes''2--\p ees''2-- | % 1
  aes''2-- des'''2-- | % 2
  ges''2-- des''2-- | % 3
  ges''2-- ces'''2-- | % 4
  aes''2-- fes''2-- | % 5
  aes''2-- des'''2-- | % 6
  g''2-- ees''2-- | % 7
  g''2-- bes''2-- | % 8
  \break
  \mark \default r4 ees''4-.\mp r4 aes''4-. | % 9
  r4 aes''4-. r4 fes''4-. | % 10
  r4 des''4-. r4 ges''4-. | % 11
  r4 ges''4-. r4 ees''4-. | % 12
  r4 fes''4-.\< r4 aes''4-. | % 13
  r4 aes''4-. r4 fes''4-. | % 14
  r4 ees''4-. r4 g''4-. | % 15
  r4 g''4-.\! r4 ees''4-. | % 16
  \break
  \mark \default aes'4--\mf ces''4-- ees''4-- aes''4-- | % 17
  aes''4-- fes''4-- des''4-- aes'4-- | % 18
  ges'4-- bes'4-- des''4-- ges''4-- | % 19
  ges''4-- ees''4-- ces''4-- ges'4-- | % 20
  aes'4--\< ces''4-- fes''4-- aes''4-- | % 21
  aes''4-- fes''4-- des''4-- aes'4-- | % 22
  g'4-- bes'4-- ees''4-- g''4-- | % 23
  g''4--\! ees''4-- bes'4-- g'4-- | % 24
  \break
  \mark \default aes''4-.\f ees''2-- ces'''4-. | % 25
  aes''4-. fes''2-- des'''4-. | % 26
  ges''4-. des''2-- bes''4-. | % 27
  ges''4-. ees''2-- ces'''4-. | % 28
  aes''4-.\> fes''2-- ces'''4-. | % 29
  aes''4-. fes''2-- des'''4-. | % 30
  g''4-.^\markup { \italic "rit." } ees''2-- bes''4-. | % 31
  aes''4-.\!\mp ees''2-- ces'''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 94" number = "94" opus = "Bright, short strokes on the off-beats, with an accent where marked. Keep the tempo exactly with the snare." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key b \major \tempo "Alla marcia" 4 = 108 \mark \default r8 b'8-.\mf r8 dis''8-. | % 1
  r8 e''8-. r8 gis''8-. | % 2
  r8 ais'8-. r8 cis''8-. | % 3
  fis'8-> b'8-. dis''8-. fis''8-. | % 4
  r8 ais'8-. r8 cis''8-. | % 5
  r8 dis''8-. r8 gis''8-. | % 6
  r8 ais'8-. r8 cis''8-. | % 7
  fis'8-> b'8-. dis''8-. fis''8-. | % 8
  \break
  \key ees \major \mark \default r8 bes'8-.\f r8 ees''8-. | % 9
  r8 c''8-. r8 f''8-. | % 10
  r8 aes'8-. r8 bes'8-. | % 11
  g'8-> bes'8-. ees''8-. g''8-. | % 12
  r8 bes'8-.\< r8 d''8-. | % 13
  r8 ees''8-. r8 aes''8-. | % 14
  r8 bes'8-. r8 ees''8-. | % 15
  g'8->\! bes'8-. ees''8-. g''8-. | % 16
  \break
  \key ces \major \tempo "Più mosso" 4 = 116 \mark \default r8 bes'8-. r8 des''8-. | % 17
  r8 ees''8-. r8 aes''8-. | % 18
  r8 bes'8-. r8 des''8-. | % 19
  ges'8-> ces''8-. ees''8-. ges''8-. | % 20
  r8 bes'8-.\< r8 des''8-. | % 21
  r8 ees''8-. r8 ges''8-. | % 22
  r8 ces''8-. r8 fes''8-. | % 23
  ges'8->\! bes'8-. des''8-. ges''8-. | % 24
  \break
  \mark \default r8 ces''8-.\ff r8 fes''8-. | % 25
  r8 ees''8-. r8 ges''8-. | % 26
  r8 bes'8-. r8 des''8-. | % 27
  aes'8-> ces''8-. ees''8-. aes''8-. | % 28
  r8 ces''8-.\> r8 fes''8-. | % 29
  r8 fes''8-. r8 aes''8-. | % 30
  r8 bes'8-.^\markup { \italic "rit." } r8 des''8-. | % 31
  ges'8->\!\mp ces''8-. ees''8-. ges''8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 95" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 95" number = "95" opus = "Play the written figures steadily over the entries; stay quiet enough that the tune is always heard." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key des \major \tempo "Allegretto" 4 = 84 \mark \default f''2--\mp des''2-- | % 1
  aes''2-- c'''2-- | % 2
  ges''2-- des''2-- | % 3
  aes''2-- c'''2-- | % 4
  f''2-- des''2-- | % 5
  aes''2-- c'''2-- | % 6
  ges''2-- des''2-- | % 7
  aes''2-- c'''2-- | % 8
  \break
  \mark \default r4 des''4-. r4 f''4-. | % 9
  r4 aes''4-. r4 ees''4-. | % 10
  r4 des''4-. r4 ges''4-. | % 11
  r4 aes''4-. r4 ees''4-. | % 12
  r4 des''4-.\< r4 f''4-. | % 13
  r4 aes''4-. r4 ees''4-. | % 14
  r4 des''4-. r4 ges''4-. | % 15
  r4 aes''4-.\! r4 ees''4-. | % 16
  \break
  \mark \default f'4--\mf aes'4-- des''4-- f''4-- | % 17
  aes''4-- ees''4-- c''4-- aes'4-- | % 18
  ges'4-- bes'4-- des''4-- ges''4-- | % 19
  aes''4-- ees''4-- c''4-- aes'4-- | % 20
  f'4--\< aes'4-- des''4-- f''4-- | % 21
  aes''4-- ees''4-- c''4-- aes'4-- | % 22
  ges'4-- bes'4-- des''4-- ges''4-- | % 23
  aes''4--\! ees''4-- c''4-- aes'4-- | % 24
  \break
  \mark \default f''4-.\f des''2-- aes''4-. | % 25
  aes''4-. ees''2-- c'''4-. | % 26
  ges''4-. des''2-- bes''4-. | % 27
  aes''4-. ees''2-- c'''4-. | % 28
  f''4-.\> des''2-- aes''4-. | % 29
  ges''4-. des''2-- bes''4-. | % 30
  aes''4-.^\markup { \italic "rit." } ees''2-- c'''4-. | % 31
  f''4-.\!\mp des''2-- aes''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 96" number = "96" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 12/8 \key dis \minor \tempo "Jig tempo" 4. = 44 \mark \default fis'8->\mf ais'8-. dis''8-. ais'8-> dis''8-. ais'8-. r2. | % 1
  gis'8-> b'8-. dis''8-. b'8-> dis''8-. b'8-. r2. | % 2
  eis'8-> ais'8-. cisis''8-. ais'8-> cisis''8-. ais'8-. r2. | % 3
  fis'8-> ais'8-. dis''8-. fis''8-> dis''8-. ais'8-. r2. | % 4
  eis'8-> gis'8-. ais'8-. gis'8-> ais'8-. gis'8-. r2. | % 5
  fis'8-> b'8-. dis''8-. b'8-> dis''8-. b'8-. r2. | % 6
  eis'8-> ais'8-. cisis''8-. ais'8-> cisis''8-. ais'8-. r2. | % 7
  fis'8-> ais'8-. dis''8-. fis''8-> dis''8-. ais'8-. r2. | % 8
  \break
  \key bes \minor \mark \default f''4--\mp r4 des''4-- r2. | % 9
  bes''4-- r4 ges''4-- r2. | % 10
  ees''4-- r4 c''4-- r2. | % 11
  bes''4-- r4 f''4-- r2. | % 12
  ees''4--\< r4 c''4-- r2. | % 13
  bes''4-- r4 ges''4-- r2. | % 14
  ges''4-- r4 ees''4-- r2. | % 15
  bes''4--\! r4 f''4-- r2. | % 16
  \break
  \key ees \minor \tempo "Più mosso" 4. = 47 \mark \default f'8->\f aes'8-. bes'8-. aes'8-> bes'8-. aes'8-. r2. | % 17
  ges'8-> ces''8-. ees''8-. ces''8-> ees''8-. ces''8-. r2. | % 18
  f'8-> bes'8-. d''8-. bes'8-> d''8-. bes'8-. r2. | % 19
  ges'8-> bes'8-. ees''8-. ges''8-> ees''8-. bes'8-. r2. | % 20
  f'8->\< aes'8-. bes'8-. aes'8-> bes'8-. aes'8-. r2. | % 21
  ges'8-> bes'8-. ees''8-. bes'8-> ees''8-. bes'8-. r2. | % 22
  aes'8-> ces''8-. ees''8-. ces''8-> ees''8-. ces''8-. r2. | % 23
  f'8->\! bes'8-. d''8-. f''8-> d''8-. bes'8-. r2. | % 24
  \break
  \mark \default aes'8->\mf ces''8-. ees''8-. ces''8-> ees''8-. ces''8-. r2. | % 25
  f'8-> bes'8-. d''8-. bes'8-> d''8-. bes'8-. r2. | % 26
  f'8-> aes'8-. bes'8-. aes'8-> bes'8-. aes'8-. r2. | % 27
  ges'8-> ces''8-. ees''8-. ges''8-> ees''8-. ces''8-. r2. | % 28
  aes'8->\> ces''8-. ees''8-. ces''8-> ees''8-. ces''8-. r2. | % 29
  f'8-> aes'8-. des''8-. aes'8-> des''8-. aes'8-. r2. | % 30
  f'8->^\markup { \italic "rit." } aes'8-. bes'8-. aes'8-> bes'8-. aes'8-. r2. | % 31
  ges'8->\!\mp bes'8-. ees''8-. ges''8-> ees''8-. bes'8-. r2. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 97" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 97" number = "97" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ces \major \tempo "Easy swing" 4 = 114 \mark \default r4. ces''8-.\mf r4. ees''8-. | % 1
  r8 ges'8-. r4. bes'8-. r8 des''8-. | % 2
  r4. des''8-. r8 bes'8-. r8 fes''8-. | % 3
  r4. ces''8-. r8 ees''8-. ges''8-. ees''8-. | % 4
  r4. ces''8-. r4. des''8-. | % 5
  r8 ges'8-. r4. bes'8-. r8 des''8-. | % 6
  r4. des''8-. r8 bes'8-. r8 fes''8-. | % 7
  r4. ces''8-. r8 ees''8-. ges''8-. ees''8-. | % 8
  \break
  \mark \default r4. ces''8-.\mp r4. des''8-. | % 9
  r8 ges'8-. r4. bes'8-. r8 des''8-. | % 10
  r4. des''8-. r8 bes'8-. r8 fes''8-. | % 11
  r4. ces''8-. r8 ees''8-. aes''8-. ees''8-. | % 12
  r4. ces''8-.\< r4. des''8-. | % 13
  r8 ges'8-. r4. bes'8-. r8 des''8-. | % 14
  r4. ees''8-. r8 ces''8-. r8 ges''8-. | % 15
  r4. bes'8-.\! r8 des''8-. ges''8-. des''8-. | % 16
  \break
  \key b \major \mark \default r4. b'8-.\f r4. dis''8-. | % 17
  r8 fis'8-. r4. ais'8-. r8 cis''8-. | % 18
  r4. dis''8-. r8 b'8-. r8 fis''8-. | % 19
  r4. ais'8-. r8 cis''8-. e''8-. cis''8-. | % 20
  r4. b'8-.\< r4. dis''8-. | % 21
  r8 gis'8-. r4. b'8-. r8 e''8-. | % 22
  r4. e''8-. r8 cis''8-. r8 gis''8-. | % 23
  r4. ais'8-.\! r8 cis''8-. fis''8-. cis''8-. | % 24
  \break
  \mark \default r4. b'8-.\mf r4. dis''8-. | % 25
  r8 gis'8-. r4. b'8-. r8 e''8-. | % 26
  r4. cis''8-. r8 ais'8-. r8 fis''8-. | % 27
  r4. ais'8-. r8 cis''8-. e''8-. cis''8-. | % 28
  r4. b'8-.\> r4. dis''8-. | % 29
  r8 gis'8-. r4. cis''8-. r8 e''8-. | % 30
  r4. cis''8-.^\markup { \italic "rit." } r8 ais'8-. r8 fis''8-. | % 31
  r4. b'8-.\!\mp r8 dis''8-. fis''8-. dis''8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 98" number = "98" opus = "Gentle figures above the ground bass; fit them between the other lines and let each note ring." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key ges \major \tempo "Moderato" 4 = 60 \mark \default ges''2--\p des''2-- r4 | % 1
  f''2-- aes''2-- r4 | % 2
  ges''2-- ees''2-- r4 | % 3
  f''2-- bes''2-- r4 | % 4
  ges''2-- ees''2-- r4 | % 5
  ges''2-- bes''2-- r4 | % 6
  ges''2-- ees''2-- r4 | % 7
  f''2-- aes''2-- r4 | % 8
  \break
  \mark \default ges'4--\mp bes'4-- des''4-- ges''4-- bes''4-- | % 9
  f''4-- des''4-- aes'4-- f'4-- des'''4-- | % 10
  ges'4-- bes'4-- ees''4-- ges''4-- bes''4-- | % 11
  f''4-- des''4-- bes'4-- f'4-- des'''4-- | % 12
  ges'4--\< ces''4-- ees''4-- ges''4-- ces'''4-- | % 13
  ges''4-- des''4-- bes'4-- ges'4-- des'''4-- | % 14
  ges'4-- ces''4-- ees''4-- ges''4-- ces'''4-- | % 15
  f''4--\! des''4-- aes'4-- f'4-- des'''4-- | % 16
  \break
  \tempo "Più mosso" 4 = 64 \mark \default ges'4--\mf bes'4-- des''4-- ges''4-- bes''4-- | % 17
  f''4-- des''4-- aes'4-- f'4-- des'''4-- | % 18
  ges'4-- bes'4-- ees''4-- ges''4-- bes''4-- | % 19
  f''4-- des''4-- bes'4-- f'4-- des'''4-- | % 20
  ges'4--\< ces''4-- ees''4-- ges''4-- ces'''4-- | % 21
  ges''4-- des''4-- bes'4-- ges'4-- des'''4-- | % 22
  ges'4-- ces''4-- ees''4-- ges''4-- ces'''4-- | % 23
  f''4--\! des''4-- aes'4-- f'4-- des'''4-- | % 24
  \break
  \mark \default ges'4--\f bes'4-- des''4-- ges''4-- bes''4-- | % 25
  f''4-- des''4-- aes'4-- f'4-- des'''4-- | % 26
  ges'4-- bes'4-- ees''4-- ges''4-- bes''4-- | % 27
  f''4-- des''4-- bes'4-- f'4-- des'''4-- | % 28
  ges'4--\> ces''4-- ees''4-- ges''4-- ces'''4-- | % 29
  ges''4-- des''4-- bes'4-- ges'4-- des'''4-- | % 30
  f'4--^\markup { \italic "rit." } aes'4-- des''4-- f''4-- aes''4-- | % 31
  ges''4--\!\mp des''4-- bes'4-- ges'4-- des'''4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 99" instrument = \markup { Mallets (bells / xylophone) — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 99" number = "99" opus = "Play the written figures steadily over the entries; stay quiet enough that the tune is always heard." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \minor \tempo "Moderato" 4 = 88 \mark \default ges''2--\mp ees''2-- | % 1
  aes''2-- ces'''2-- | % 2
  f''2-- des''2-- | % 3
  f''2-- bes''2-- | % 4
  ges''2-- ees''2-- | % 5
  aes''2-- ces'''2-- | % 6
  f''2-- des''2-- | % 7
  f''2-- bes''2-- | % 8
  \break
  \mark \default r4 ees''4-. r4 ges''4-. | % 9
  r4 aes''4-. r4 ees''4-. | % 10
  r4 des''4-. r4 f''4-. | % 11
  r4 f''4-. r4 d''4-. | % 12
  r4 ees''4-.\< r4 ges''4-. | % 13
  r4 aes''4-. r4 ees''4-. | % 14
  r4 des''4-. r4 f''4-. | % 15
  r4 f''4-.\! r4 d''4-. | % 16
  \break
  \mark \default ges'4--\mf bes'4-- ees''4-- ges''4-- | % 17
  aes''4-- ees''4-- ces''4-- aes'4-- | % 18
  f'4-- aes'4-- des''4-- f''4-- | % 19
  f''4-- d''4-- bes'4-- f'4-- | % 20
  ges'4--\< bes'4-- ees''4-- ges''4-- | % 21
  aes''4-- ees''4-- ces''4-- aes'4-- | % 22
  f'4-- aes'4-- des''4-- f''4-- | % 23
  f''4--\! d''4-- bes'4-- f'4-- | % 24
  \break
  \mark \default ges''4-.\f ees''2-- bes''4-. | % 25
  aes''4-. ees''2-- ces'''4-. | % 26
  f''4-. des''2-- aes''4-. | % 27
  f''4-. d''2-- bes''4-. | % 28
  ges''4-.\> ees''2-- bes''4-. | % 29
  aes''4-. ees''2-- ces'''4-. | % 30
  f''4-.^\markup { \italic "rit." } d''2-- bes''4-. | % 31
  ges''4-.\!\mp ees''2-- bes''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 100" number = "100" opus = "Bright, accented notes that ring above the band; play the written figures exactly in time with the brass." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ais \minor \tempo "Allegro maestoso" 2 = 54 \mark \default eis''4--\f r4 cis''4-- r4 | % 1
  bis''4-- r4 gis''4-- r4 | % 2
  dis''4-- r4 bis'4-- r4 | % 3
  ais''4-- r4 eis''4-- r4 | % 4
  fis''4-- r4 cis''4-- r4 | % 5
  bis''4-- r4 gis''4-- r4 | % 6
  dis''4-- r4 bis'4-- r4 | % 7
  ais''4-- r4 eis''4-- r4 | % 8
  \break
  \key des \major \mark \default f''4-.\mp des''2-- aes''4-. | % 9
  ges''4-. ees''2-- bes''4-. | % 10
  ees''4-. c''2-- ges''4-. | % 11
  f''4-. des''2-- aes''4-. | % 12
  f''4-.\< des''2-- bes''4-. | % 13
  ees''4-. c''2-- ges''4-. | % 14
  f''4-. des''2-- aes''4-. | % 15
  f''4-.\! des''2-- aes''4-. | % 16
  \break
  \key bes \minor \tempo "Più mosso" 2 = 58 \mark \default f'4--\f bes'4-- des''4-- f''4-- | % 17
  ees''4-- c''4-- a'4-- f'4-- | % 18
  f'4-- bes'4-- des''4-- f''4-- | % 19
  ges''4-- ees''4-- bes'4-- ges'4-- | % 20
  f'4--\< a'4-- c''4-- ees''4-- | % 21
  ges''4-- des''4-- bes'4-- ges'4-- | % 22
  ges'4-- bes'4-- ees''4-- ges''4-- | % 23
  f''4--\! c''4-- a'4-- f'4-- | % 24
  \break
  \mark \default r4 bes'4-.\ff r4 des''4-. | % 25
  r4 des''4-. r4 ges''4-. | % 26
  r4 a'4-. r4 c''4-. | % 27
  f'4-> a'4-. c''4-. ees''4-. | % 28
  r4 bes'4-.\> r4 des''4-. | % 29
  r4 ees''4-. r4 aes''4-. | % 30
  r4 a'4-.^\markup { \italic "rit." } r4 c''4-. | % 31
  f'4->\!\mp bes'4-. des''4-. f''4-. | % 32
 \bar "|." } }
 } }

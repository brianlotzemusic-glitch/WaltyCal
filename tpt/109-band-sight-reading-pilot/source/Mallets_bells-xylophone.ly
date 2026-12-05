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

\bookpart { \header { title = "No. 1" instrument = \markup { Mallets (bells / xylophone) — Year 1 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Your part is the shimmer above the chorale: single bell-like tones on chord tones, one or two per chord. Strike each note cleanly and let it ring; never play louder than the winds, and listen so your notes land exactly with the chord changes." } \new Staff { \clef treble \compressMMRests \time 4/4 \key bes \major \tempo "Andante" 4 = 72 \mark \default bes'4--\mp r4 f''4-- r4 | % 1
  g'4-- r4 g''4-- r4 | % 2
  g''4-- r4 a''4-- r4 | % 3
  a'4-- r4 a''4-- r4 | % 4
  bes'4-- r4 f''4-- r4 | % 5
  g'4-- r4 g''4-- r4 | % 6
  g''4-- r4 a''4-- r4 | % 7
  d''4-- r4 bes'4-- r4 | % 8
  \break
  \mark \default bes'4--\mf r4 f''4-- r4 | % 9
  g'4-- r4 g''4-- r4 | % 10
  g''4-- r4 a''4-- r4 | % 11
  a'4-- r4 a''4-- r4 | % 12
  bes'4-- r4 f''4-- r4 | % 13
  g'4-- r4 g''4-- r4 | % 14
  g''4-- r4 a''4-- r4 | % 15
  d''4-- r4 bes'4-- r4 | % 16
  \break
  \key g \minor \mark \default g''4--\p^\markup { \italic "dolce" } r4 d''4-- r4 | % 17
  g'4-- r4 g''4-- r4 | % 18
  g''4-- r4 ees''4-- r4 | % 19
  a'4-- r4 a''4-- r4 | % 20
  g''4--\< r4 d''4-- r4 | % 21
  d''4-- r4 bes'4-- r4 | % 22
  g''4-- r4 ees''4-- r4 | % 23
  a'4--\! r4 a''4-- r4 | % 24
  \break
  \key bes \major \mark \default bes'4--\f r4 f''4-- r4 | % 25
  g'4-- r4 g''4-- r4 | % 26
  g''4-- r4 a''4-- r4 | % 27
  a'4-- r4 a''4-- r4 | % 28
  bes'4-- r4 f''4-- r4 | % 29
  g'4-- r4 g''4-- r4 | % 30
  g''4--^\markup { \italic "rit." } r4 a''4-- r4 | % 31
  d''4--\mf r4 bes'4-- r4 | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 25" opus = "You add the sparkle to the waltz. Play the light broken-chord figures on beats 2 and 3 (and the busier bars in between) with a soft, even touch, keeping the tempo steady and the notes short and bright." } \new Staff { \clef treble \compressMMRests \time 3/4 \key f \major \tempo "Moderato waltz" 4 = 120 \mark \default r4 c''4-.\mf f''4-. | % 1
  r4 a'8-. c''8-. f''8-. c''8-. | % 2
  r4 bes'4-. c''4-. | % 3
  r4 a'8-. c''8-. f''8-. c''8-. | % 4
  r4 d''4-. f''4-. | % 5
  r4 g'8-. bes'8-. d''8-. bes'8-. | % 6
  r4 bes'4-. c''4-. | % 7
  r4 a'8-. c''8-. f''8-. c''8-. | % 8
  \break
  \mark \default r4 c''4-.\f f''4-. | % 9
  r4 a'8-. c''8-. f''8-. c''8-. | % 10
  r4 bes'4-. c''4-. | % 11
  r4 a'8-. c''8-. f''8-. c''8-. | % 12
  r4 d''4-. f''4-. | % 13
  r4 g'8-. bes'8-. d''8-. bes'8-. | % 14
  r4 bes'4-. c''4-. | % 15
  r4 a'8-. c''8-. f''8-. c''8-. | % 16
  \break
  \key bes \major \tempo "Più calmo" 4 = 108 \mark \default bes'4--\p^\markup { \italic "dolce" } r4 f''4-- | % 17
  g'4-- r4 g''4-- | % 18
  bes'4-- r4 f''4-- | % 19
  a''4-- r4 f''4-- | % 20
  g''4--\< r4 d''4-- | % 21
  g'4-- r4 g''4-- | % 22
  f''4--\! r4 ees''4-- | % 23
  d''4-- r4 bes'4-- | % 24
  \break
  \key f \major \tempo "A tempo" 4 = 120 \mark \default r4 c''4-.\mf f''4-. | % 25
  r4 a'8-. c''8-. f''8-. c''8-. | % 26
  r4 bes'4-. c''4-. | % 27
  r4 a'8-. c''8-. f''8-. c''8-. | % 28
  r4 d''4-.\< f''4-. | % 29
  r4 g'8-. bes'8-. d''8-. bes'8-. | % 30
  r4 bes'4-.\! c''4-. | % 31
  r4 a'8-.\f c''8-. f''8-. c''8-. | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 50" instrument = \markup { Mallets (bells / xylophone) — Year 1 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 50" opus = "You are the glitter on top of the march. Play the off-beat eighth notes short and bright, then the fuller ascending run at the end of each phrase; in the trio you take over the tune with the flutes, so change to a smooth, singing touch." } \new Staff { \clef treble \compressMMRests \time 2/4 \key ees \major \tempo "March" 4 = 116 \mark \default r8 bes'8-.\f r8 ees''8-. | % 1
  r8 ees''8-. r8 g''8-. | % 2
  r8 bes'8-. r8 d''8-. | % 3
  aes'8-> bes'8-. d''8-. f''8-. | % 4
  \mark \default r8 bes'8-.\mf r8 ees''8-. | % 5
  r8 ees''8-. r8 g''8-. | % 6
  r8 c''8-. r8 ees''8-. | % 7
  g'8-> bes'8-. ees''8-. g''8-. | % 8
  \break
  r8 bes'8-. r8 d''8-. | % 9
  r8 ees''8-. r8 g''8-. | % 10
  r8 bes'8-. r8 d''8-. | % 11
  g'8-> bes'8-. ees''8-. g''8-. | % 12
  \mark \default r8 c''8-.\f r8 ees''8-. | % 13
  r8 f''8-. r8 aes''8-. | % 14
  r8 bes'8-. r8 d''8-. | % 15
  g'8-> bes'8-. ees''8-. g''8-. | % 16
  \break
  r8 c''8-. r8 ees''8-. | % 17
  r8 f''8-. r8 aes''8-. | % 18
  r8 bes'8-. r8 d''8-. | % 19
  g'8-> bes'8-. ees''8-. g''8-. | % 20
  \key aes \major \tempo "Trio" 4 = 108 \mark \default c''4(\p^\markup { \italic "legato" } ees''4) | % 21
  des''4( aes'4) | % 22
  ees''4.( c''8) | % 23
  bes'4( g'4) | % 24
  \break
  aes'4( c''4) | % 25
  bes'4( des''4) | % 26
  ees''8 des''8 bes'8 g'8 | % 27
  aes'2 | % 28
  \key ees \major \tempo "Più mosso" 4 = 126 \mark \default r8 bes'8-.\ff^\markup { \italic "grandioso" } r8 d''8-. | % 29
  r8 ees''8-. r8 g''8-. | % 30
  r8 bes'8-. r8 d''8-. | % 31
  g'8-> bes'8-. ees''8-. g''8-. | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 75" opus = "Play the sparkling off-beat figures on the 'ands' in a relaxed swing (long, short), like a vibraphone comping. Keep them light and rhythmically exact so they ride on top of the drums." } \new Staff { \clef treble \compressMMRests \time 4/4 \key c \minor \tempo "Medium swing" 4 = 108 \mark \default r4. c''8-.\mf^\markup { \italic "swing eighths" } r4. ees''8-. | % 1
  r8 g'8-. r4. c''8-. r8 ees''8-. | % 2
  r4. f''8-. r8 c''8-. r8 aes''8-. | % 3
  r4. c''8-. r8 ees''8-. g''8-. ees''8-. | % 4
  r4. c''8-. r4. ees''8-. | % 5
  r8 g'8-. r4. b'8-. r8 d''8-. | % 6
  r4. ees''8-. r8 c''8-. r8 g''8-. | % 7
  r4. b'8-. r8 d''8-. f''8-. d''8-. | % 8
  \break
  \mark \default r4. c''8-. r4. ees''8-. | % 9
  r8 g'8-. r4. c''8-. r8 ees''8-. | % 10
  r4. f''8-. r8 c''8-. r8 aes''8-. | % 11
  r4. c''8-. r8 ees''8-. g''8-. ees''8-. | % 12
  r4. c''8-. r4. ees''8-. | % 13
  r8 g'8-. r4. b'8-. r8 d''8-. | % 14
  r4. ees''8-. r8 c''8-. r8 g''8-. | % 15
  r4. b'8-. r8 d''8-. f''8-. d''8-. | % 16
  \break
  \key ees \major \mark \default r4. bes'8-.\mp^\markup { \italic "bridge" } r4. ees''8-. | % 17
  r8 aes'8-. r4. c''8-. r8 ees''8-. | % 18
  r4. ees''8-. r8 bes'8-. r8 g''8-. | % 19
  r4. bes'8-. r8 d''8-. f''8-. d''8-. | % 20
  r4. c''8-.\< r4. f''8-. | % 21
  r8 aes'8-. r4. bes'8-. r8 d''8-. | % 22
  r4. ees''8-. r8 bes'8-. r8 g''8-. | % 23
  r4. b'8-.\! r8 d''8-. f''8-. d''8-. | % 24
  \break
  \key c \minor \mark \default r4. c''8-.\f r4. ees''8-. | % 25
  r8 g'8-. r4. c''8-. r8 ees''8-. | % 26
  r4. f''8-. r8 c''8-. r8 aes''8-. | % 27
  r4. c''8-. r8 ees''8-. g''8-. ees''8-. | % 28
  r4. c''8-. r4. ees''8-. | % 29
  r8 g'8-. r4. b'8-. r8 d''8-. | % 30
  r4. d''8-.^\markup { \italic "rit." } r8 b'8-. r8 f''8-. | % 31
  r4. c''8-.\mf r8 ees''8-. g''8-. ees''8-. | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 100" instrument = \markup { Mallets (bells / xylophone) — Year 1 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 100" opus = "One broken-chord pattern, four different characters: bouncy in the jigs, soft and ringing in the hymn (single chimes on chord tones), bold in the maestoso. Change your stroke and volume at each letter and keep each pattern perfectly even." } \new Staff { \clef treble \compressMMRests \time 6/8 \key f \minor \tempo "Jig tempo" 4. = 84 \mark \default aes'8->\mf^\markup { \italic "dancing" } c''8-. f''8-. c''8-> f''8-. c''8-. | % 1
  aes'8-> c''8-. f''8-. c''8-> f''8-. c''8-. | % 2
  bes'8-> des''8-. f''8-. des''8-> f''8-. des''8-. | % 3
  aes'8-> c''8-. f''8-. aes''8-> f''8-. c''8-. | % 4
  g'8-> c''8-. e''8-. c''8-> e''8-. c''8-. | % 5
  aes'8-> c''8-. f''8-. c''8-> f''8-. c''8-. | % 6
  g'8-> c''8-. e''8-. c''8-> e''8-. c''8-. | % 7
  aes'8-> c''8-. f''8-. aes''8-> f''8-. c''8-. | % 8
  \break
  \key aes \major \tempo "Lyrical" 4. = 72 \mark \default aes''4--\p^\markup { \italic "legato" } r4 ees''4-- | % 9
  aes'4-- r4 aes''4-- | % 10
  aes''4-- r4 f''4-- | % 11
  g'4-- r4 g''4-- | % 12
  aes''4--\< r4 ees''4-- | % 13
  aes'4-- r4 aes''4-- | % 14
  bes'4-- r8 g''4-- r8 | % 15
  aes'4--\! r4 aes''4-- | % 16
  \break
  \time 2/2 \key ees \major \tempo "Maestoso" 2 = 80 \mark \default r4 bes'4-.\f r4 ees''4-. | % 17
  r4 ees''4-. r4 aes''4-. | % 18
  r4 bes'4-. r4 d''4-. | % 19
  g'4-> bes'4-. ees''4-. g''4-. | % 20
  r4 bes'4-. r4 ees''4-. | % 21
  r4 ees''4-. r4 aes''4-. | % 22
  r4 bes'4-. r4 d''4-. | % 23
  g'4-> bes'4-. ees''4-. g''4-. | % 24
  \break
  \time 6/8 \key f \minor \tempo "Più mosso" 4. = 96 \mark \default aes'8-> c''8-. f''8-. c''8-> f''8-. c''8-. | % 25
  aes'8-> c''8-. f''8-. c''8-> f''8-. c''8-. | % 26
  bes'8-> des''8-. f''8-. des''8-> f''8-. des''8-. | % 27
  aes'8-> c''8-. f''8-. aes''8-> f''8-. c''8-. | % 28
  g'8->\< c''8-. e''8-. c''8-> e''8-. c''8-. | % 29
  aes'8-> c''8-. f''8-. c''8-> f''8-. c''8-. | % 30
  g'8->\! c''8-. e''8-. c''8-> e''8-. c''8-. | % 31
  aes'8->\ff c''8-. f''8-. aes''8-> f''8-. c''8-. | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 60" instrument = \markup { Mallets (bells / xylophone) — Year 2 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 60" opus = "You play the montuno-style off-beat figures that make the groove dance. Keep each note short and exact on the 'ands', lock with the clave and the bass line, and stay light enough that the melody always speaks." } \new Staff { \clef treble \compressMMRests \time 4/4 \key d \minor \tempo "Latin groove" 4 = 112 \mark \default r8 d''8-.\mf^\markup { \italic "light and bouncy" } r8 f''8-. r8 d''8-. r8 a''8-. | % 1
  r8 f''8-. r8 d''8-. r4 a''8-. f''8-. | % 2
  r8 bes'8-. r8 d''8-. r8 bes'8-. r8 g''8-. | % 3
  r8 cis''8-. r8 a'8-. r4 e''8-. cis''8-. | % 4
  r8 d''8-. r8 f''8-. r8 d''8-. r8 a''8-. | % 5
  r8 f''8-. r8 d''8-. r4 bes''8-. f''8-. | % 6
  r8 bes'8-. r8 d''8-. r8 bes'8-. r8 g''8-. | % 7
  r8 cis''8-. r8 a'8-. r4 e''8-. cis''8-. | % 8
  \break
  \key f \major \mark \default r8 c''8-.\mp^\markup { \italic "sing" } r8 f''8-. r8 c''8-. r8 a''8-. | % 9
  r8 f''8-. r8 d''8-. r4 bes''8-. f''8-. | % 10
  r8 bes'8-. r8 c''8-. r8 bes'8-. r8 e''8-. | % 11
  r8 f''8-. r8 c''8-. r4 a''8-. f''8-. | % 12
  r8 d''8-.\< r8 f''8-. r8 d''8-. r8 a''8-. | % 13
  r8 d''8-. r8 bes'8-. r4 g''8-. d''8-. | % 14
  r8 bes'8-. r8 c''8-. r8 bes'8-. r8 e''8-. | % 15
  r8 f''8-.\! r8 c''8-. r4 a''8-. f''8-. | % 16
  \break
  \key d \minor \mark \default r8 d''8-.\f r8 f''8-. r8 d''8-. r8 a''8-. | % 17
  r8 f''8-. r8 d''8-. r4 a''8-. f''8-. | % 18
  r8 bes'8-. r8 d''8-. r8 bes'8-. r8 g''8-. | % 19
  r8 cis''8-. r8 a'8-. r4 e''8-. cis''8-. | % 20
  r8 d''8-. r8 f''8-. r8 d''8-. r8 a''8-. | % 21
  r8 f''8-. r8 d''8-. r4 bes''8-. f''8-. | % 22
  r8 bes'8-. r8 d''8-. r8 bes'8-. r8 g''8-. | % 23
  r8 cis''8-. r8 a'8-. r4 e''8-. cis''8-. | % 24
  \break
  \key d \major \mark \default r8 a'8-.^\markup { \italic "brighter" } r8 d''8-. r8 a'8-. r8 fis''8-. | % 25
  r8 d''8-. r8 b'8-. r4 fis''8-. d''8-. | % 26
  r8 b'8-. r8 d''8-. r8 b'8-. r8 g''8-. | % 27
  r8 cis''8-. r8 a'8-. r4 e''8-. cis''8-. | % 28
  r8 a'8-. r8 d''8-. r8 a'8-. r8 fis''8-. | % 29
  r8 e''8-. r8 b'8-. r4 g''8-. e''8-. | % 30
  r8 a'8-. r8 cis''8-. r8 a'8-. r8 e''8-. | % 31
  r8 d''8-.\ff r8 a'8-. r4 fis''8-. d''8-. | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 80" instrument = \markup { Mallets (bells / xylophone) — Year 3 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 80" opus = "Play the straight eighth-note riff with firm accents on the beat, locking with the bass line and the drums. Your bright sound cuts through the band, so keep the volume balanced and the eighths perfectly even." } \new Staff { \clef treble \compressMMRests \time 4/4 \key e \minor \tempo "Driving rock" 4 = 126 \mark \default g'8->\mf^\markup { \italic "straight eighths" } e''8-. g'8-> e''8-. g'8-> e''8-. b'8-> e''8-. | % 1
  c''8-> g''8-. c''8-> g''8-. c''8-> g''8-. e''8-> g''8-. | % 2
  g'8-> d''8-. g'8-> d''8-. g'8-> d''8-. b'8-> d''8-. | % 3
  a'8-> fis''8-. a'8-> fis''8-. a'8-> fis''8-. d''8-> fis''8-. | % 4
  g'8-> e''8-. g'8-> e''8-. g'8-> e''8-. b'8-> e''8-. | % 5
  c''8-> g''8-. c''8-> g''8-. c''8-> g''8-. e''8-> g''8-. | % 6
  a'8-> e''8-. a'8-> e''8-. a'8-> e''8-. c''8-> e''8-. | % 7
  b'8-> fis''8-. b'8-> fis''8-. b'8-> fis''8-. dis''8-> fis''8-. | % 8
  \break
  \key g \major \mark \default g'8->\f^\markup { \italic "chorus: open up" } d''8-. g'8-> d''8-. g'8-> d''8-. b'8-> d''8-. | % 9
  a'8-> fis''8-. a'8-> fis''8-. a'8-> fis''8-. d''8-> fis''8-. | % 10
  g'8-> e''8-. g'8-> e''8-. g'8-> e''8-. b'8-> e''8-. | % 11
  c''8-> g''8-. c''8-> g''8-. c''8-> g''8-. e''8-> g''8-. | % 12
  g'8->\< d''8-. g'8-> d''8-. g'8-> d''8-. b'8-> d''8-. | % 13
  a'8-> fis''8-. a'8-> fis''8-. a'8-> fis''8-. d''8-> fis''8-. | % 14
  g'8-> e''8-. g'8-> e''8-. g'8-> e''8-. c''8-> e''8-. | % 15
  a'8->\! fis''8-. a'8-> fis''8-. a'8-> fis''8-. d''8-> fis''8-. | % 16
  \break
  \key e \minor \mark \default g'8->\mp e''8-. g'8-> e''8-. g'8-> e''8-. b'8-> e''8-. | % 17
  c''8-> g''8-. c''8-> g''8-. c''8-> g''8-. e''8-> g''8-. | % 18
  g'8-> d''8-. g'8-> d''8-. g'8-> d''8-. b'8-> d''8-. | % 19
  a'8-> fis''8-. a'8-> fis''8-. a'8-> fis''8-. d''8-> fis''8-. | % 20
  g'8->\< e''8-. g'8-> e''8-. g'8-> e''8-. b'8-> e''8-. | % 21
  c''8-> g''8-. c''8-> g''8-. c''8-> g''8-. e''8-> g''8-. | % 22
  a'8-> e''8-. a'8-> e''8-. a'8-> e''8-. c''8-> e''8-. | % 23
  b'8->\! g''8-. b'8-> g''8-. b'8-> g''8-. e''8-> g''8-. | % 24
  \break
  \key a \major \mark \default a'8->\ff^\markup { \italic "key change: lift" } e''8-. a'8-> e''8-. a'8-> e''8-. cis''8-> e''8-. | % 25
  b'8-> gis''8-. b'8-> gis''8-. b'8-> gis''8-. e''8-> gis''8-. | % 26
  fis'8-> cis''8-. fis'8-> cis''8-. fis'8-> cis''8-. a'8-> cis''8-. | % 27
  a'8-> fis''8-. a'8-> fis''8-. a'8-> fis''8-. d''8-> fis''8-. | % 28
  a'8-> e''8-. a'8-> e''8-. a'8-> e''8-. cis''8-> e''8-. | % 29
  b'8-> gis''8-. b'8-> gis''8-. b'8-> gis''8-. e''8-> gis''8-. | % 30
  fis'8-> d''8-. fis'8-> d''8-. fis'8-> d''8-. a'8-> d''8-. | % 31
  b'8-> gis''8-. b'8-> gis''8-. b'8-> gis''8-. e''8-> gis''8-. | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 100" instrument = \markup { Mallets (bells / xylophone) — Year 4 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 100" opus = "You outline the groups of the odd meters with a broken-chord ostinato: strong on the first note of each group in 7/8 (2+2+3) and 5/4 (3+2), softer between. In the finale the pattern becomes a bright, steady march sparkle." } \new Staff { \clef treble \compressMMRests \time 2,2,3 7/8 \key c \minor \tempo "Driving" 4 = 96 \mark \default g'8->\mf^\markup { \italic "2 + 2 + 3" } c''8-. c''8-> ees''8-. ees''8-> g''8-. c'''8-. | % 1
  c''8-> ees''8-. ees''8-> g''8-. g''8-> c'''8-. g'8-. | % 2
  f'8-> aes'8-. aes'8-> c''8-. c''8-> f''8-. aes''8-. | % 3
  c''8-> ees''8-. ees''8-> g''8-. g''8-> c'''8-. g'8-. | % 4
  aes'8-> c''8-. c''8-> ees''8-. ees''8-> aes''8-. c'''8-. | % 5
  g'8-> b'8-. b'8-> d''8-. d''8-> f''8-. g''8-. | % 6
  f'8-> g'8-. g'8-> b'8-. b'8-> d''8-. f''8-. | % 7
  c''8-> ees''8-. ees''8-> g''8-. g''8-> c'''8-. g'8-. | % 8
  \break
  \time 3,2 5/4 \key g \minor \tempo "Lyrical" 4 = 72 \mark \default g''4--\p^\markup { \italic "legato" } r4 d''4-- r2 | % 9
  fis''4-- r4 d''4-- r2 | % 10
  g''4-- r4 ees''4-- r2 | % 11
  c'''4-- r4 g''4-- r2 | % 12
  g''4--\< r4 d''4-- r2 | % 13
  c'''4-- r4 g''4-- r2 | % 14
  d''4-- r4 c''4-- r2 | % 15
  bes''4--\! r4 g''4-- r2 | % 16
  \break
  \time 2,2,3 7/8 \key c \minor \tempo "Tempo I" 4 = 96 \mark \default g'8->\f c''8-. c''8-> ees''8-. ees''8-> g''8-. c'''8-. | % 17
  c''8-> ees''8-. ees''8-> g''8-. g''8-> c'''8-. g'8-. | % 18
  f'8-> aes'8-. aes'8-> c''8-. c''8-> f''8-. aes''8-. | % 19
  c''8-> ees''8-. ees''8-> g''8-. g''8-> c'''8-. g'8-. | % 20
  aes'8-> c''8-. c''8-> ees''8-. ees''8-> aes''8-. c'''8-. | % 21
  g'8-> b'8-. b'8-> d''8-. d''8-> f''8-. g''8-. | % 22
  f'8-> g'8-. g'8-> b'8-. b'8-> d''8-. f''8-. | % 23
  c''8-> ees''8-. ees''8-> g''8-. g''8-> c'''8-. g'8-. | % 24
  \break
  \time 4/4 \key b \major \tempo "Maestoso" 4 = 76 \mark \default r4 b'4-. r4 dis''4-. | % 25
  r4 e''4-. r4 gis''4-. | % 26
  r4 ais'4-. r4 cis''4-. | % 27
  fis'4-> b'4-. dis''4-. fis''4-. | % 28
  r4 b'4-.\< r4 dis''4-. | % 29
  r4 e''4-. r4 gis''4-. | % 30
  r4 ais'4-. r4 cis''4-. | % 31
  fis'4->\!\ff b'4-. dis''4-. fis''4-. | % 32
 \bar "|." }
 } }

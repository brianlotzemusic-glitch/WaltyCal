# How I would generate 500 examples that sing (honest plan, for the owner to decide)

## The risk
Rules can make every measure correct (sums, ranges, harmony, transposition). They cannot make a tune good. A purely random or rule-driven melody generator produces correct, forgettable tunes; the 8 examples
so far sound like music only because I wrote each tune by hand as scale degrees with a chord plan. Writing 500 of those one by one is possible but is the slowest and most expensive way.
I cannot hear: I can measure a tune (range, leaps, contour, repetition, cadence), not enjoy it. A person has to listen to a sample. That is the main risk of the whole project.

## The plan: author seeds by hand, let the machine do the rest
1. **Seed library (hand-written, the creative core).** About 250 eight-bar tune-and-chord seeds in scale-degree notation, 20 or so per style (chorale, hymn, folk song, waltz, march,
   swing, Latin, rock, fanfare, ballad, fugato subject, dance, odd-meter), each tagged with its mode, meter and the Levels it suits. Degree notation means one seed fits every key.
2. **Piece builder (code).** Forms (A B A', A B C coda, A A' B A ...), picks seeds for the sections, transposes to the key the book calls for, applies variation operators
   (sequence, inversion, augmentation/diminution, rhythmic displacement, fragmentation, register shift, mode change), changes key/meter/tempo between sections, and dresses the rhythm for the Level
   (eighth pairs, syncopation, sixteenths, triplets as the Level allows). Accompaniment, bass lines, percussion and mallets already exist; the role plan rotates so every section gets melody and support parts.
3. **Generate-and-score.** 20 or more candidates per example, scored on melodic metrics (one climax, mostly stepwise with resolved leaps, motif recurrence, cadence on a stable degree, singable range, rhythmic interest);
   the best one is kept. Every candidate must pass all the automatic checks; new checks: key coverage (all 24 keys appear in each Upper book), no seed reused twice in a book, level and ladder compliance.
4. **Human ear.** For each book I produce MP3s of every 5th example and the owner (or a band director) listens. Tunes they dislike go back to me to rewrite as new seeds; the generator then redoes the book.
5. **Build and QA.** Per book about 7 minutes of compute (LilyPond), then the visual inspector at every 10th example. No audio is shipped in the product.

Honest limits: 250 seeds across 500 examples means each seed is used about twice, in different keys, forms and styles. A trained ear may notice family resemblance; more seeds reduce it (each extra 100 seeds costs roughly one more session).

## Time and usage (my estimates; I cannot see the owner's usage meter, so I count sessions like today's)
- Today's pilot (engine, 8 examples, all documents, cover) took one very long session spread over several context windows.
- Phase A, builder, variation operators, scoring, new checks: about 2 sessions.
- Phase B, writing the seed library: about 3 sessions (the most expensive part, and the part that decides quality).
- Phase C, Foundation book end to end, listening review, revisions: about 2 sessions.
- Phases D-G, each Upper book: about 1 session each (builder runs, listening review, revisions, QA), 4 in all.
- Total: roughly **11 to 14 sessions like today's, over one to two weeks**, if the owner's listening reviews come back within a day or two. Compute (LilyPond, checks) is minutes per book and costs almost no usage;
  usage goes into writing seeds, the code, and review rounds. Image generation is not needed (covers are typographic).

## Options
- **A (recommended): staged.** Build the builder and about 60 seeds, produce the **Foundation** book only, and let the owner listen before anything else. If it does not sing, I have spent about a quarter of the total and we change course.
- **B: all five at once.** Fastest, but a bad tune family would be found late.
- **C: hand-write every tune (no generator).** Highest quality per piece and highest usage (roughly 3 times option A); not recommended.

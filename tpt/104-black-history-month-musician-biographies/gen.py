#!/usr/bin/env python3
"""Black History Month Music Biographies (TpT 104): build the resource and verify it.

    python3 gen.py           build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --check   verify facts-in-text, counts, answer keys, reading level, layout, pages, fonts and files

Every musician is one `M` record: dates, places, reading passage, milestones, vocabulary and six questions.
The reading page, the question page and the answer key are drawn from the same record. `--check` does not trust
that data: it re-parses the rendered HTML, recomputes every numeric answer from the years in the passage, confirms
that every question's evidence is quoted in the passage, measures word counts and reading level, and measures the
laid-out pages in Chromium for overflow. The PDF has no images at all (no portraits, no drawn people or instruments).
Facts and where to verify them: FACTS.md.
"""
import json
import os
import re
import subprocess
import sys
from dataclasses import dataclass, field
from datetime import date
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
TPT = os.path.dirname(HERE)
FONTS = os.path.join(TPT, "fonts")
BUILD = os.path.join(HERE, "build")
RENDER_JS = os.path.join(TPT, "tools", "render.js")

SLUG = "black-history-month-musician-biographies"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")
FACTS = os.path.join(HERE, "FACTS.md")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#B3261E"   # deep red: the one accent of this product
DISCLOSURE = "Created with the help of digital and AI tools. Notation and answer keys are verified before release."
TITLE = "Music Biographies"
LONG_TITLE = "Black History Month Music Biographies"
TITLE_TPT = "Black History Month Music Biographies | Reading Passages with Questions | Gr 4-8"
NOTE_JOPLIN = "Scott Joplin's birth year is given as “about 1868” because sources differ."


# ------------------------------------------------------------------ the data
@dataclass
class Q:
    kind: str            # mc | sa | calc | open
    q: str
    ans: str             # text shown in the key
    ev: list = field(default_factory=list)      # strings that must appear in the passage
    opts: list = field(default_factory=list)    # mc options (a, b, c)
    right: int = -1      # mc: index of the right option
    years: tuple = ()    # calc: (y1, y2): ans is the difference
    dates: tuple = ()    # calc by date: (date1, date2) whole years between


@dataclass
class M:
    key: str
    name: str
    born_year: int
    died_year: int
    born_text: str       # as printed on the fact strip
    died_text: str
    known: str
    place_tokens: list   # must appear in the passage
    paras: list
    vocab: list          # (term, definition)
    miles: list          # (year, label), chronological, 6 items incl. birth and death
    qs: list


MUSICIANS = [
    M("joplin", "Scott Joplin", 1868, 1917, "About 1868 · northeast Texas", "April 1, 1917 · New York City",
      "Ragtime composer and pianist", ["Texarkana", "Sedalia", "New York City", "April 1, 1917"],
      ["Scott Joplin was an American composer and pianist. He was born around 1868 in northeast Texas and grew up in Texarkana. As a young man he traveled and played piano in towns of the Mississippi Valley. In the 1890s he settled in Sedalia, Missouri, where he played, taught and wrote music.",
       "Joplin is best known for ragtime. Ragtime is piano music with a bouncy, syncopated rhythm. In syncopation, the melody often lands between the steady beats played by the left hand. In 1899 a Sedalia publisher printed his “Maple Leaf Rag.” People bought the sheet music and played it at home and in dance halls across the country. In 1902 he published “The Entertainer,” which many people still know today.",
       "Joplin wanted ragtime to be taken seriously as an art form. He wrote many piano pieces, and he also wrote an opera called “Treemonisha,” published in 1911. The first full staging of the opera was in 1972, long after his death.",
       "Joplin died in New York City on April 1, 1917. In 1976 he received a special Pulitzer Prize citation for his contribution to American music."],
      [("ragtime", "piano music with a bouncy, syncopated rhythm"), ("syncopated", "with accents that land between the main beats"),
       ("opera", "a story told through singing, with an orchestra")],
      [(1868, "Born in northeast Texas (about)"), (1899, "“Maple Leaf Rag” is published"), (1902, "“The Entertainer” is published"),
       (1911, "“Treemonisha” is published"), (1917, "Dies in New York City"), (1976, "Special Pulitzer citation")],
      [Q("mc", "What kind of music is Scott Joplin best known for?", "b) ragtime", ["best known for ragtime"],
         ["marching band music", "ragtime", "church hymns"], 1),
       Q("sa", "In which Missouri town did a publisher print “Maple Leaf Rag”?", "Sedalia (a Sedalia publisher printed it in 1899).", ["Sedalia publisher printed his"]),
       Q("calc", "How many years passed between “Maple Leaf Rag” (1899) and the publication of “Treemonisha” (1911)?", "12 years (1911 − 1899).", ["1899", "1911"], years=(1899, 1911)),
       Q("sa", "What is special about the rhythm of ragtime?", "It is syncopated: the melody often lands between the steady beats played by the left hand.", ["between the steady beats"]),
       Q("sa", "Besides piano pieces, what large work did Joplin write to show that ragtime could be serious music?", "An opera called “Treemonisha” (published in 1911).", ["he also wrote an opera"]),
       Q("open", "MUSIC CONNECTION. Tap a steady beat with one hand. With the other, clap a rhythm that lands between the taps. How does it feel, and how is it like ragtime?",
         "Answers will vary. Look for: one hand keeps a steady beat while the other plays off the beat (syncopation), the same way ragtime is built.")]),
    M("price", "Florence Price", 1887, 1953, "April 9, 1887 · Little Rock, Arkansas", "June 3, 1953 · Chicago, Illinois",
      "Composer, pianist and organist", ["Little Rock", "Chicago", "June 3, 1953", "New England Conservatory"],
      ["Florence Price was an American composer. She was born Florence Beatrice Smith on April 9, 1887, in Little Rock, Arkansas. Her mother, a music teacher, gave her first piano lessons. Florence went on to study at the New England Conservatory in Boston and graduated in 1906.",
       "She later taught music and raised a family. In 1927 she moved to Chicago, where she studied, taught and composed. She also worked as an organist and a piano teacher, and she wrote music for her students. Her own works include symphonies, piano pieces, organ music and songs.",
       "In 1932, her Symphony No. 1 in E minor won a composition prize from the Wanamaker Foundation. On June 15, 1933, the Chicago Symphony Orchestra performed it. It was the first time a major American orchestra performed a work by a Black woman composer. The third part of the symphony is a lively dance called a juba.",
       "Price died in Chicago on June 3, 1953. For many years her music was seldom played. In 2009 a collection of her papers and music was found in an abandoned house near Chicago. Today orchestras are performing and recording her music again."],
      [("symphony", "a long piece for a full orchestra, usually in several parts"), ("conservatory", "a school for training musicians"),
       ("composer", "a person who writes music")],
      [(1887, "Born in Little Rock, Arkansas"), (1906, "Graduates from the conservatory"), (1927, "Moves to Chicago"),
       (1932, "Symphony wins a prize"), (1933, "Chicago Symphony plays it"), (1953, "Dies in Chicago")],
      [Q("mc", "In which city did Florence Price move in 1927?", "c) Chicago", ["In 1927 she moved to Chicago"], ["Boston", "Little Rock", "Chicago"], 2),
       Q("sa", "Which orchestra performed Price's Symphony No. 1 in 1933?", "The Chicago Symphony Orchestra.", ["the Chicago Symphony Orchestra performed it"]),
       Q("calc", "How many years passed between her graduation (1906) and her move to Chicago (1927)?", "21 years (1927 − 1906).", ["1906", "1927"], years=(1906, 1927)),
       Q("sa", "What was special about the performance on June 15, 1933?", "It was the first time a major American orchestra performed a work by a Black woman composer.", ["first time a major American orchestra"]),
       Q("sa", "What happened in 2009, and why might it matter?", "A collection of her papers and music was found in an abandoned house near Chicago. It matters because it helped people play her music again (answers may vary).", ["In 2009 a collection of her papers and music was found"]),
       Q("open", "MUSIC CONNECTION. If your teacher plays a short orchestra recording, list the instrument families you hear (strings, woodwinds, brass, percussion). Which was easiest to pick out?",
         "Answers will vary. Accept any of strings, woodwinds, brass and percussion that match the recording, with a reason.")]),
    M("still", "William Grant Still", 1895, 1978, "May 11, 1895 · Woodville, Mississippi", "December 3, 1978 · Los Angeles, California",
      "Composer and conductor", ["Woodville", "Little Rock", "Los Angeles", "December 3, 1978"],
      ["William Grant Still was an American composer. He was born on May 11, 1895, in Woodville, Mississippi. He grew up in Little Rock, Arkansas, where his mother taught school. He studied at Wilberforce University in Ohio and at the Oberlin Conservatory. He also learned to arrange music for bands and orchestras.",
       "In 1930 Still wrote his Afro-American Symphony. It blends the blues, a style created by African Americans, with a symphony orchestra. The Rochester Philharmonic performed it in 1931. Orchestras still play it today.",
       "Still broke new ground. In 1936 he became the first African American to conduct a major symphony orchestra in the United States. He led the Los Angeles Philharmonic at the Hollywood Bowl. In 1949 the New York City Opera performed his opera “Troubled Island.” It was the first opera by an African American composer to be performed by a major American opera company.",
       "Many people called Still the “Dean of African American composers.” He wrote five symphonies and many other works. He lived in Los Angeles for many years and died there on December 3, 1978."],
      [("arrange", "to rewrite music for different instruments or voices"), ("blues", "a style of music created by African Americans"),
       ("conduct", "to lead an orchestra with hand movements")],
      [(1895, "Born in Woodville, Mississippi"), (1930, "Writes the Afro-American Symphony"), (1931, "Rochester Philharmonic plays it"),
       (1936, "Conducts in Los Angeles"), (1949, "“Troubled Island” is performed"), (1978, "Dies in Los Angeles")],
      [Q("mc", "Which style of music did Still blend with a symphony orchestra in 1930?", "a) the blues", ["blends the blues"], ["the blues", "ragtime", "marches"], 0),
       Q("sa", "At which famous outdoor stage did Still conduct the Los Angeles Philharmonic in 1936?", "The Hollywood Bowl.", ["at the Hollywood Bowl"]),
       Q("calc", "How many years passed between the Afro-American Symphony (1930) and the opera “Troubled Island” (1949)?", "19 years (1949 − 1930).", ["1930", "1949"], years=(1930, 1949)),
       Q("sa", "What did Still do in 1936 that no African American had done before?", "He conducted a major symphony orchestra in the United States (the Los Angeles Philharmonic).", ["first African American to conduct a major symphony orchestra"]),
       Q("sa", "Name two places where Still studied.", "Wilberforce University (Ohio) and the Oberlin Conservatory.", ["Wilberforce University in Ohio and at the Oberlin Conservatory"]),
       Q("open", "MUSIC CONNECTION. Still blended the blues with a symphony orchestra. Name one instrument you might hear in an orchestra and one in a blues band. Would you like to hear them together? Why?",
         "Answers will vary. Accept real instruments for each group (e.g. violin or cello; guitar, harmonica or piano) with a reason.")]),
    M("anderson", "Marian Anderson", 1897, 1993, "February 27, 1897 · Philadelphia, Pennsylvania", "April 8, 1993 · Portland, Oregon",
      "Contralto concert and opera singer", ["Philadelphia", "Portland, Oregon", "April 8, 1993", "Lincoln Memorial"],
      ["Marian Anderson was an American singer. She was born on February 27, 1897, in Philadelphia, Pennsylvania. She began singing in her church choir as a child, and people in her church community helped pay for her voice lessons. Anderson was a contralto, which is a rich, low singing voice for women.",
       "She became a famous concert singer and performed in Europe and across the United States. In 1939 a group called the Daughters of the American Revolution would not let her sing in Constitution Hall in Washington, D.C., because she was Black. Many people protested. First Lady Eleanor Roosevelt resigned from the group, and a concert was set up at the Lincoln Memorial instead.",
       "On Easter Sunday, April 9, 1939, Anderson sang outdoors at the Lincoln Memorial to a crowd of about 75,000 people. Many more listened on the radio.",
       "In 1955 she became the first Black singer to perform with the Metropolitan Opera in New York City. She received the Presidential Medal of Freedom in 1963 and Kennedy Center Honors in 1978. Anderson died on April 8, 1993, in Portland, Oregon."],
      [("contralto", "a rich, low singing voice for women"), ("protest", "to speak out against something unfair"),
       ("opera", "a story told through singing, with an orchestra")],
      [(1897, "Born in Philadelphia"), (1939, "Sings at the Lincoln Memorial"), (1955, "Performs with the Metropolitan Opera"),
       (1963, "Presidential Medal of Freedom"), (1978, "Kennedy Center Honors"), (1993, "Dies in Portland, Oregon")],
      [Q("mc", "What kind of singing voice did Marian Anderson have?", "b) a contralto, a rich, low voice", ["Anderson was a contralto"], ["a high soprano", "a contralto", "a whisper"], 1),
       Q("sa", "Where did she sing on Easter Sunday, April 9, 1939?", "At the Lincoln Memorial (in Washington, D.C.).", ["sang outdoors at the Lincoln Memorial"]),
       Q("calc", "How many years passed between the Lincoln Memorial concert (1939) and her Metropolitan Opera performance (1955)?", "16 years (1955 − 1939).", ["1939", "1955"], years=(1939, 1955)),
       Q("sa", "Why was the concert held at the Lincoln Memorial instead of Constitution Hall?", "The Daughters of the American Revolution would not let her sing in Constitution Hall because she was Black.", ["would not let her sing in Constitution Hall"]),
       Q("sa", "What does the reading tell us about how many people heard the concert?", "About 75,000 people were there in person, and many more listened on the radio.", ["about 75,000 people"]),
       Q("open", "MUSIC CONNECTION. Hum a low note, then a high note. Which one feels lower in your body? How might a contralto voice sound different from a high voice?",
         "Answers will vary. Look for: low, deep or rich for a contralto; lighter or brighter for a high voice.")]),
    M("ellington", "Duke Ellington", 1899, 1974, "April 29, 1899 · Washington, D.C.", "May 24, 1974 · New York City",
      "Composer, pianist and bandleader", ["Washington, D.C.", "Cotton Club", "New York City", "May 24, 1974"],
      ["Edward Kennedy Ellington was born on April 29, 1899, in Washington, D.C. Everyone called him Duke. He started piano lessons as a child and grew into a fine pianist. As a young man he moved to New York City, formed his own band and became a composer and bandleader.",
       "From 1927 his orchestra played at the Cotton Club, a famous nightclub in Harlem. Radio broadcasts from the club carried their music across the country. Ellington often wrote with the special sound of each player in his band in mind. In 1930 he wrote “Mood Indigo.” His friend and partner Billy Strayhorn wrote “Take the ‘A’ Train,” which the band recorded in 1941.",
       "Ellington wrote longer works, too. His piece “Black, Brown and Beige” premiered at Carnegie Hall in 1943. He led his orchestra for about fifty years. The band played across the United States and in Europe and Asia.",
       "Ellington received the Presidential Medal of Freedom in 1969. He died on May 24, 1974, in New York City. In 1999 he was given a special Pulitzer Prize citation for his music. Many musicians still play his songs today."],
      [("bandleader", "the person who leads a band or orchestra"), ("Harlem", "a neighborhood in New York City"),
       ("premiere", "the first public performance of a piece")],
      [(1899, "Born in Washington, D.C."), (1927, "Plays at the Cotton Club"), (1930, "Writes “Mood Indigo”"),
       (1943, "“Black, Brown and Beige” premieres"), (1969, "Presidential Medal of Freedom"), (1974, "Dies in New York City")],
      [Q("mc", "Where did Ellington's orchestra begin playing in 1927?", "a) the Cotton Club", ["From 1927 his orchestra played at the Cotton Club"], ["the Cotton Club", "the Hollywood Bowl", "the Apollo Theater"], 0),
       Q("sa", "Who wrote “Take the ‘A’ Train”?", "Billy Strayhorn.", ["Billy Strayhorn wrote"]),
       Q("calc", "How old was Ellington when he died? He was born April 29, 1899, and died May 24, 1974.", "75 years old.", ["April 29, 1899", "May 24, 1974"],
         dates=(date(1899, 4, 29), date(1974, 5, 24))),
       Q("sa", "How did Ellington often write music for his band?", "He wrote with the special sound of each player in his band in mind.", ["special sound of each player"]),
       Q("sa", "Name two honors Ellington received.", "The Presidential Medal of Freedom (1969) and a special Pulitzer Prize citation (1999).", ["Presidential Medal of Freedom in 1969", "special Pulitzer Prize citation"]),
       Q("open", "MUSIC CONNECTION. Ellington wrote with each player's sound in mind. Pick three instruments. Describe how each could sound in a short solo (loud or soft, smooth or sharp).",
         "Answers will vary. Accept any reasonable description of three instruments' sounds.")]),
    M("armstrong", "Louis Armstrong", 1901, 1971, "1901 · New Orleans, Louisiana", "July 6, 1971 · New York City",
      "Trumpeter, singer and bandleader", ["New Orleans", "Chicago", "New York City", "July 6, 1971"],
      ["Louis Armstrong was an American trumpeter, singer and bandleader. He was born in New Orleans, Louisiana, in 1901, and he grew up there. As a boy he learned to play the cornet, a brass instrument much like the trumpet. New Orleans is often called the birthplace of jazz.",
       "In 1922 Armstrong moved to Chicago to play in King Oliver's band. In the 1920s he made recordings with his own groups, the Hot Five and the Hot Seven. In songs such as “West End Blues” (1928) he played solos that he made up on the spot. Making up music while you play is called improvisation. His solos changed the way many jazz musicians played.",
       "Armstrong also had a famous, gravelly singing voice and a warm smile. Fans called him “Satchmo.” He toured many countries, and he appeared in films and on television, so millions of people came to know him. In 1964 his recording of “Hello, Dolly!” reached number one on the U.S. pop chart. In 1967 he recorded “What a Wonderful World.”",
       "Armstrong died in New York City on July 6, 1971. In 1972 he received a Grammy Lifetime Achievement Award. He is remembered as one of the most important musicians in jazz history."],
      [("cornet", "a brass instrument much like the trumpet"), ("improvisation", "making up music while you play"),
       ("solo", "a part played or sung by one performer")],
      [(1901, "Born in New Orleans"), (1922, "Joins King Oliver's band in Chicago"), (1928, "Records “West End Blues”"),
       (1964, "“Hello, Dolly!” reaches number one"), (1967, "Records “What a Wonderful World”"), (1971, "Dies in New York City")],
      [Q("mc", "Which instrument did Armstrong learn as a boy?", "c) the cornet", ["learned to play the cornet"], ["the violin", "the clarinet", "the cornet"], 2),
       Q("sa", "In which city did Armstrong join King Oliver's band in 1922?", "Chicago.", ["moved to Chicago to play in King Oliver"]),
       Q("calc", "How many years passed between “West End Blues” (1928) and “Hello, Dolly!” (1964)?", "36 years (1964 − 1928).", ["1928", "1964"], years=(1928, 1964)),
       Q("sa", "What is improvisation?", "Making up music while you play.", ["improvisation"]),
       Q("sa", "How did Armstrong's solos affect other musicians?", "They changed the way many jazz musicians played.", ["changed the way many jazz musicians played"]),
       Q("open", "MUSIC CONNECTION. Clap a steady beat, then make up a short rhythm on top of it. How is that like improvising? How did it feel to make something up on the spot?",
         "Answers will vary. Look for: creating something new while a steady beat continues, as in an improvised solo.")]),
    M("fitzgerald", "Ella Fitzgerald", 1917, 1996, "April 25, 1917 · Newport News, Virginia", "June 15, 1996 · Beverly Hills, California",
      "Jazz singer", ["Newport News", "Yonkers", "Beverly Hills", "June 15, 1996"],
      ["Ella Fitzgerald was an American jazz singer. She was born on April 25, 1917, in Newport News, Virginia, and grew up in Yonkers, New York.",
       "In November 1934, when she was 17, Fitzgerald entered an amateur night contest at the Apollo Theater in Harlem. She sang and won first prize. Soon she joined the band of drummer Chick Webb. In 1938 their recording of “A-Tisket, A-Tasket” became a hit.",
       "She also made recordings with other jazz stars, including Louis Armstrong. Fitzgerald became famous for her clear voice, her sense of rhythm and her scat singing. Scat singing means using your voice like an instrument, with made-up sounds instead of words. In the 1950s she recorded songbook albums, each honoring a great songwriter such as Cole Porter, Duke Ellington and George Gershwin.",
       "She won 13 Grammy Awards. She also received the National Medal of Arts in 1987 and the Presidential Medal of Freedom in 1992. Many people called her the “First Lady of Song.” She toured the world, performed for more than fifty years and died on June 15, 1996, in Beverly Hills, California."],
      [("scat singing", "using your voice like an instrument, with made-up sounds"), ("amateur", "not yet a professional"),
       ("songbook", "an album of songs by one songwriter")],
      [(1917, "Born in Newport News, Virginia"), (1934, "Wins Apollo amateur night"), (1938, "“A-Tisket, A-Tasket” is a hit"),
       (1987, "National Medal of Arts"), (1992, "Presidential Medal of Freedom"), (1996, "Dies in Beverly Hills")],
      [Q("mc", "What is scat singing?", "b) using your voice like an instrument, with made-up sounds", ["using your voice like an instrument"],
         ["singing only in a whisper", "using your voice like an instrument", "reading a poem aloud"], 1),
       Q("sa", "At which theater did Fitzgerald win an amateur night contest in 1934?", "The Apollo Theater (in Harlem).", ["Apollo Theater in Harlem"]),
       Q("calc", "How many years passed between the Apollo contest (1934) and the hit “A-Tisket, A-Tasket” (1938)?", "4 years (1938 − 1934).", ["1934", "1938"], years=(1934, 1938)),
       Q("sa", "How many Grammy Awards did Fitzgerald win?", "13.", ["13 Grammy Awards"]),
       Q("sa", "What is a songbook album? Name one songwriter Fitzgerald honored.", "An album of songs by one songwriter. Cole Porter, Duke Ellington or George Gershwin.", ["songbook albums"]),
       Q("open", "MUSIC CONNECTION. Try scat singing: choose a short rhythm and sing it on made-up sounds such as “doo-bee-dah.” How is it like playing an instrument with your voice?",
         "Answers will vary. Look for: the voice makes notes and rhythms without words, like an instrument.")]),
    M("coltrane", "John Coltrane", 1926, 1967, "September 23, 1926 · Hamlet, North Carolina", "July 17, 1967 · Huntington, New York",
      "Saxophonist and composer", ["Hamlet", "High Point", "Huntington, New York", "July 17, 1967"],
      ["John Coltrane was an American saxophonist and composer. He was born on September 23, 1926, in Hamlet, North Carolina, and grew up in High Point. He studied music as a teenager and moved to Philadelphia as a young man.",
       "Coltrane played the tenor saxophone and later the soprano saxophone. In 1955 he joined the quintet of trumpeter Miles Davis, a well-known jazz group. He was known for practicing for hours. Soon he was leading his own groups. His album “Giant Steps” came out in 1960.",
       "In 1965 he released “A Love Supreme,” a four-part suite that many listeners and critics call one of the greatest jazz albums. His quartet included pianist McCoy Tyner, bassist Jimmy Garrison and drummer Elvin Jones. Coltrane was known for long, searching solos and for music that explored scales and rhythms in new ways. His music inspired many musicians who came after him.",
       "He died on July 17, 1967, in Huntington, New York, at age 40. After his death he received many honors, including a Grammy Lifetime Achievement Award in 1997 and a special Pulitzer Prize citation in 2007."],
      [("saxophone", "a woodwind instrument with a curved metal body"), ("quintet", "a group of five musicians"),
       ("suite", "a long piece of music made of several parts")],
      [(1926, "Born in Hamlet, North Carolina"), (1955, "Joins the Miles Davis quintet"), (1960, "“Giant Steps” comes out"),
       (1965, "“A Love Supreme” is released"), (1967, "Dies in Huntington, New York"), (2007, "Special Pulitzer citation")],
      [Q("mc", "Which instrument did Coltrane play?", "a) the saxophone", ["Coltrane played the tenor saxophone"], ["the saxophone", "the cello", "the harp"], 0),
       Q("sa", "Whose quintet did Coltrane join in 1955?", "Trumpeter Miles Davis's quintet.", ["joined the quintet of trumpeter Miles Davis"]),
       Q("calc", "How many years passed between joining the Miles Davis quintet (1955) and “A Love Supreme” (1965)?", "10 years (1965 − 1955).", ["1955", "1965"], years=(1955, 1965)),
       Q("sa", "What is a suite? How many parts does “A Love Supreme” have?", "A long piece of music made of several parts. It has four parts.", ["four-part suite"]),
       Q("sa", "According to the reading, what was Coltrane known for?", "Long, searching solos and music that explored scales and rhythms in new ways.", ["long, searching solos"]),
       Q("open", "MUSIC CONNECTION. “A Love Supreme” has four parts. Think of a song you know that has sections (such as verse and chorus). How do its sections differ?",
         "Answers will vary. Look for a clear description of how sections differ (words, loudness, tune, instruments).")]),
]
NM = len(MUSICIANS)
assert NM == 8
BY = {m.key: m for m in MUSICIANS}

# timeline page questions: (question, answer builder)
ALIVE_YEAR = 1939
TL_MARK = (1939, "1939: Marian Anderson sings at the Lincoln Memorial")


def life_span(m):
    return m.died_year - m.born_year


def timeline_qas():
    first = min(MUSICIANS, key=lambda m: m.born_year)
    longest = max(MUSICIANS, key=life_span)
    alive = [m for m in MUSICIANS if m.born_year <= ALIVE_YEAR <= m.died_year]
    nineties = [m for m in MUSICIANS if 1890 <= m.born_year <= 1899]
    return [
        ("Who was born first of the eight musicians?", f"{first.name} (about {first.born_year})."),
        (f"How many of the eight were alive in {ALIVE_YEAR}, the year of the Lincoln Memorial concert?",
         f"{len(alive)} (everyone except {', '.join(m.name for m in MUSICIANS if m not in alive)})."),
        ("Which musician's bar is the longest on the strip?", f"{longest.name} ({longest.born_year}–{longest.died_year}, {life_span(longest)} years on the strip)."),
        ("Which musicians were born in the 1890s?", ", ".join(m.name for m in nineties) + "."),
    ]


# ------------------------------------------------------------------ page numbers
P_COVER, P_TEACH, P_TIME = 1, 2, 3
P_R0 = 4                                  # reading of musician i: P_R0 + 2i; questions: P_R0 + 2i + 1
P_KEY0 = P_R0 + 2 * NM                    # 20
N_KEYPAGES = NM // 2                      # 4
P_THANKS = P_KEY0 + N_KEYPAGES            # 24
P_TERMS = P_THANKS + 1                    # 25
TOTAL_PAGES = P_TERMS


def read_pg(i):
    return P_R0 + 2 * i


def q_pg(i):
    return P_R0 + 2 * i + 1


def key_pg(i):
    return P_KEY0 + i // 2


# ------------------------------------------------------------------ text helpers
def passage(m):
    return " ".join(m.paras)


def words(s):
    return re.findall(r"[A-Za-z0-9’'\-]+", s)


def syllables(w):
    w = re.sub(r"[^a-z]", "", w.lower())
    if not w:
        return 0
    n = len(re.findall(r"[aeiouy]+", w))
    if w.endswith("e") and not w.endswith(("le", "ee")) and n > 1:
        n -= 1
    if w.endswith("es") and n > 1 and not w.endswith(("ses", "zes", "ces", "ges", "xes")):
        n -= 1
    return max(n, 1)


def fk_grade(text):
    sents = [s for s in re.split(r"(?<=[.!?])[”\"']?\s+", text) if re.search(r"[A-Za-z]", s)]
    ws = words(text)
    sy = sum(syllables(w) for w in ws)
    return 0.39 * len(ws) / len(sents) + 11.8 * sy / len(ws) - 15.59


def calc_answer(q):
    if q.years:
        return q.years[1] - q.years[0]
    a, b = q.dates
    n = b.year - a.year - ((b.month, b.day) < (a.month, a.day))
    return n


# ------------------------------------------------------------------ CSS
def font_css():
    f = os.path.relpath(FONTS, BUILD)
    faces = [("Oswald", 300, "normal", "oswald-latin-300-normal"), ("Oswald", 500, "normal", "oswald-latin-500-normal"),
             ("Oswald", 700, "normal", "oswald-latin-700-normal"),
             ("Source Sans 3", 400, "normal", "source-sans-3-latin-400-normal"),
             ("Source Sans 3", 400, "italic", "source-sans-3-latin-400-italic"),
             ("Source Sans 3", 600, "normal", "source-sans-3-latin-600-normal"),
             ("Source Sans 3", 700, "normal", "source-sans-3-latin-700-normal")]
    return "".join(f"@font-face{{font-family:'{n}';font-weight:{w};font-style:{s};src:url('{f}/{file}.woff2') format('woff2');}}"
                   for n, w, s, file in faces)


CSS = """
@page { size: 8.5in 11in; margin: 0; }
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; background: #fff; color: #000; }
body { font-family: 'Source Sans 3', sans-serif; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.page { width: 8.5in; height: 11in; position: relative; overflow: hidden; page-break-after: always; break-after: page;
        padding: 0.42in 0.5in 0.38in; display: flex; flex-direction: column; }
.page > * { flex-shrink: 0; }
.page:last-child { page-break-after: auto; break-after: auto; }
.h { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .01em; line-height: 1; }
.l { font-family: 'Oswald'; font-weight: 300; }
.top { display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 2.2pt solid #000; padding-bottom: 6pt; }
.top .t { font-size: 25pt; }
.top .t small { display: block; font-family: 'Oswald'; font-weight: 300; text-transform: none; font-size: 12pt; letter-spacing: 0; margin-top: 4pt; }
.tag { text-align: right; }
.tag .lv { display: inline-block; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 15pt; padding: 3pt 9pt 4pt; border-radius: 4pt; letter-spacing: .04em; }
.tag .lv.ak { background: ACCENT; }
.tag .ln { font-family: 'Oswald'; font-weight: 300; font-size: 11pt; margin-top: 3pt; }
.name { display: flex; gap: 18pt; font-size: 12pt; margin: 9pt 0 5pt; }
.name span { flex: 1; border-bottom: 1pt solid #000; height: 15pt; }
.name span.d { flex: 0 0 1.6in; }
.foot { display: flex; justify-content: space-between; font-size: 8.5pt; color: #333; border-top: .8pt solid #000; padding-top: 3pt; margin-top: auto; }
.wm { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%) rotate(-38deg); font-family: 'Oswald'; font-weight: 700;
      font-size: 150pt; color: rgba(0,0,0,.13); letter-spacing: .06em; white-space: nowrap; pointer-events: none; z-index: 9; }
/* reading page */
.hero { display: flex; align-items: center; gap: 14pt; margin: 6pt 0 8pt; }
.hero .orn { flex: 0 0 auto; width: 46pt; height: 46pt; position: relative; }
.hero .nm { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 38pt; line-height: 1; letter-spacing: .01em; }
.hero .yr { font-family: 'Oswald'; font-weight: 300; font-size: 15pt; margin-top: 3pt; }
.facts { display: flex; gap: 0; border: 1.3pt solid #000; border-radius: 5pt; margin: 2pt 0 9pt; }
.facts > div { flex: 1; padding: 5pt 9pt 6pt; border-right: 1pt solid #000; }
.facts > div:last-child { border-right: 0; }
.facts b { display: block; font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; letter-spacing: .08em; font-size: 8.5pt; color: ACCENT; }
.facts span { font-size: 10.5pt; line-height: 1.25; display: block; margin-top: 1pt; }
.read p { font-size: 13.2pt; line-height: 1.5; margin: 0 0 8pt; }
.vocab { border-left: 4pt solid ACCENT; padding: 2pt 0 2pt 10pt; margin: 6pt 0 14pt; }
.vocab .vt { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 10.5pt; letter-spacing: .06em; margin-bottom: 2pt; }
.vocab div.vr { font-size: 11.5pt; line-height: 1.35; }
.tl { margin: 2pt 0 0; }
.tl .tt { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 10.5pt; letter-spacing: .06em; margin-bottom: 4pt; }
.tl .row { position: relative; display: flex; padding-top: 12pt; }
.tl .row:before { content: ''; position: absolute; left: 0; right: 0; top: 4.5pt; height: 0; border-top: 1.6pt solid #000; }
.tl .it { flex: 1; position: relative; padding-right: 6pt; }
.tl .it:before { content: ''; position: absolute; left: 0; top: -12pt; width: 9pt; height: 9pt; border-radius: 50%; background: ACCENT; border: 1.6pt solid #000; }
.tl .it b { display: block; font-family: 'Oswald'; font-weight: 700; font-size: 11.5pt; line-height: 1; }
.tl .it span { display: block; font-size: 9.5pt; line-height: 1.2; margin-top: 2pt; }
/* question page */
.recap { font-size: 11pt; margin: 2pt 0 6pt; }
.qs { display: flex; flex-direction: column; }
.q { margin: 0 0 11pt; }
.q .qt { font-size: 12pt; line-height: 1.32; display: flex; gap: 7pt; }
.q .qn { flex: 0 0 18pt; height: 18pt; border-radius: 50%; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 10.5pt; text-align: center; line-height: 18pt; margin-top: 1pt; }
.q .opt { font-size: 11.5pt; margin: 3pt 0 0 25pt; display: flex; gap: 6pt; align-items: center; }
.q .opt i { display: inline-block; width: 10pt; height: 10pt; border: 1.2pt solid #000; border-radius: 50%; }
.tq .al { height: 22pt; }
.al { border-bottom: 1pt solid #000; height: 25pt; margin-left: 25pt; }
.q.music { border: 1.5pt solid ACCENT; border-radius: 6pt; padding: 7pt 9pt 2pt; }
.q.music .qn { background: ACCENT; }
.q.music .al { margin-left: 25pt; }
/* key */
.keyblock { margin-top: 14pt; }
.keyblock .kt { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 12.5pt; border-bottom: 1pt solid #000; padding-bottom: 2pt; margin-bottom: 4pt; display: flex; justify-content: space-between; }
.keyblock .kt span { font-weight: 300; text-transform: none; font-size: 10.5pt; }
.ka { display: flex; gap: 6pt; font-size: 12.4pt; line-height: 1.34; margin: 0 0 6pt; }
.ka b { flex: 0 0 14pt; font-family: 'Oswald'; font-weight: 700; color: ACCENT; }
.ka span.k { flex: 1; }
.ka em { font-style: normal; font-weight: 600; }
/* doc pages */
.doc h1 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 30pt; margin: 0 0 4pt; line-height: 1; }
.doc h2 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 14pt; margin: 13pt 0 4pt; letter-spacing: .02em; }
.doc p, .doc li { font-size: 11pt; line-height: 1.38; margin: 0 0 5pt; }
.doc ul { margin: 0 0 4pt; padding-left: 16pt; }
.doc .rule { border-bottom: 2.2pt solid #000; margin-bottom: 8pt; padding-bottom: 6pt; }
.doc table { border-collapse: collapse; width: 100%; font-size: 10pt; margin: 2pt 0 4pt; }
.doc td, .doc th { border: 1pt solid #000; padding: 3pt 6pt; text-align: left; vertical-align: top; }
.doc th { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 9.5pt; background: #000; color: #fff; }
.cols { display: flex; gap: 22pt; }
.cols > div { flex: 1; }
.small { font-size: 9pt !important; color: #333; }
.thanks { text-align: center; margin: auto 0; }
.thanks .big { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 44pt; line-height: 1; }
.thanks .stars { display: flex; justify-content: center; gap: 10pt; margin: 16pt 0; }
.thanks .stars i { display: block; width: 26pt; height: 26pt; background: ACCENT; transform: rotate(45deg); }
.thanks p { font-size: 13pt; line-height: 1.45; margin: 0 auto 8pt; max-width: 5.6in; }
.timeline-note { font-size: 10pt; margin: 6pt 0 0; }
""".replace("ACCENT", ACCENT)


def html_doc(pages, title="doc"):
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>{escape(title)}</title>'
            f'<style>{font_css()}{CSS}</style></head><body>{"".join(pages)}</body></html>')


COPY = f"© {YEAR} {STORE} · {BRAND} · For single-classroom use"


def foot(left, right):
    return f'<div class="foot"><span>{left}</span><span>{right}</span></div>'


def wm_div(on):
    return '<div class="wm">PREVIEW</div>' if on else ""


def header(sub, tag, tagline, ak=False):
    return (f'<div class="top"><div class="h t">{TITLE}<small>{sub}</small></div>'
            f'<div class="tag"><div class="lv{" ak" if ak else ""}">{tag}</div><div class="ln">{tagline}</div></div></div>')


NAME_LINE = '<div class="name">Name<span></span>Date<span class="d"></span></div>'


def ornament():
    # simple geometric ornament: nested accent and black squares
    return (f'<svg class="orn" width="46pt" height="46pt" viewBox="0 0 46 46">'
            f'<rect x="3" y="3" width="40" height="40" fill="none" stroke="#000" stroke-width="2"/>'
            f'<rect x="11" y="11" width="24" height="24" fill="{ACCENT}"/>'
            f'<rect x="18" y="18" width="10" height="10" fill="#fff"/></svg>')


# ------------------------------------------------------------------ pages
def reading_page(i, watermark=False):
    m = MUSICIANS[i]
    paras = "".join(f"<p>{escape(p)}</p>" for p in m.paras)
    vocab = "".join(f'<div class="vr"><b>{escape(t)}</b>: {escape(d)}.</div>' for t, d in m.vocab)
    tl = "".join(f'<div class="it"><b>{y}</b><span>{escape(lab)}</span></div>' for y, lab in m.miles)
    return (f'<section class="page" data-m="{m.key}" data-kind="read">{wm_div(watermark)}'
            f'{header(f"Reading {i + 1} of {NM} · {escape(m.name)}", f"READING {i + 1}", "Read, then answer the questions")}'
            f'{NAME_LINE}'
            f'<div class="hero">{ornament()}<div><div class="nm">{escape(m.name)}</div>'
            f'<div class="yr">{"c. " if m.key == "joplin" else ""}{m.born_year}–{m.died_year} · {escape(m.known)}</div></div></div>'
            f'<div class="facts"><div><b>Born</b><span>{escape(m.born_text)}</span></div><div><b>Died</b><span>{escape(m.died_text)}</span></div></div>'
            f'<div class="read" data-m="{m.key}">{paras}</div>'
            f'<div class="vocab"><div class="vt">Key words</div>{vocab}</div>'
            f'<div class="tl"><div class="tt">Timeline</div><div class="row">{tl}</div></div>'
            f'{foot(COPY, f"Questions on page {q_pg(i)} · Page {read_pg(i)}")}</section>')


def question_html(n, q):
    cls = "q music" if q.kind == "open" else "q"
    body = f'<div class="qt"><div class="qn">{n}</div><div>{escape(q.q)}</div></div>'
    if q.kind == "mc":
        body += "".join(f'<div class="opt"><i></i><span>{"abc"[k]}) {escape(o)}</span></div>' for k, o in enumerate(q.opts))
    elif q.kind == "calc":
        body += '<div class="al" style="width:3.4in"></div>'
    elif q.kind == "open":
        body += '<div class="al"></div>' * 3
    else:
        body += '<div class="al"></div>' * 2
    return f'<div class="{cls}">{body}</div>'


def question_page(i, watermark=False):
    m = MUSICIANS[i]
    qs = "".join(question_html(n + 1, q) for n, q in enumerate(m.qs))
    return (f'<section class="page" data-m="{m.key}" data-kind="q">{wm_div(watermark)}'
            f'{header(f"Questions {i + 1} of {NM} · {escape(m.name)}", f"QUESTIONS {i + 1}", f"About {escape(m.name)}")}'
            f'{NAME_LINE}'
            f'<div class="recap">Use the reading on page {read_pg(i)} to answer. Write in complete sentences.</div>'
            f'<div class="qs">{qs}</div>'
            f'{foot(COPY, f"Answer key on page {key_pg(i)} · Page {q_pg(i)}")}</section>')


def key_block(i):
    m = MUSICIANS[i]
    rows = []
    for n, q in enumerate(m.qs):
        if q.kind == "calc":
            a = calc_answer(q)
            rows.append(f'<div class="ka" data-m="{m.key}" data-q="{n + 1}" data-calc="{a}"><b>{n + 1}.</b><span class="k">{escape(q.ans)}</span></div>')
        else:
            rows.append(f'<div class="ka" data-m="{m.key}" data-q="{n + 1}"><b>{n + 1}.</b><span class="k">{escape(q.ans)}</span></div>')
    return (f'<div class="keyblock"><div class="kt"><div>{escape(m.name)}<span> · questions on page {q_pg(i)}</span></div>'
            f'<span>reading page {read_pg(i)}</span></div>{"".join(rows)}</div>')


def timeline_key_block():
    rows = "".join(f'<div class="ka"><b>{n + 1}.</b><span class="k">{escape(a)}</span></div>' for n, (_, a) in enumerate(timeline_qas()))
    return (f'<div class="keyblock"><div class="kt"><div>Timeline page<span> · page {P_TIME}</span></div></div>{rows}</div>')


def key_page(kp, watermark=False):
    ids = [2 * kp, 2 * kp + 1]
    extra = timeline_key_block() if kp == N_KEYPAGES - 1 else ""
    names = " and ".join(MUSICIANS[i].name for i in ids)
    return (f'<section class="page" data-kind="key">{wm_div(watermark)}'
            f'{header(f"Answer key · {escape(names)}", "ANSWER KEY", "Open questions: sample answers", ak=True)}'
            f'{"".join(key_block(i) for i in ids)}{extra}'
            f'{foot(COPY, f"Answer key · Page {P_KEY0 + kp}")}</section>')


def timeline_svg():
    """Typographic life-span strip: geometric bars on a 1860-2000 axis."""
    x0, x1 = 1860, 2000
    W, LAB = 540.0, 128.0
    ax0, ax1 = LAB, W - 18
    def X(y):
        return ax0 + (y - x0) / (x1 - x0) * (ax1 - ax0)
    row_h, top = 33.0, 30.0
    H = top + row_h * NM + 30
    out = [f'<svg class="tlsvg" width="{W:.0f}pt" height="{H:.0f}pt" viewBox="0 0 {W:.0f} {H:.0f}" xmlns="http://www.w3.org/2000/svg">']
    for y in range(1860, 2001, 20):
        out.append(f'<line x1="{X(y):.1f}" y1="{top - 6:.1f}" x2="{X(y):.1f}" y2="{top + row_h * NM:.1f}" stroke="#000" stroke-width="0.6" stroke-dasharray="2 3"/>')
        out.append(f'<text x="{X(y):.1f}" y="{top - 11:.1f}" text-anchor="middle" font-family="Oswald" font-weight="500" font-size="10">{y}</text>')
    mx = X(TL_MARK[0])
    out.append(f'<line x1="{mx:.1f}" y1="{top - 4:.1f}" x2="{mx:.1f}" y2="{top + row_h * NM + 6:.1f}" stroke="#000" stroke-width="2.2"/>')
    out.append(f'<polygon points="{mx - 5:.1f},{top + row_h * NM + 6:.1f} {mx + 5:.1f},{top + row_h * NM + 6:.1f} {mx:.1f},{top + row_h * NM - 2:.1f}" fill="#000"/>')
    out.append(f'<text x="{mx:.1f}" y="{top + row_h * NM + 20:.1f}" text-anchor="middle" font-family="Oswald" font-weight="500" font-size="10">{escape(TL_MARK[1])}</text>')
    for i, m in enumerate(MUSICIANS):
        yy = top + i * row_h
        by0, by1 = X(m.born_year), X(m.died_year)
        out.append(f'<text x="0" y="{yy + 15:.1f}" font-family="Oswald" font-weight="700" font-size="12.5" text-transform="uppercase">{escape(m.name.upper())}</text>')
        out.append(f'<rect class="bar" data-m="{m.key}" data-b="{m.born_year}" data-d="{m.died_year}" x="{by0:.1f}" y="{yy + 3:.1f}" width="{by1 - by0:.1f}" height="19" fill="{ACCENT}" stroke="#000" stroke-width="1.6"/>')
        lab = f'{"c. " if m.key == "joplin" else ""}{m.born_year}–{m.died_year}'
        out.append(f'<text x="{by0 + 6:.1f}" y="{yy + 17:.1f}" font-family="Oswald" font-weight="500" font-size="10.5" fill="#fff">{lab}</text>')
        out.append(f'<text x="0" y="{yy + 27.5:.1f}" font-family="Source Sans 3" font-size="8.6" fill="#333">{escape(m.known)}</text>')
    out.append("</svg>")
    return "".join(out)


def timeline_page(watermark=False):
    qs = "".join(
        f'<div class="q"><div class="qt"><div class="qn">{n + 1}</div><div>{escape(q)}</div></div><div class="al"></div></div>'
        for n, (q, _) in enumerate(timeline_qas()))
    return (f'<section class="page" data-kind="timeline">{wm_div(watermark)}'
            f'{header("Timeline of the eight musicians", "TIMELINE", "Eight lives, 1868 to 1996")}{NAME_LINE}'
            f'<div style="margin:8pt 0 4pt">{timeline_svg()}</div>'
            f'<div class="timeline-note small">Each bar runs from the year of birth to the year of death. {escape(NOTE_JOPLIN)} Page numbers: readings start on page {P_R0}.</div>'
            f'<div class="qs tq" style="margin-top:8pt"><div class="h" style="font-size:13pt;margin-bottom:6pt">Use the timeline</div>{qs}</div>'
            f'{foot(COPY, f"Answer key on page {key_pg(NM - 1)} · Page {P_TIME}")}</section>')


def cover_page():
    names = "".join(
        f'<div style="display:flex;align-items:baseline;gap:10pt;border-bottom:1pt solid rgba(255,255,255,.45);padding:3.5pt 0">'
        f'<span style="font-family:Oswald;font-weight:700;text-transform:uppercase;font-size:20pt;color:#fff">{escape(m.name)}</span>'
        f'<span style="font-family:Oswald;font-weight:300;font-size:12pt;color:#fff">{"c. " if m.key == "joplin" else ""}{m.born_year}–{m.died_year}</span></div>'
        for m in MUSICIANS)
    return (f'<section class="page" style="align-items:center;justify-content:space-between;padding:0.55in 0.6in 0.5in">'
            f'<div style="font-family:Oswald;font-weight:500;font-size:13pt;letter-spacing:.32em;text-transform:uppercase">{BRAND}</div>'
            f'<div style="width:100%;background:{ACCENT};padding:22pt 28pt 18pt">{names}</div>'
            f'<div style="text-align:center"><div class="h" style="font-size:30pt">Black History Month Music</div>'
            f'<div class="h" style="font-size:78pt;white-space:nowrap;line-height:.95">Biographies</div>'
            f'<div class="l" style="font-size:16pt;margin-top:8pt">8 one-page readings with questions and answer keys</div></div>'
            f'<div style="width:100%;background:#000;color:#fff;text-align:center;font-family:Oswald;font-weight:500;font-size:14pt;letter-spacing:.08em;'
            f'text-transform:uppercase;padding:8pt 0 9pt;border-radius:4pt">Grades 4–8 <span style="color:#fff">·</span> {TOTAL_PAGES} pages <span>·</span> answer keys</div></section>')


def teacher_page():
    rows = "".join(
        f'<tr><td><b>{escape(m.name)}</b></td><td>{"c. " if m.key == "joplin" else ""}{m.born_year}–{m.died_year}</td>'
        f'<td>p. {read_pg(i)}</td><td>p. {q_pg(i)}</td><td>p. {key_pg(i)}</td></tr>' for i, m in enumerate(MUSICIANS))
    return (f'<section class="page doc"><div class="rule"><h1>How to Use This Resource</h1>'
            f'<div class="l" style="font-size:13pt">{LONG_TITLE} · 8 readings · grades 4–8</div></div>'
            f'<div class="cols"><div>'
            f'<h2>Step by step</h2><ul>'
            f'<li><b>Print.</b> Pages {P_TIME}–{P_KEY0 - 1} are for students: the timeline, then a reading page and a question page for each musician. Keep the answer key (pages {P_KEY0}–{P_KEY0 + N_KEYPAGES - 1}) for yourself.</li>'
            f'<li><b>Read.</b> Each reading is one page, about 200 words, with born and died facts, key words and a mini timeline. Read aloud, in pairs or alone.</li>'
            f'<li><b>Answer.</b> Each question page has five reading questions (one is a quick sum from the dates) and a boxed <b>Music Connection</b> question students can do with a clap, a hum or a few words.</li>'
            f'<li><b>Check.</b> The key gives full answers. Music Connection answers will vary; the key says what to look for.</li>'
            f'<li><b>Compare.</b> Finish with the timeline page: four questions that compare all eight lives.</li></ul>'
            f'<h2>Ideas</h2><ul><li>One musician a day through February, or a station for each.</li>'
            f'<li>Play a short recording of the musician for the class (not included) and do the Music Connection question afterwards.</li>'
            f'<li>Sub plans: a reading page, its questions and the key make a quiet 20-minute lesson.</li></ul>'
            f'</div><div>'
            f'<h2>Where everything is</h2><table><tr><th>Musician</th><th>Years</th><th>Read</th><th>Ask</th><th>Key</th></tr>{rows}</table>'
            f'<p class="small">Musicians are in order of birth year. {escape(NOTE_JOPLIN)}</p>'
            f'<h2>Standards</h2><p>Practices citing details from informational text (Reading Informational Text standard 1, grades 4–8) and connecting music to its history and culture '
            f'(National Core Arts Standards, Music, Connecting, MU:Cn11.0).</p>'
            f'<h2>Good to know</h2><p class="small">The pages use type, color and simple shapes only: no portraits, drawings of people or pictures of instruments. '
            f'Every year, place and title in the readings is listed with its source for the teacher in the product description. No songs, lyrics or quotations are reproduced.</p>'
            f'</div></div>{foot(COPY, "Page 2")}</section>')


def thanks_page():
    return (f'<section class="page doc"><div class="rule"><h1>Thank You</h1>'
            f'<div class="l" style="font-size:13pt">{LONG_TITLE}</div></div>'
            f'<div class="thanks"><div class="big">Thank you<br>for your purchase!</div>'
            f'<div class="stars"><i></i><i></i><i></i><i></i><i></i></div>'
            f'<p><b>Please rate this resource.</b> You earn TpT credits for leaving feedback, and your rating helps other teachers find it.</p>'
            f'<p>Follow the <b>{BRAND}</b> store on Teachers Pay Teachers for new music resources every week.</p>'
            f'<p>Something not right? Ask in the store’s Q&amp;A tab and I will fix it.</p></div>'
            f'{foot(COPY, f"Page {P_THANKS}")}</section>')


def terms_page():
    return (f'<section class="page doc"><div class="rule"><h1>Terms of Use</h1>'
            f'<div class="l" style="font-size:13pt">Please read before you copy.</div></div>'
            f'<p>© {YEAR} {STORE}. {BRAND} by {STORE}. All rights reserved. This purchase gives <b>one teacher</b> a license to use this resource with their own students.</p>'
            f'<h2>You may</h2><ul><li>Print and copy pages for your own classroom and students, year after year.</li>'
            f'<li>Share pages with your own students through a password-protected class site or learning platform.</li>'
            f'<li>Use the pages with your own students when you have a substitute teacher.</li></ul>'
            f'<h2>You may not</h2><ul><li>Share, email or copy this resource for other teachers, a whole school or a district. '
            f'Additional licenses are available on Teachers Pay Teachers.</li>'
            f'<li>Post any part of it on a public website, shared drive or social media.</li>'
            f'<li>Sell, give away or claim any part of it as your own, or edit it into a new product.</li></ul>'
            f'<h2>Questions?</h2><p>Please use the Q&amp;A tab on the {BRAND} by {STORE} store on Teachers Pay Teachers. '
            f'If something looks wrong, let me know there and I will fix it.</p>'
            f'<h2>Credits and further reading</h2><ul>'
            f'<li>Readings, questions, timeline and layouts: original work, {BRAND} by {STORE}.</li>'
            f'<li>To read more about these musicians: the Library of Congress, the Smithsonian National Museum of American History, the Kennedy Center and Encyclopædia Britannica.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li>'
            f'<li>No songs, lyrics or quotations are reproduced, and no portraits are used.</li></ul>'
            f'<p class="small">{DISCLOSURE}</p>'
            f'{foot(COPY, f"Page {P_TERMS}")}</section>')


def full_pages():
    pages = [cover_page(), teacher_page(), timeline_page()]
    for i in range(NM):
        pages += [reading_page(i), question_page(i)]
    pages += [key_page(kp) for kp in range(N_KEYPAGES)]
    pages += [thanks_page(), terms_page()]
    return pages


# preview picks: reading, its questions, timeline, one key page (indexes into the real resource)
PREV_READ = 4   # Ellington
PREV_KEY = 0


def preview_pages():
    return [reading_page(PREV_READ, True), question_page(PREV_READ, True), timeline_page(True), key_page(PREV_KEY, True)]


# ------------------------------------------------------------------ square images
SQ_CSS = """
.sq { width: 1000px; height: 1000px; position: relative; overflow: hidden; background: #fff; display: flex; flex-direction: column; align-items: center; }
.sq .store { font-family: 'Oswald'; font-weight: 500; letter-spacing: .32em; text-transform: uppercase; font-size: 22px; margin-top: 34px; }
.sq .hd { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; text-align: center; line-height: .95; }
.sq .sub { font-family: 'Oswald'; font-weight: 300; text-align: center; }
.sq .band { position: absolute; left: 0; right: 0; bottom: 0; background: #000; color: #fff; text-align: center; font-family: 'Oswald';
            font-weight: 500; text-transform: uppercase; letter-spacing: .1em; font-size: 26px; padding: 16px 0 18px; }
.sq .band em { font-style: normal; color: #fff; }
.shot { background: #fff; border: 2px solid #000; box-shadow: 8px 8px 0 #000; position: relative; overflow: hidden; }
.shot img { display: block; width: 100%; }
.lbl { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 22px; text-align: center; margin-top: 18px; }
.lbl span { font-weight: 300; text-transform: none; display: block; font-size: 18px; }
.card { box-sizing: border-box; border: 2px solid #000; border-radius: 6px; background: #fff; padding: 12px 14px 12px; width: 205px; height: 188px; position: relative; overflow: hidden; }
.card .bar { position: absolute; left: 0; top: 0; right: 0; height: 10px; background: ACCENT; }
.card .cn { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 24px; line-height: 1.02; margin-top: 10px; }
.card .cy { font-family: 'Oswald'; font-weight: 300; font-size: 18px; margin-top: 6px; }
.card .ck { font-family: 'Source Sans 3'; font-size: 15px; margin-top: 6px; line-height: 1.2; }
.card .cp { position: absolute; left: 14px; bottom: 9px; font-family: 'Oswald'; font-weight: 500; font-size: 14px; text-transform: uppercase; letter-spacing: .06em; color: ACCENT; }
.cov .nm { display: flex; align-items: baseline; gap: 16px; border-bottom: 2px solid rgba(255,255,255,.5); height: 56px; padding-top: 5px; white-space: nowrap; }
.cov .nm b { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 40px; color: #fff; line-height: 1; }
.cov .nm span { font-family: 'Oswald'; font-weight: 300; font-size: 22px; color: #fff; }
.rib { position: absolute; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .06em; font-size: 28px; padding: 8px 20px 9px; white-space: nowrap; }
""".replace("ACCENT", ACCENT)


def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}'
            f'html,body{{margin:0;background:#fff}}{SQ_CSS}</style></head><body>{body}</body></html>')


def cover_square(mock):
    names = "".join(f'<div class="nm"><b>{escape(m.name)}</b><span>{"c. " if m.key == "joplin" else ""}{m.born_year}–{m.died_year}</span></div>' for m in MUSICIANS)
    rings = (f'<svg style="position:absolute;left:740px;top:24px" width="190" height="190" viewBox="0 0 190 190">'
             f'<circle cx="95" cy="95" r="84" fill="none" stroke="#fff" stroke-width="3" opacity=".55"/>'
             f'<circle cx="95" cy="95" r="56" fill="none" stroke="#fff" stroke-width="3" opacity=".55"/>'
             f'<circle cx="95" cy="95" r="28" fill="#fff" opacity=".9"/></svg>')
    return sq_doc(
        f'<div class="sq cov"><div class="store">{BRAND}</div>'
        f'<div class="chk" data-name="block" style="position:absolute;left:0;top:84px;width:1000px;height:540px;background:{ACCENT}">'
        f'<div style="position:absolute;left:56px;top:14px;width:610px">{names}</div>{rings}</div>'
        f'<div class="shot chk" data-name="mock" style="position:absolute;left:700px;top:270px;width:236px;transform:rotate(5deg)"><img src="{mock}"></div>'
        f'<div class="rib chk" data-name="rib1" style="left:56px;top:600px">8 one-page readings</div>'
        f'<div class="rib chk" data-name="rib2" style="left:410px;top:600px">Answer keys included</div>'
        f'<div style="position:absolute;left:0;right:0;top:672px;text-align:center">'
        f'<div class="hd" style="font-size:62px">Black History Month Music</div>'
        f'<div><span class="hd" data-nowrap="1" style="font-size:144px;margin-top:0;white-space:nowrap;display:inline-block">Biographies</span></div>'
        f'<div class="sub" style="font-size:28px;margin-top:0px">Reading passages with questions · no prep</div></div>'
        f'<div class="band">Grades 4–8 <em>·</em> {TOTAL_PAGES} pages <em>·</em> answer keys</div></div>')


def preview_square_1():
    cards = "".join(
        f'<div class="card"><div class="bar"></div><div class="cn">{escape(m.name)}</div>'
        f'<div class="cy">{"c. " if m.key == "joplin" else ""}{m.born_year}–{m.died_year}</div>'
        f'<div class="ck">{escape(m.known)}</div><div class="cp">Reading p. {read_pg(i)}</div></div>' for i, m in enumerate(MUSICIANS))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:76px;margin-top:22px">8 musicians, 8 readings</div>'
        f'<div class="sub" style="font-size:27px;margin-top:10px">From ragtime to jazz to the concert hall</div>'
        f'<div class="chk" style="display:grid;grid-template-columns:repeat(4,205px);gap:22px 20px;margin-top:44px">{cards}</div>'
        f'<div class="sub" style="font-size:22px;margin-top:26px">In order of birth year, with a timeline page that compares all eight lives</div>'
        f'<div class="band">8 readings <em>·</em> 8 question pages <em>·</em> answer keys</div></div>')


def two_shots(title, sub, a, b, la, lb, band):
    pair = "".join(
        f'<div style="width:420px"><div class="shot chk"><img src="{src}"></div><div class="lbl">{lab}</div></div>'
        for src, lab in ((a, la), (b, lb)))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div class="hd" style="font-size:72px;margin-top:20px">{title}</div>'
        f'<div class="sub" style="font-size:27px;margin-top:8px">{sub}</div>'
        f'<div style="display:flex;gap:44px;margin-top:30px">{pair}</div>'
        f'<div class="band">{band}</div></div>')


# ------------------------------------------------------------------ render
def node_env():
    env = dict(os.environ)
    if not env.get("NODE_PATH"):
        env["NODE_PATH"] = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
    return env


def render(jobs):
    path = os.path.join(BUILD, "jobs.json")
    with open(path, "w") as f:
        json.dump(jobs, f)
    subprocess.run(["node", RENDER_JS, path], check=True, env=node_env())


def write(name, text):
    p = os.path.join(BUILD, name)
    with open(p, "w") as f:
        f.write(text)
    return p


MEASURE_JS = r"""
const { chromium } = require('playwright'); const url = require('url');
(async () => {
  const [, , file, mode] = process.argv;
  const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: mode === 'sq' ? 1000 : 816, height: mode === 'sq' ? 1000 : 1056 } });
  await pg.goto(url.pathToFileURL(file).href, { waitUntil: 'load' }); await pg.evaluate(() => document.fonts.ready);
  const errs = await pg.evaluate((mode) => {
    const e = [];
    if (mode === 'pages') {
      document.querySelectorAll('.page').forEach((p, i) => {
        const pr = p.getBoundingClientRect(); const foot = p.querySelector('.foot'); const ft = foot ? foot.getBoundingClientRect().top : pr.bottom - 36;
        if (p.scrollHeight > p.clientHeight + 1) e.push(`page ${i + 1}: content taller than the page`);
        for (const c of p.children) {
          if (c === foot || c.classList.contains('wm')) continue;
          const r = c.getBoundingClientRect();
          if (r.bottom > ft - 3) e.push(`page ${i + 1}: .${c.className || c.tagName} bottom ${r.bottom.toFixed(0)} is past the footer rule ${ft.toFixed(0)}`);
          if (r.right > pr.right - 0.35 * 96 + 1 || r.left < pr.left + 0.35 * 96 - 1) { if (!c.querySelector('svg.tlsvg') && !/page doc/.test(p.className) ) e.push(`page ${i + 1}: .${c.className || c.tagName} is within 0.35in of the side edge`); }
        }
        p.querySelectorAll('*').forEach(el => {
          if (el.closest('.wm')) return;
          const r = el.getBoundingClientRect(); if (r.width === 0) return;
          if (r.right > pr.right - 0.35 * 96 + 2 || r.left < pr.left + 0.35 * 96 - 2) e.push(`page ${i + 1}: <${el.tagName.toLowerCase()}.${(el.className && el.className.baseVal === undefined) ? el.className : ''}> leaves the 0.35in margin`);
          if (el.scrollWidth > el.clientWidth + 1 && getComputedStyle(el).display !== 'inline' && el.tagName !== 'svg' && !(el instanceof SVGElement)) e.push(`page ${i + 1}: <${el.tagName.toLowerCase()}> text wider than its box`);
        });
        // text that wraps over a sibling: question numbers, ribbon rows are flex; check overlaps among direct children
        const kids = [...p.children].filter(c => c !== foot && !c.classList.contains('wm'));
        for (let a = 0; a < kids.length; a++) for (let c = a + 1; c < kids.length; c++) {
          const ra = kids[a].getBoundingClientRect(), rc = kids[c].getBoundingClientRect();
          if (ra.bottom > rc.top + 1 && rc.bottom > ra.top + 1 && ra.height > 0 && rc.height > 0) e.push(`page ${i + 1}: blocks ${a} and ${c} overlap`);
        }
      });
    } else {
      document.querySelectorAll('.chk').forEach(el => {
        const r = el.getBoundingClientRect(); const nm = el.dataset.name || el.className;
        const full = nm === 'block';
        if (!full && (r.left < 24 || r.top < 24 || r.right > 976 || r.bottom > 976)) e.push(`${nm}: within 24px of the image edge (${r.left.toFixed(0)},${r.top.toFixed(0)},${r.right.toFixed(0)},${r.bottom.toFixed(0)})`);
      });
      document.querySelectorAll('[data-nowrap]').forEach(el => { const r = el.getBoundingClientRect(); if (el.scrollWidth > el.clientWidth + 1 || r.left < 24 || r.right > 976) e.push(`title wider than the square: ${r.left.toFixed(0)}..${r.right.toFixed(0)}`); });
      const sq = document.querySelector('.sq'); if (sq.scrollHeight > sq.clientHeight + 1) e.push('square content overflows');
      const band = document.querySelector('.band'); const bt = band ? band.getBoundingClientRect().top : 1000;
      document.querySelectorAll('.sq > *').forEach(c => { if (c === band) return; const r = c.getBoundingClientRect(); if (r.bottom > bt - 8 && !c.classList.contains('store')) e.push(`.${c.className || c.tagName} runs into the band (bottom ${r.bottom.toFixed(0)}, band ${bt.toFixed(0)})`); });
      const nodes = [...document.querySelectorAll('.cov .nm, .cov .chk[data-name=mock], .cov .rib')];
      const mock = document.querySelector('[data-name=mock]'); const names = document.querySelectorAll('.cov .nm');
      if (mock) { const rm = mock.getBoundingClientRect(); names.forEach(n => { const rn = n.querySelector('span').getBoundingClientRect(); if (rn.right > rm.left - 8 && rn.bottom > rm.top && rn.top < rm.bottom) e.push('page mock-up covers a name'); }); }
    }
    return e;
  }, mode);
  console.log(JSON.stringify(errs)); await b.close();
})();
"""


def measure(html_path, mode):
    p = os.path.join(BUILD, "measure.js")
    with open(p, "w") as f:
        f.write(MEASURE_JS)
    out = subprocess.run(["node", p, html_path, mode], capture_output=True, text=True, env=node_env())
    if out.returncode != 0:
        return [f"measure failed: {out.stderr[-300:]}"]
    return json.loads(out.stdout.strip().splitlines()[-1])


def build():
    os.makedirs(BUILD, exist_ok=True)
    problems = verify_data()
    if problems:
        print("\n".join(problems))
        sys.exit("data check failed; not rendering")
    full = write("resource.html", html_doc(full_pages(), LONG_TITLE))
    prev = write("preview.html", html_doc(preview_pages(), "Preview"))
    render([{"html": full, "pdf": PDF}, {"html": prev, "pdf": PREVIEW_PDF}])
    for i in range(1, 5):
        subprocess.run(["pdftoppm", "-png", "-r", "110", "-f", str(i), "-l", str(i), "-singlefile", PREVIEW_PDF,
                        os.path.join(BUILD, f"pv{i}")], check=True)
    sq = [write("cover.html", cover_square("pv1.png")),
          write("p1.html", preview_square_1()),
          write("p2.html", two_shots("A reading and its questions", "One page to read, one page to answer", "pv1.png", "pv2.png",
                                      "Reading page", "Question page", "Five questions <em>·</em> one Music Connection")),
          write("p3.html", two_shots("Timeline and answer keys", "Compare all eight lives, then check every answer", "pv3.png", "pv4.png",
                                      "Timeline page", "Answer key", "Keys for all 8 musicians"))]
    outs = [COVER_PNG] + PREVIEW_PNGS
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 2} for h, o in zip(sq, outs)])
    write_upload()
    print(f"built {PDF}, {PREVIEW_PDF}, cover + 3 previews, UPLOAD.md, tpt.json")


# ------------------------------------------------------------------ UPLOAD.md and tpt.json
DESCRIPTION = f"""Need a Black History Month activity that is real reading, not busywork? Eight musicians, eight one-page readings with questions, and a full answer key, so you can print a page, hand it out and teach. Perfect for music class, a February sub plan or a quick reading station in grades 4–8.

WHAT'S INCLUDED ({TOTAL_PAGES} pages, PDF, US Letter)
• How to use this resource, with a page finder (1 page)
• Timeline of all eight lives with four comparing questions (1 page)
• 8 one-page readings, about 200 words each, with born and died facts, key words and a mini timeline: Scott Joplin, Florence Price, William Grant Still, Marian Anderson, Duke Ellington, Louis Armstrong, Ella Fitzgerald and John Coltrane (8 pages)
• 8 question pages: five reading questions and one Music Connection question for each musician (8 pages)
• Answer key for every reading and the timeline (4 pages)
• Thank you and please rate page (1 page) and terms of use and credits (1 page)
• Cover (1 page)

THE MUSICIANS: ragtime (Joplin), the concert hall (Price and Still), the great voice that sang at the Lincoln Memorial (Anderson), big band jazz (Ellington), the trumpet and improvisation (Armstrong), scat and song (Fitzgerald), and the saxophone (Coltrane). Each reading names well-documented facts only: birth and death, hometown, famous works with years and honors.

HOW IT WORKS
Students read the page, answer five questions in complete sentences, and finish with a Music Connection question they can do with a clap, a hum or a few words. The key gives full answers and tells you what to look for in the open ones. Use one a day through February, as stations, or as an easy sub plan.

• Grades 4–8 (reading level checked in the build)
• Print and go: black and one accent color, so it copies clearly in black and white
• Typographic design: no portraits, drawings or quotations

Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this.
Follow the Hudson Beat store for new music resources every week.

{DISCLOSURE}"""

SIX = None


def tpt_json():
    return {
        "price": "5.00", "license_price": "5.00", "tax_code": "Other Digital Goods - No Physical Media",
        "grades": ["4th-grade", "5th-grade", "6th-grade", "7th-grade"],
        "subjects": ["Music", "Black History", "Reading"],
        "tags": ["Black History Month", "Cultural Activities", "Worksheets", "Printables", "Activities"],
        "formats": ["PDF"], "pages": TOTAL_PAGES, "answer_key": "Included",
        "files": {"product": os.path.basename(PDF), "preview": os.path.basename(PREVIEW_PDF), "thumb1": "cover.png",
                  "thumb2": "preview-1.png", "thumb3": "preview-2.png", "thumb4": "preview-3.png"},
    }


def write_upload():
    up = f"""# UPLOAD: Black History Month Music Biographies (TpT 104)

These fields follow the order of TpT's "Add a resource" form. `tools/tpt.js publish` reads the title and description from the code blocks under 1 and 2, and everything else from `tpt.json`.

**Files to attach**
- Resource (digital download): `{os.path.basename(PDF)}`, {TOTAL_PAGES} pages, US Letter portrait.
- Thumbnails, in this order: `cover.png`, `preview-1.png`, `preview-2.png`, `preview-3.png` (all 2000 × 2000).
- Preview file: `{os.path.basename(PREVIEW_PDF)}`, 4 watermarked pages (a reading, its questions, the timeline, an answer key).

## 1. Title

```
{TITLE_TPT}
```
({len(TITLE_TPT)} characters; the limit is 80.)

## 2. Description

```
{DESCRIPTION}
```

## 3. Grades

4, 5, 6, 7 (TpT allows four; the description says grades 4–8).

## 4. Subjects

- Music
- Black History
- Reading

## 5. Tags

Black History Month, Cultural Activities, Worksheets, Printables, Activities

## 6. Resource type

Worksheets, Printables, Activities (PDF)

## 7. Price

**$5.00** (paid; {TOTAL_PAGES} pages with keys, owner range for 20+ page classroom singles $4.50–6.50).

## 8. Before you click publish

- [ ] List by **early January 2027**, ready for February (Black History Month).
- No bundle exists yet, so the "Part of the ... Bundle" closing line is left out; add it if a Black History or February bundle is queued.
- Facts and where to verify each one: `FACTS.md`.
- If TpT's Seasonal Titles rule blocks “Black History Month” in the title (027 was blocked on a holiday name), retitle to “Music Biographies | Reading Passages with Questions | Gr 4-8” and keep Black History Month in the tags and description.
"""
    with open(UPLOAD, "w") as f:
        f.write(up)
    with open(TPT_JSON, "w") as f:
        json.dump(tpt_json(), f, indent=2)
        f.write("\n")


# ------------------------------------------------------------------ checks
def verify_data():
    errs = []
    keys = [m.key for m in MUSICIANS]
    if len(set(keys)) != NM:
        errs.append("duplicate musician keys")
    if [m.born_year for m in MUSICIANS] != sorted(m.born_year for m in MUSICIANS):
        errs.append("musicians are not in order of birth year")
    for m in MUSICIANS:
        text = passage(m)
        nw = len(words(text))
        if not 180 <= nw <= 250:
            errs.append(f"{m.key}: passage has {nw} words (want 180-250)")
        fk = fk_grade(text)
        if fk > 8.5:
            errs.append(f"{m.key}: Flesch-Kincaid grade {fk:.1f} is above 8.5")
        for y in (m.born_year, m.died_year):
            if str(y) not in text:
                errs.append(f"{m.key}: year {y} not in the passage")
        for tok in m.place_tokens:
            if tok not in text:
                errs.append(f"{m.key}: '{tok}' not in the passage")
        if str(m.born_year) not in m.born_text or str(m.died_year) not in m.died_text:
            errs.append(f"{m.key}: fact strip does not match the years")
        if len(m.miles) != 6 or [y for y, _ in m.miles] != sorted(y for y, _ in m.miles):
            errs.append(f"{m.key}: need 6 chronological milestones")
        for y, _ in m.miles:
            if str(y) not in text:
                errs.append(f"{m.key}: milestone year {y} not in the passage")
        if m.miles[0][0] != m.born_year:
            errs.append(f"{m.key}: first milestone is not the birth year")
        if len(m.vocab) != 3:
            errs.append(f"{m.key}: need 3 key words")
        for t, _ in m.vocab:
            if t.lower() not in text.lower():
                errs.append(f"{m.key}: key word '{t}' not used in the passage")
        if len(m.qs) != 6 or [q.kind for q in m.qs] != ["mc", "sa", "calc", "sa", "sa", "open"]:
            errs.append(f"{m.key}: question kinds wrong: {[q.kind for q in m.qs]}")
        for n, q in enumerate(m.qs, 1):
            for ev in q.ev:
                if ev not in text:
                    errs.append(f"{m.key} Q{n}: evidence '{ev}' not found in the passage")
            if q.kind == "mc":
                if len(q.opts) != 3 or not 0 <= q.right < 3 or not q.ans.startswith("abc"[q.right] + ")"):
                    errs.append(f"{m.key} Q{n}: multiple choice key does not match its options")
                elif q.opts[q.right].split(",")[0].lower() not in q.ans.lower():
                    errs.append(f"{m.key} Q{n}: key text does not match the right option")
            if q.kind == "calc":
                a = calc_answer(q)
                if str(a) not in q.ans.split()[0]:
                    errs.append(f"{m.key} Q{n}: key says '{q.ans}' but the sum is {a}")
                for y in q.years:
                    if str(y) not in text:
                        errs.append(f"{m.key} Q{n}: year {y} not in the passage")
                if q.dates:
                    d0, d1 = q.dates
                    if d0.year != m.born_year or d1.year != m.died_year:
                        errs.append(f"{m.key} Q{n}: dates do not match birth and death years")
            if q.kind == "open" and "MUSIC CONNECTION" not in q.q:
                errs.append(f"{m.key} Q{n}: open question is not labelled MUSIC CONNECTION")
            if q.kind == "open" and "will vary" not in q.ans:
                errs.append(f"{m.key} Q{n}: open question key must say answers vary")
    # no passage quotes a person: quotation marks only wrap titles (capitalised words) or nicknames
    for m in MUSICIANS:
        for mt in re.findall(r"“([^”]+)”", passage(m)):
            if len(mt.split()) > 6:
                errs.append(f"{m.key}: long quotation in the passage: {mt[:40]}")
    return errs


def parse_html():
    p = os.path.join(BUILD, "resource.html")
    if not os.path.exists(p):
        return None
    return open(p, encoding="utf-8").read()


def verify_html():
    """Independent view of the rendered HTML: re-read passages and keys, recompute every numeric answer."""
    errs = []
    html = parse_html()
    if html is None:
        return ["build/resource.html missing: run gen.py first"], 0
    unesc = lambda s: re.sub(r"<[^>]+>", "", s).replace("&amp;", "&").replace("&#x27;", "'").replace("&quot;", '"')
    reads = {m.group(1): unesc(m.group(2)) for m in re.finditer(r'<div class="read" data-m="(\w+)">(.*?)</div>', html, re.S)}
    if set(reads) != {m.key for m in MUSICIANS}:
        errs.append(f"html has readings for {sorted(reads)}")
    calcs = 0
    for m in re.finditer(r'<div class="ka" data-m="(\w+)" data-q="(\d)" data-calc="(\d+)">', html):
        key, qn, val = m.group(1), int(m.group(2)), int(m.group(3))
        mus = BY[key]
        q = mus.qs[qn - 1]
        text = reads.get(key, "")
        if q.years:
            for y in q.years:
                if str(y) not in text:
                    errs.append(f"{key} Q{qn}: year {y} missing in rendered passage")
            if val != q.years[1] - q.years[0]:
                errs.append(f"{key} Q{qn}: rendered key {val} != {q.years[1] - q.years[0]}")
        else:
            from datetime import datetime
            ds = [datetime.strptime(x, "%B %d, %Y") for x in re.findall(r"[A-Z][a-z]+ \d{1,2}, \d{4}", q.q)]
            if len(ds) != 2:
                errs.append(f"{key} Q{qn}: cannot find two dates in the question")
            else:
                age = ds[1].year - ds[0].year - ((ds[1].month, ds[1].day) < (ds[0].month, ds[0].day))
                if val != age:
                    errs.append(f"{key} Q{qn}: rendered key {val} != age {age} recomputed from the dates")
                if str(ds[0].year) not in text or str(ds[1].year) not in text:
                    errs.append(f"{key} Q{qn}: dates not in the passage")
        calcs += 1
    if calcs != NM:
        errs.append(f"{calcs} numeric answers in the rendered keys, expected {NM}")
    nk = len(re.findall(r'<div class="ka" data-m="', html))
    if nk != NM * 6:
        errs.append(f"{nk} key rows for musicians, expected {NM * 6}")
    nq = len(re.findall(r'<section class="page" data-m="\w+" data-kind="q">', html))
    nr = len(re.findall(r'<section class="page" data-m="\w+" data-kind="read">', html))
    if nq != NM or nr != NM:
        errs.append(f"{nr} reading pages and {nq} question pages, expected {NM} each")
    # no images anywhere in the product HTML
    if "<img" in html:
        errs.append("resource.html contains an <img>: the product must be type and shapes only")
    return errs, calcs


def pdf_fonts(path):
    out = subprocess.run(["pdffonts", path], capture_output=True, text=True, check=True).stdout.splitlines()[2:]
    rows = []
    for line in out:
        parts = line.split()
        rows.append((parts[0], parts[-5]))
    return rows


def load_json(name):
    d = json.load(open(os.path.join(TPT, name)))
    return d["options"] if isinstance(d, dict) else d


def verify_files():
    errs = []
    from pypdf import PdfReader
    from PIL import Image
    for p in [PDF, PREVIEW_PDF, COVER_PNG, *PREVIEW_PNGS, UPLOAD, TPT_JSON, FACTS, os.path.join(TPT, "STYLE.md"), RENDER_JS]:
        if not os.path.exists(p):
            errs.append(f"missing {os.path.relpath(p, TPT)}")
    if errs:
        return errs
    for path, want_pages in ((PDF, TOTAL_PAGES), (PREVIEW_PDF, 4)):
        rd = PdfReader(path)
        if len(rd.pages) != want_pages:
            errs.append(f"{os.path.basename(path)}: {len(rd.pages)} pages, expected {want_pages}")
        for i, pg in enumerate(rd.pages):
            w, h = float(pg.mediabox.width), float(pg.mediabox.height)
            if abs(w - 612) > 1 or abs(h - 792) > 1:
                errs.append(f"{os.path.basename(path)} p{i + 1}: {w:.0f}x{h:.0f}pt, not US Letter")
        fonts = pdf_fonts(path)
        for name, emb in fonts:
            if emb != "yes":
                errs.append(f"{os.path.basename(path)}: font {name} not embedded")
        names = " ".join(n for n, _ in fonts).lower().replace(" ", "")
        for fam in ("oswald", "sourcesans3"):
            if fam not in names:
                errs.append(f"{os.path.basename(path)}: {fam} not found in PDF fonts")
        imgs = subprocess.run(["pdfimages", "-list", path], capture_output=True, text=True).stdout.strip().splitlines()[2:]
        if imgs:
            errs.append(f"{os.path.basename(path)}: contains {len(imgs)} embedded images (no portraits or pictures allowed)")
    rd = PdfReader(PDF)
    for i, pg in enumerate(rd.pages):
        n = i + 1
        t = (pg.extract_text() or "")
        if len(t.strip()) < 40:
            errs.append(f"PDF page {n} looks blank")
        tu = t.upper().replace("\n", " ")
        if P_R0 <= n < P_KEY0:
            mi = (n - P_R0) // 2
            nm = MUSICIANS[mi].name.upper()
            word = "READING" if (n - P_R0) % 2 == 0 else "QUESTIONS"
            if f"{word} {mi + 1}" not in tu or nm not in tu:
                errs.append(f"PDF page {n}: expected {word} {mi + 1} for {nm}")
        if P_KEY0 <= n < P_THANKS and "ANSWER KEY" not in tu:
            errs.append(f"PDF page {n}: answer key heading missing")
    txt = " ".join(PdfReader(PREVIEW_PDF).pages[i].extract_text() for i in range(4))
    if txt.count("PREVIEW") < 4:
        errs.append("preview PDF: watermark missing on some pages")
    for p in [COVER_PNG, *PREVIEW_PNGS]:
        if Image.open(p).size != (2000, 2000):
            errs.append(f"{os.path.basename(p)}: not 2000x2000")
    up = open(UPLOAD, encoding="utf-8").read()
    m = re.search(r"^## 1\. Title\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not m:
        errs.append("UPLOAD.md: title block not found")
    elif len(m.group(1).strip()) > 80:
        errs.append(f"UPLOAD.md: title is {len(m.group(1).strip())} chars (max 80)")
    for need in (DISCLOSURE, "$5", f"{TOTAL_PAGES} pages", "Please leave a rating", "Follow the Hudson Beat store"):
        if need not in up:
            errs.append(f"UPLOAD.md: missing '{need}'")
    if "checked by hand" in up.lower() or "handmade" in up.lower():
        errs.append("UPLOAD.md: says hand-checked/handmade")
    tj = json.load(open(TPT_JSON))
    tags, subs = set(load_json("TAG-OPTIONS.json")), set(load_json("SUBJECT-OPTIONS.json"))
    if not 1 <= len(tj["tags"]) <= 6 or any(t not in tags for t in tj["tags"]):
        errs.append(f"tpt.json tags invalid: {tj['tags']}")
    if not 1 <= len(tj["subjects"]) <= 3 or any(s not in subs for s in tj["subjects"]):
        errs.append(f"tpt.json subjects invalid: {tj['subjects']}")
    if not 1 <= len(tj["grades"]) <= 4:
        errs.append("tpt.json grades must be 1-4")
    if tj.get("pages") != TOTAL_PAGES:
        errs.append(f"tpt.json pages {tj.get('pages')} != {TOTAL_PAGES}")
    for slot, fn in tj["files"].items():
        if not os.path.exists(os.path.join(HERE, fn)):
            errs.append(f"tpt.json file {slot}: {fn} missing")
    if tj["price"] != "5.00":
        errs.append("tpt.json price should be 5.00")
    facts = open(FACTS, encoding="utf-8").read()
    if not re.search(r"^## Facts and sources", facts, re.M) or facts.find("## Facts and sources") > 400:
        errs.append("FACTS.md: 'Facts and sources' section must be at the top")
    for m_ in MUSICIANS:
        if m_.name not in facts:
            errs.append(f"FACTS.md: {m_.name} missing")
    return errs


def check_layout():
    errs = []
    for name, mode in (("resource.html", "pages"), ("preview.html", "pages"), ("cover.html", "sq"), ("p1.html", "sq"), ("p2.html", "sq"), ("p3.html", "sq")):
        p = os.path.join(BUILD, name)
        if not os.path.exists(p):
            errs.append(f"build/{name} missing")
            continue
        errs += [f"{name}: {e}" for e in measure(p, mode)]
    return errs


def check():
    errs = verify_data()
    e2, ncalc = verify_html()
    errs += e2
    errs += verify_files()
    errs += check_layout()
    if errs:
        print("CHECK FAILED")
        print("\n".join(" - " + e for e in errs[:60]))
        sys.exit(1)
    nwords = [len(words(passage(m))) for m in MUSICIANS]
    fks = [fk_grade(passage(m)) for m in MUSICIANS]
    print(f"CHECK OK: {NM} readings ({min(nwords)}-{max(nwords)} words, FK grade {min(fks):.1f}-{max(fks):.1f}), {NM * 6} questions with keys, "
          f"{ncalc} numeric answers recomputed from the rendered HTML, evidence quoted in every passage; PDF {TOTAL_PAGES} Letter pages with no images, "
          f"preview 4, fonts embedded; layout measured (no overflow, margins, overlaps); images 2000x2000; UPLOAD.md, tpt.json and FACTS.md ok.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()

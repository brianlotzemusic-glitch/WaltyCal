"""The example sets the generator can build: python3 gen.py [pilot1|pilot2]"""
import dataclasses
from gen_pieces import PIECES as PILOT1, PIECES_32
from pieces_y1a import FIRST_LIGHT
from pieces_y1b import BLUE
from pieces_new import LATIN, ROCK
from pieces_y4 import CROSSROADS
from core import level_of

def _p(piece, book, n):
    return dataclasses.replace(piece, num=n, book=book, level=level_of(book, n))

# Revised pilot for the five-book plan: Foundation (Level 1.5 to 3) and four Upper books (Level 3 to 5 each)
PILOT2 = [_p(FIRST_LIGHT, "Foundation", 1), _p(LATIN, "Foundation", 100),
          _p(BLUE, "Book 1", 1), _p(CROSSROADS, "Book 1", 100), _p(ROCK, "Book 2", 50)]
SETS = {"pilot1": (PILOT1, "109-band-sight-reading-pilot"), "pilot2": (PILOT2, "110-band-sight-reading-pilot-2")}

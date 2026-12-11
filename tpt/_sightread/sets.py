"""The example sets the generator can build: python3 gen.py [pilot1|pilot2]"""
import dataclasses
from gen_pieces import PIECES as PILOT1, PIECES_32
from pieces_y1a import FIRST_LIGHT
from pieces_y1b import BLUE
from pieces_new import LATIN, ROCK
from pieces_y4 import CROSSROADS
from core import level_of

from plans30 import FULL, SOFT, rotated
ROT = {("Latin groove", 2): "full_r", ("Blue Lantern", 2): "soft_r", ("Pop-rock anthem", 2): "soft_r", ("Crossroads", 1): "soft_r", ("First Light", 2): "soft_r"}   # roles rotate: 2nd and 3rd players get the tune

def _p(piece, book, n):
    plans = dict(piece.plans); plans["soft_r"] = rotated(plans.get("soft", SOFT), 1); plans["full_r"] = rotated(plans.get("full", FULL), 1)
    secs = [dataclasses.replace(s, plan=ROT[(piece.title, i)]) if (piece.title, i) in ROT else s for i, s in enumerate(piece.sections)]
    return dataclasses.replace(piece, num=n, book=book, level=level_of(book, n), plans=plans, sections=secs)

# Revised pilot for the five-book plan: Foundation (Level 1.5 to 3) and four Upper books (Level 3 to 5 each)
PILOT2 = [_p(FIRST_LIGHT, "Foundation", 1), _p(LATIN, "Foundation", 100),
          _p(BLUE, "Book 1", 1), _p(CROSSROADS, "Book 1", 100), _p(ROCK, "Book 2", 50)]
SETS = {"pilot1": (PILOT1, "109-band-sight-reading-pilot"), "pilot2": (PILOT2, "110-band-sight-reading-pilot-2")}

SETS["foundation"] = (None, "111-band-sight-reading-foundation-draft")     # composed on demand by foundation.py
def get_set(name):
    pieces, folder = SETS[name]
    if pieces is None:
        from foundation import step1
        pieces = step1()
    return pieces, folder

SETS["foundation100"] = (None, "111-band-sight-reading-foundation")     # all 100 Foundation examples: 1-10 from foundation.py, 11-100 from gen2.py (cached in /tmp/found_*.pkl)
_get = get_set
SETS["book1"] = (None, "122-band-sight-reading-book-1")          # all 100 Upper Book 1 examples from gen_up.py (cached in cache/book1.pkl)
SETS["book2"] = (None, "131-band-sight-reading-book-2")
SETS["book4"] = (None, "130-band-sight-reading-book-4")
SETS["book3"] = (None, "125-band-sight-reading-book-3")          # Upper Book 3 (minor keys and modes) from gen_up3.py (cached in cache/book3.pkl)
def get_set(name):
    if name in ("book1", "book2", "book3", "book4"):
        import pickle, os
        P = pickle.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cache", name + ".pkl"), "rb"))
        return [P[n] for n in sorted(P)], SETS[name][1]
    if name == "foundation100":
        import pickle, glob
        from foundation import step1
        pieces = list(step1()); extra = {}
        import os
        cf = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cache", "foundation_11_100.pkl")
        if os.path.exists(cf): extra.update(pickle.load(open(cf, "rb")))
        else:
            for f in glob.glob("/tmp/found_*.pkl"): extra.update(pickle.load(open(f, "rb")))
        return pieces + [extra[n] for n in sorted(extra)], SETS[name][1]
    return _get(name)

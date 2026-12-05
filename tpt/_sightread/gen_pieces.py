import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pieces_y1a import FIRST_LIGHT
from pieces_y1b import HARVEST, PARADE, BLUE, HARBOR
from pieces_y4 import CROSSROADS
from pieces_new import LATIN, ROCK
PIECES = [FIRST_LIGHT, HARVEST, PARADE, BLUE, HARBOR, LATIN, ROCK, CROSSROADS]

# Examples are 24 bars (three 8-bar systems) so four fit on a page: the repeat / middle section that can go without breaking the form is dropped.
import dataclasses
_DROP = {("Y1", 1): 0, ("Y1", 25): 1, ("Y1", 50): 2, ("Y1", 75): 1, ("Y1", 100): 3, ("Y4", 100): 2}
PIECES_32 = PIECES
def _trim(p):
    d = _DROP[(f"Y{p.year}", p.num)]; secs = [s for i, s in enumerate(p.sections) if i != d]
    if secs[0].tempo is None: secs[0] = dataclasses.replace(secs[0], tempo=p.sections[0].tempo)     # the opening tempo mark moves with the opening
    return dataclasses.replace(p, sections=secs)
PIECES_24 = [_trim(p) for p in PIECES_32 if (f"Y{p.year}", p.num) in _DROP]
PIECES = PIECES_32      # full 32-bar examples; two per page, like the reference book

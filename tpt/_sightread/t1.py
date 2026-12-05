import sys, os, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engrave import *
from pieces_y1a import FIRST_LIGHT
b = build(FIRST_LIGHT)
asg, errs = assign_all(b)
print("assign problems:", *errs, sep="\n  ")
out = "/tmp/sr_test"; shutil.rmtree(out, ignore_errors=True); os.makedirs(out)
open(f"{out}/score.ly","w").write(score_ly([b],[asg]))
for nm in ["Trumpet in Bb","Alto Saxophone","Tuba","Snare Drum / Aux","Bass Drum / Cymbals","Timpani"]:
    open(f"{out}/{nm[:6].replace(' ','_')}.ly","w").write(part_ly([b],[asg],PART[nm]))
import glob
res = compile_all(sorted(glob.glob(f"{out}/*.ly")), out)
for k,(rc,log) in res.items():
    bad=[l for l in log.splitlines() if "error" in l.lower() or "warning" in l.lower()]
    print(os.path.basename(k), rc, *bad[:6], sep="\n   ")

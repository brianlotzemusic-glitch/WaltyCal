import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from checks import *
import importlib
mod, name = sys.argv[1], sys.argv[2]
P = getattr(importlib.import_module(mod), name)
b = build(P); asg, errs = assign_all(b)
print(P.title, "- bars:", len(b.bars)); 
for e in errs: print("  ASSIGN:", e)
for nm, bad in run_all(b, asg):
    print(f"[{'ok' if not bad else str(len(bad))+' PROBLEMS'}] {nm}")
    for x in bad[:12]: print("     ", x)

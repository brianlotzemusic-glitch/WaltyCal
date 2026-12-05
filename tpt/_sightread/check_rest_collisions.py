"""Find rests that touch notes/stems/rests of the other voice in the snare + bass drum book, example by example, using LilyPond's own grob extents."""
import sys, os, re, subprocess
sys.path.insert(0, '/home/user/WaltyCal/tpt/_sightread')
import sets, build, engrave
from concurrent.futures import ThreadPoolExecutor
TOL = float(os.environ.get("TOL", "0.15"))
SCM = r'''
#(define (iv-overlap? a b tol)
   (and (not (interval-empty? a)) (not (interval-empty? b))
        (< (- (car a) tol) (cdr b)) (< (- (car b) tol) (cdr a))))
#(define (chk sys)
   (let* ((els (ly:grob-array->list (ly:grob-object sys 'all-elements)))
          (items (filter (lambda (g) (memq (grob::name g) '(Rest NoteHead Stem))) els)))
     (for-each
       (lambda (r)
         (if (eq? (grob::name r) 'Rest)
             (for-each
               (lambda (o)
                 (if (not (eq? o r))
                     (if (and (iv-overlap? (ly:grob-extent r sys X) (ly:grob-extent o sys X) %(tol)s)
                              (iv-overlap? (ly:grob-extent r sys Y) (ly:grob-extent o sys Y) %(tol)s))
                         (format (current-error-port) "COLLISION rest-vs-~a at ~a~%" (grob::name o) (ly:moment-main (grob::when r))))))
               items)))
       items)))
'''
def run(n, piece, tol):
    b = build.build(piece); asg, _ = engrave.assign_all(b)
    ly = engrave.part_ly([b], [asg], engrave.PART["Snare Drum"])
    ly = ly.replace('\\layout {', '\\layout { \\context { \\Score \\override System.after-line-breaking = #chk } ', 1)
    ly = ly.replace('\\version "2.24.3"', '\\version "2.24.3"\n' + SCM.replace("%(tol)s", str(tol)), 1)
    d = f'/tmp/coll/e{n:03d}'; os.makedirs(d, exist_ok=True); open(f'{d}/e.ly', 'w').write(ly)
    r = subprocess.run(['lilypond', '-dno-point-and-click', '-o', f'{d}/e', f'{d}/e.ly'], capture_output=True, text=True)
    starts = []; t = 0
    for cx in b.bars: starts.append(t); t += cx.meter.ticks
    hits = {}
    for m in re.finditer(r'COLLISION rest-vs-(\w+) at (\d+)(?:/(\d+))?', r.stderr):
        ticks = int(m.group(2)) * 48 // int(m.group(3) or 1)
        bar = max(i for i, s in enumerate(starts) if s <= ticks) + 1
        hits.setdefault(bar, set()).add(m.group(1))
    err = [l for l in r.stderr.splitlines() if 'error' in l.lower()]
    return n, hits, err
if __name__ == "__main__":
    P, _ = sets.get_set(os.environ.get('SET', 'foundation100'))
    sel = [p for p in P if (len(sys.argv) < 2 or p.num in map(int, sys.argv[1:]))]
    with ThreadPoolExecutor(4) as ex:
        res = list(ex.map(lambda p: run(p.num, p, TOL), sel))
    bad = [(n, h, e) for n, h, e in res if h or e]
    tot = sum(len(h) for n, h, e in res)
    print(f"examples checked: {len(res)}; examples with a rest touching something: {sum(1 for n,h,e in res if h)}; bars affected: {tot}")
    for n, h, e in bad[:40]: print(n, {b: sorted(v) for b, v in sorted(h.items())}, e[:1])

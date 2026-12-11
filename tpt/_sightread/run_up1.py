import sys, pickle, time
sys.path.insert(0, '.')
from gen_up1 import *
res = {}; bad = {}
t0 = time.time()
ns = [int(x) for x in sys.argv[3:]] if len(sys.argv) > 3 else range(int(sys.argv[1]), int(sys.argv[2]) + 1)
for n in ns:
    try: p, s = make_example(n); res[n] = p
    except Exception as e: bad[n] = str(e)[:400]
    print(n, "ok" if n in res else "FAIL " + bad[n], round(time.time() - t0), flush=True)
pickle.dump(res, open(f"/tmp/book1n_{sys.argv[1]}_{sys.argv[2]}.pkl", "wb")); print("failed:", sorted(bad))

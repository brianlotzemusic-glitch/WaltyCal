import sys, pickle, time
sys.path.insert(0, '.')
from gen2 import *
res = {}; bad = {}
t0 = time.time()
for n in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
    try: p, s = make_example(n); res[n] = p
    except Exception as e: bad[n] = str(e)[:300]
    print(n, "ok" if n in res else "FAIL " + bad[n], round(time.time() - t0), flush=True)
pickle.dump(res, open(f"/tmp/found_{sys.argv[1]}_{sys.argv[2]}.pkl", "wb")); print("failed:", sorted(bad))

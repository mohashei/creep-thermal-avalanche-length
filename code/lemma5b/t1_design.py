# t1_design.py -- designed counterexample to (T1) with kappa*G0 < 1/2 (ring of 4, c = 2), then a local random search.
import sys
sys.path.insert(0, '/home/claude/work/lemma5b')
import numpy as np
from chain import Ring, Sys, at_rest, explore

R = Ring(4, 1.0, 2.0, 0.05, 1.0, 1.0, 3.9)
G0, G1 = R.G[0, 0], R.G[0, 1]
print("ring of 4, c=2, m2=0.05, U=3.9U1: kG0=%.4f kG1=%.4f kG2=%.4f xU=%.4f Ds=%.4f U=%.5f" % (G0, G1, R.G[0, 2], R.xU, R.Ds, R.U))
rng = np.random.default_rng(5)
found = 0; tried = 0
best = None
for t in range(200000):
    Di = rng.uniform(1.6, R.Ds); Dj = rng.uniform(1.0, 1.2)
    xj = rng.uniform(0.5*G0*Dj, R.xU)
    y = rng.uniform(0.3, 0.36)                 # margin of i after the kick of j
    xi = y + G1*Dj
    base = [[Di, 9.0, 9.0], [Dj, 9.0, 9.0], [9.0, 9.0], [9.0, 9.0]]
    d = np.array([0.5*Di - xi, 0.5*Dj - xj, 0.0, 0.0])
    S = Sys(R, d, base)
    if not at_rest(S): continue
    res = explore(S, R.U, stop_at_negative=False)
    if (1, 1, 0, 0) not in dict((h, e) for h, bt, e in res["order"]): continue
    tried += 1
    for dl in (0.01, 0.02, 0.03, 0.05, 0.08, 0.12):
        T = S.copy(); T.set_width(1, 0, Dj + dl)
        if not at_rest(T):
            found += 1
            if best is None:
                best = (Di, Dj, xi, xj, dl, d.copy())
            break
print("configurations at rest whose basin contains the node (1,1,0,0): %d ; rest lost after lengthening the width of site 1: %d" % (tried, found))
if best:
    Di, Dj, xi, xj, dl, d = best
    print("example: widths (%.5f, %.5f, 9, 9), margins x_0=%.5f x_1=%.5f, positions d=%s, lengthening %.2f" % (Di, Dj, xi, xj, np.round(d, 5), dl))
    S = Sys(R, d, [[Di, 9.0, 9.0], [Dj, 9.0, 9.0], [9.0, 9.0], [9.0, 9.0]])
    print("   before:", [(h, round(float(bt), 5), round(float(e), 5)) for h, bt, e in explore(S, R.U, stop_at_negative=False)["order"]], "at rest", at_rest(S))
    T = S.copy(); T.set_width(1, 0, Dj + dl)
    print("   after :", [(h, round(float(bt), 5), round(float(e), 5)) for h, bt, e in explore(T, R.U, stop_at_negative=False)["order"]], "at rest", at_rest(T))

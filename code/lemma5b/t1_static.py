# t1_static.py -- static hunt for counterexamples to (T1): random configurations at rest (not driven), one first width lengthened.
# Exact enumeration.  Reports, per parameter set, the number of configurations at rest tried and the number that lose rest.
import sys
sys.path.insert(0, '/home/claude/work/lemma5b')
import numpy as np
from chain import Ring, Sys, at_rest, explore

def hunt(N, c, m2, ratio, ntry, seed):
    R = Ring(N, 1.0, c, m2, 1.0, 1.0, ratio, seed)
    rng = np.random.default_rng(seed + 1000)
    nrest = nlost = 0; first = None; z = tuple([0]*N)
    for t in range(ntry):
        # first widths short with probability 0.7, later widths: short w.p. 0.3
        base = []
        for j in range(N):
            w0 = rng.uniform(1.0, R.Ds) if rng.random() < 0.7 else rng.uniform(R.Ds, R.Ds + 3)
            ws = [w0] + [rng.uniform(1.0, R.Ds) if rng.random() < 0.3 else rng.uniform(R.Ds, R.Ds + 3) for l in range(6)]
            base.append(ws)
        # margins: between 0 and 1.3 xU
        x = rng.uniform(0.0, 1.3*R.xU, N)
        d = np.array([0.5*base[j][0] - x[j] for j in range(N)])
        S = Sys(R, d, base)
        if not at_rest(S): continue
        res = explore(S, R.U, stop_at_negative=False)
        hopping = sorted({j for (hh, bt, e) in res["order"] for j in range(N) if hh[j] > 0})
        if not hopping: continue
        nrest += 1
        found = False
        for j in hopping:
            for dl in np.linspace(0.02, 1.0, 25):
                T = S.copy(); T.set_width(j, 0, base[j][0] + dl)
                if not at_rest(T):
                    found = True
                    if first is None: first = (j, dl, np.round(d, 4), [np.round(b[:3], 4) for b in base])
                    break
            if found: break
        nlost += found
    return R, nrest, nlost, first

if __name__ == "__main__":
    ntry = int(sys.argv[1])
    for (N, c, m2, ratio) in ((3, 0.2, 0.05, 3.9), (3, 0.5, 0.05, 3.9), (3, 2.0, 0.05, 3.9), (4, 0.5, 0.05, 3.9), (4, 2.0, 0.05, 3.9), (4, 5.0, 0.05, 3.9), (5, 5.0, 0.02, 3.9), (4, 2.0, 0.05, 2.0), (4, 5.0, 0.05, 1.5)):
        R, nrest, nlost, first = hunt(N, c, m2, ratio, ntry, 1)
        print("N=%d c=%.1f m2=%.2f U/U1=%.1f kG0=%.3f kG1=%.3f : configurations at rest with a non-trivial basin %d ; rest lost by lengthening one hopped first width in %d" % (N, c, m2, ratio, R.kappa*R.G0, R.kappa*R.G[0,1], nrest, nlost))
        if first: print("     first: site %d, +%.3f, d=%s, widths=%s" % (first[0], first[1], first[2], first[3]))

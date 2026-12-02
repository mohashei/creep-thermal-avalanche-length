# gridF.py -- exact enumeration on a height grid (random field + elastic energy, as in hard_questions.md 0.1):
# is "there is an escape" (steps +-1, staying ahead of the start) equivalent to "there is a monotone escape" (steps +1 only)?
import numpy as np, itertools, sys, heapq
def run(N, Hmax, nsamp, seed, cE, Gam, sig, ring=True):
    rng = np.random.default_rng(seed); found = 0; both = 0; none = 0
    nodes = list(itertools.product(range(Hmax+1), repeat=N))
    for it in range(nsamp):
        X = rng.normal(rng.uniform(-0.5, 1.0), sig, (N, Hmax))          # cell energies
        def E(d):
            e = sum(X[i, :d[i]].sum() for i in range(N))
            for i in range(N):
                j = (i+1) % N
                if N == 2 and i == 1: break
                e += 0.5*cE*(d[i]-d[j])**2
            # bonds to frozen outer neighbours on an open chain
            if not ring: e += 0.5*cE*(d[0]**2 + d[-1]**2)
            return e
        En = {d: E(d) for d in nodes}
        def search(monotone):
            start = tuple([0]*N); seen = {start}; stack = [start]
            while stack:
                d = stack.pop()
                if En[d] < -1e-12: return True
                for i in range(N):
                    for s in ((1,) if monotone else (1, -1)):
                        g = list(d); g[i] += s
                        if g[i] < 0 or g[i] > Hmax: continue
                        g = tuple(g)
                        if g in seen or En[g] > Gam + 1e-12: continue
                        seen.add(g); stack.append(g)
            return False
        a = search(False); b = search(True)
        if a and not b: found += 1; print("COUNTEREXAMPLE", N, Hmax, seed, it); print(X)
        elif a: both += 1
        else: none += 1
        assert not (b and not a)
    return found, both, none
tot = [0, 0, 0]
for (N, Hmax, ring) in ((2, 4, False), (3, 3, True), (3, 3, False), (4, 2, True)):
    for (cE, Gam, sig) in ((0.3, 1.0, 1.0), (1.0, 1.0, 1.0), (2.0, 2.0, 1.5), (0.1, 0.5, 0.5)):
        f, b, n = run(N, Hmax, int(sys.argv[1]), 7, cE, Gam, sig, ring); tot[0] += f; tot[1] += b; tot[2] += n
print("escape but no monotone escape: %d ; both kinds of escape: %d ; no escape: %d" % tuple(tot))

# lemmaR_check.py -- counterexample hunt for Lemma R (resampling a set of first widths, with compensating pushes of the well).
# System 1: first widths s_b (b in B).  System 2: first widths s'_b >= s_b, well advanced at b by
#     delta_b = max( (s'_b - s_b)(1 - kappa G0), s'_b/2 - d_b , 0 ) / (m2 G0).
# Claim: least node at rest ahead of n in system 1 <= that of system 2 (hop vectors), and total displacement likewise.
# Exact enumeration on small rings; counts of cases only.
import sys
sys.path.insert(0, '/home/claude/work/lemma5b')
import numpy as np
from chain import Ring, Sys, at_rest, initial_state, next_trigger, push_well, relax, size

def one(R, S1, B, sig, scale):
    N = R.N
    S2 = S1.copy(); delta = np.zeros(N)
    for b, sg in zip(B, sig):
        s = S1.width(b, 0); sp = s + sg
        S2.set_width(b, 0, sp)
        delta[b] = scale * max(sg*(1 - R.kappa*R.G0), 0.5*sp - S1.d[b], 0.0) / (R.m2*R.G0)
    S2 = S2.push(delta)
    h1, _ = relax(S1.copy()); h2, _ = relax(S2.copy())
    z1 = size(S1, h1); z2 = size(S2, h2)
    ok = all(a <= b for a, b in zip(h1, h2)) and z1 <= z2 + 1e-9
    return ok, z1, z2, delta.sum()

def run(N, c, m2, lam, ratio, seed, ntrig, scale, rng):
    R = Ring(N, 1.0, c, m2, 1.0, lam, ratio, seed)
    S = initial_state(R)
    n = bad = 0; nz = 0; worst = 0.0
    for t in range(ntrig):
        lo, hi = next_trigger(S)
        Sa = push_well(S, hi)                       # just past a trigger: n is not at rest in system 1
        Sb = push_well(S, rng.uniform(0, 1)*lo)     # at rest
        for S1 in (Sa, Sb):
            for rep in range(3):
                k = rng.integers(1, 3)
                B = list(rng.choice(N, size=k, replace=False))
                sig = rng.exponential(0.5, size=k) * (rng.random(k) < 0.8)
                # also shorten the first width of one site of B in system 1 at random (so that system 1 moves more often)
                T1 = S1.copy()
                if rng.random() < 0.5:
                    b = B[0]; w0 = T1.width(b, 0); lo_w = max(R.Dm, 2*T1.d[b] + 1e-6)
                    if lo_w < w0: T1.set_width(b, 0, rng.uniform(lo_w, w0))
                ok, z1, z2, dsum = one(R, T1, B, sig, scale)
                n += 1; bad += (not ok); nz += (z1 > 1e-9)
                if z2 > 0: worst = max(worst, z1 / z2)
        h, S = relax(Sa)
    return n, bad, nz, worst

if __name__ == "__main__":
    ntrig = int(sys.argv[1])
    rng = np.random.default_rng(11)
    for scale in (1.0, 0.5):
        tot = [0, 0, 0]; w = 0.0
        for (N, c, m2, lam, ratio) in ((4, 0.15, 0.05, 0.5, 3.0), (4, 0.5, 0.05, 0.5, 3.0), (5, 2.0, 0.05, 0.5, 3.5), (5, 0.5, 0.2, 1.0, 2.0)):
            n, bad, nz, worst = run(N, c, m2, lam, ratio, 3, ntrig, scale, rng)
            tot[0] += n; tot[1] += bad; tot[2] += nz; w = max(w, worst)
            print("  N=%d c=%.2f m2=%.2f lam=%.1f U/U1=%.1f : %d comparisons (%d with a moving system 1), violations %d, largest S1/S2 %.3f" % (N, c, m2, lam, ratio, n, nz, bad, worst))
        print("push scaled by %.1f: %d comparisons, %d with system 1 moving, %d violations, largest S1/S2 %.3f" % (scale, tot[0], tot[2], tot[1], w))

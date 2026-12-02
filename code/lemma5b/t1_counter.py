# t1_counter.py -- (T1) "rest is monotone in the widths": explicit counterexample and a random hunt.
# Exact enumeration on small rings.  Not a simulation.
import sys
sys.path.insert(0, '/home/claude/work/lemma5b')
import numpy as np
from chain import Ring, Sys, at_rest, explore, initial_state, next_trigger, push_well, relax


def explicit():
    # ring of 2 (both neighbours of a site are the other site), kappa=1, Dm=1, U=4U1.
    # choose c and m2 so that kappa*G0 = 0.75, kappa*G1 = 0.25 up to m2:  m2 -> 0, c' = 2c = 0.5
    print("--- explicit example, ring of 2")
    for m2 in (1e-9, 0.01):
        R = Ring(2, 1.0, 0.25, m2, 1.0, 1.0, 4.0)
        G0, G1 = R.G[0, 0], R.G[0, 1]
        # margins at the state: x_i, x_j; first widths 1, 1; second widths 10 (long, never crossed in band)
        # choose x_i, x_j so that E(e_i+e_j) is slightly positive
        xj = 0.45 * R.xU / 0.75
        Ej_needed = 0.003
        # E_ij = (x_i - G0/2) + (x_j - G1 - G0/2)   (kappa = 1, widths 1)
        xi = Ej_needed + G0 + G1 - xj
        base = [[1.0, 10.0, 10.0], [1.0, 10.0, 10.0]]
        d = np.array([0.5 - xi, 0.5 - xj])
        S = Sys(R, d, base)
        print("m2=%g  kG0=%.4f kG1=%.4f  U/U1=4  xU=%.4f  Ds=%.3f  margins x_i=%.4f x_j=%.4f" % (m2, G0, G1, R.xU, R.Ds, xi, xj))
        res = explore(S, R.U, stop_at_negative=False)
        print("   basin nodes (hops, pass, energy):", [(h, round(bt, 4), round(e, 5)) for h, bt, e in res["order"]])
        print("   at rest with width_j = 1.0 :", at_rest(S))
        for dl in (0.02, 0.05, 0.0735, 0.08, 0.1, 0.2, 0.3, 0.3265, 0.34, 0.5, 1.0, 3.0):
            T = S.copy()
            T.set_width(1, 0, 1.0 + dl)
            r = explore(T, R.U, stop_at_negative=False)
            en = dict((h, e) for h, bt, e in r["order"])
            print("   width_j = %.4f  at rest: %-5s  E(1,1) = %s" % (1.0 + dl, at_rest(T), "%.5f" % en[(1, 1)] if (1, 1) in en else "not reached"))


def hunt(N, c, m2, lam, ratio, nseeds, ntrig, mode):
    """drive a ring; at states at rest (half way to the next trigger) lengthen one width and test rest."""
    tried = lost = 0
    first = None
    for seed in range(nseeds):
        R = Ring(N, 1.0, c, m2, 1.0, lam, ratio, seed)
        S = initial_state(R)
        for t in range(ntrig):
            lo, hi = next_trigger(S)
            # sample the state shortly before the trigger (basins are largest there) and half way
            for frac in (0.5, 0.98):
                Sb = push_well(S, frac * lo)
                if not at_rest(Sb):
                    continue
                res = explore(Sb, R.U, stop_at_negative=False)
                hopping = sorted({j for (hh, bt, e) in res["order"] for j in range(N) if hh[j] > 0})
                for j in range(N):
                    w0 = Sb.width(j, 0)
                    if mode == "hopped" and j not in hopping:
                        continue
                    for dl in (0.02, 0.05, 0.1, 0.2, 0.4, 0.8):
                        T = Sb.copy()
                        T.set_width(j, 0, w0 + dl)
                        tried += 1
                        if not at_rest(T):
                            lost += 1
                            if first is None:
                                first = (seed, t, frac, j, w0, dl, list(Sb.d), [Sb.width(i, 0) for i in range(N)], [Sb.width(i, 1) for i in range(N)])
            Sa = push_well(S, hi)
            h, S = relax(Sa)
    return tried, lost, first


if __name__ == "__main__":
    explicit()
    print("--- random hunt: lengthen the first width of a site (by 0.02 ... 0.8), state at rest before")
    nseeds = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    ntrig = int(sys.argv[2]) if len(sys.argv) > 2 else 150
    for (N, c, m2, lam, ratio) in ((3, 0.5, 0.05, 0.5, 3.5), (4, 0.15, 0.03, 0.5, 3.0), (4, 0.5, 0.03, 0.5, 3.0), (4, 2.0, 0.03, 0.5, 3.0), (5, 2.0, 0.03, 0.5, 3.9), (5, 5.0, 0.03, 0.3, 3.9)):
        R = Ring(N, 1.0, c, m2, 1.0, lam, ratio)
        tried, lost, first = hunt(N, c, m2, lam, ratio, nseeds, ntrig, "hopped")
        print("N=%d c=%.2f m2=%.2f lam=%.1f U/U1=%.1f  kG0=%.3f : sites that hop in the basin, lengthened: %d trials, rest lost in %d" % (N, c, m2, lam, ratio, R.kappa * R.G0, tried, lost))
        if first:
            print("      first case: seed %d trigger %d frac %.2f site %d width %.4f + %.2f ; d=%s first widths=%s" % (first[0], first[1], first[2], first[3], first[4], first[5], np.round(first[6], 4), np.round(first[7], 4)))

# window_check.py -- counterexample hunt for the helper window lemma (Lemma W of step5_helpers_attempt.md).
# At a trigger of kind (a) with a long top hop at site e, every helper site j != e must satisfy
#     0 <= c_j := (1 - kappa G0) Delta_j / 2 - d_j <= iota_j ,
#     iota_j = kappa sum_{i != j} G_ij Dhat_i + max_{i != j hopping} (G_ij / G0) (x_U + kappa G_ij Dhat_j / 2),
# where Dhat is the total width of the helper hops (all hops of the lowest escape before the top hop).
# Exact enumeration; counts of cases only.
import sys
sys.path.insert(0, '/home/claude/work/lemma5b')
import numpy as np
from chain import Ring, Sys, at_rest, initial_state, next_trigger, push_well, relax, lowest_escape

def run(N, c, m2, lam, ratio, seed, ntrig):
    R = Ring(N, 1.0, c, m2, 1.0, lam, ratio, seed)
    S = initial_state(R); st = dict(trig=0, a_long_helpers=0, helper_sites=0, viol_low=0, viol_up=0, single=0)
    worst = 0.0; rows = []
    for t in range(ntrig):
        lo, hi = next_trigger(S); Sa = push_well(S, hi)
        H, edges, end = lowest_escape(Sa, R.U)
        st["trig"] += 1
        i0 = next(i for i, (hp, j, nb) in enumerate(edges) if nb >= H - 1e-13)
        hp, e, nb = edges[i0]
        kind_a = abs(H - R.U) < 1e-6
        topw = Sa.width(e, hp[e])
        if kind_a and topw > R.Ds and i0 > 0 and i0 == len(edges) - 1:
            st["a_long_helpers"] += 1
            Dhat = Sa.D(hp)                       # helper hops
            sites = [j for j in range(N) if hp[j] > 0]
            if len(sites) == 1 and hp[sites[0]] == 1: st["single"] += 1
            for j in sites:
                if j == e: continue
                st["helper_sites"] += 1
                cj = 0.5*(1 - R.kappa*R.G0)*Sa.width(j, 0) - Sa.d[j]
                others = [i for i in sites if i != j] + ([e] if e != j else [])
                io = R.kappa*sum(R.G[i, j]*Dhat[i] for i in range(N) if i != j) + max((R.G[i, j]/R.G0)*(R.xU + 0.5*R.kappa*R.G[i, j]*Dhat[j]) for i in set(others))
                if cj < -1e-7: st["viol_low"] += 1
                if cj > io + 1e-7: st["viol_up"] += 1
                worst = max(worst, cj/io)
                rows.append((abs((j - e + N//2) % N - N//2), cj, io))
        h, S = relax(Sa)
    return R, st, worst, rows

if __name__ == "__main__":
    ntrig = int(sys.argv[1])
    for (N, c, m2, lam, ratio) in ((6, 0.15, 0.03, 0.5, 3.0), (6, 0.5, 0.03, 0.5, 3.0), (6, 2.0, 0.03, 0.5, 3.0), (7, 2.0, 0.03, 0.3, 3.9)):
        R, st, worst, rows = run(N, c, m2, lam, ratio, 2, ntrig)
        print("N=%d c=%.2f m2=%.2f lam=%.1f U/U1=%.1f kG0=%.3f : triggers %d, kind (a) long top with helpers %d (single helper hop %d), helper sites %d, c_j<0: %d, c_j>iota_j: %d, largest c_j/iota_j %.3f" % (N, c, m2, lam, ratio, R.kappa*R.G0, st["trig"], st["a_long_helpers"], st["single"], st["helper_sites"], st["viol_low"], st["viol_up"], worst))
        byr = {}
        for r, cj, io in rows: byr.setdefault(r, []).append((cj, io))
        print("    helper sites by distance to the top site (count, mean c_j, mean iota_j):", {r: (len(v), round(float(np.mean([a for a, b in v])), 4), round(float(np.mean([b for a, b in v])), 4)) for r, v in sorted(byr.items())})

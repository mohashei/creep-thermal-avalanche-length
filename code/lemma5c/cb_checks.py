# cb_checks.py -- counterexample hunts for step5_CB_attempt.md.  Exact enumeration on small rings; counts of cases only.
#  (1) Lemma R_n: redraw the first n_b widths of the sites of B upward, push the well at b by
#        delta_b > (kappa+m2+2c)/m2 * max(sigma_b, X'_b),  sigma_b = total lengthening, X'_b = distance from b to its n_b-th cusp (new landscape).
#      Claim: total displacement of system 1 from n  <=  that of system 2, and hop vectors ordered.
#  (2) gap bound: every node g != n of the basin of a state at rest has E(g) <= U - (2 x_U1 - x_U)^2 / (2 G0).
#  (3) Lemma W': at every trigger of kind (a) with helper hops before the top (any top parabola), helper sites j != top site:
#        0 <= c_j <= iota_j.
import sys
sys.path.insert(0, '/home/claude/work/lemma5c')
import numpy as np
from chain import Ring, Sys, at_rest, explore, initial_state, next_trigger, push_well, relax, size, lowest_escape

def lemma_Rn(R, S1, rng, scale):
    N = R.N
    k = rng.integers(1, 3); B = list(rng.choice(N, size=k, replace=False))
    S2 = S1.copy(); delta = np.zeros(N); zeta = R.kappa + R.m2 + 2*R.c
    for b in B:
        nb = int(rng.integers(1, 4)); sig = 0.0; X = -S1.d[b]
        for l in range(nb):
            s = S1.width(b, l); sp = s + (rng.exponential(0.4) if rng.random() < 0.8 else 0.0)
            S2.set_width(b, l, sp); sig += sp - s
            X += sp if l < nb - 1 else 0.5*sp
        delta[b] = scale * zeta/R.m2 * max(sig, X, 0.0) * (1 + 1e-9)
    S2 = S2.push(delta)
    h1, _ = relax(S1.copy()); h2, _ = relax(S2.copy())
    z1 = size(S1, h1); z2 = size(S2, h2)
    forced = all(h2[b] >= 1 for b in B) if scale >= 1 else True
    return (all(a <= b for a, b in zip(h1, h2)) and z1 <= z2 + 1e-9 and forced), z1 > 1e-9

def run(N, c, m2, lam, ratio, seed, ntrig, rng):
    R = Ring(N, 1.0, c, m2, 1.0, lam, ratio, seed)
    S = initial_state(R); xU1 = 0.5*R.kappa*R.G0*R.Dm
    st = dict(Rn=0, Rn_bad=0, Rn_mov=0, Rn_half_bad=0, gap_nodes=0, gap_bad=0, trig_help=0, short_top=0, hs=0, w_low=0, w_up=0)
    ugap = (2*xU1 - R.xU)**2/(2*R.G0)
    for t in range(ntrig):
        lo, hi = next_trigger(S); Sa = push_well(S, hi); Sb = push_well(S, 0.98*lo)
        # (2)
        for (h, bt, e) in explore(Sb, R.U, stop_at_negative=False)["order"]:
            if any(h):
                st["gap_nodes"] += 1
                if e > R.U - ugap + 1e-9: st["gap_bad"] += 1
        # (1)
        for S1 in (Sa, Sb):
            for rep in range(2):
                ok, mov = lemma_Rn(R, S1, rng, 1.0); st["Rn"] += 1; st["Rn_bad"] += (not ok); st["Rn_mov"] += mov
                ok, mov = lemma_Rn(R, S1, rng, 0.02); st["Rn_half_bad"] += (not ok)
        # (3)
        H, edges, end = lowest_escape(Sa, R.U)
        i0 = next(i for i, (hp, j, nb) in enumerate(edges) if nb >= H - 1e-13)
        hp, e, nb = edges[i0]
        if abs(H - R.U) < 1e-6 and i0 > 0:
            st["trig_help"] += 1
            if Sa.width(e, hp[e]) <= R.Ds: st["short_top"] += 1
            Dh = Sa.D(hp); sites = [j for j in range(N) if hp[j] > 0]
            for j in sites:
                if j == e: continue
                st["hs"] += 1
                cj = 0.5*(1 - R.kappa*R.G0)*Sa.width(j, 0) - Sa.d[j]
                others = set([i for i in sites if i != j] + [e])
                io = R.kappa*sum(R.G[i, j]*Dh[i] for i in range(N) if i != j) + max((R.G[i, j]/R.G0)*(R.xU + 0.5*R.kappa*R.G[i, j]*Dh[j]) for i in others)
                if cj < -1e-7: st["w_low"] += 1
                if cj > io + 1e-7: st["w_up"] += 1
        h, S = relax(Sa)
    return st

if __name__ == "__main__":
    ntrig = int(sys.argv[1]); rng = np.random.default_rng(7); tot = None
    for (N, c, m2, lam, ratio) in ((5, 0.15, 0.05, 0.5, 3.0), (5, 0.5, 0.05, 0.5, 3.0), (6, 2.0, 0.05, 0.5, 3.5), (5, 0.5, 0.2, 1.0, 1.6)):
        st = run(N, c, m2, lam, ratio, 4, ntrig, rng)
        print("N=%d c=%.2f m2=%.2f lam=%.1f U/U1=%.1f :" % (N, c, m2, lam, ratio), st)
        tot = st if tot is None else {k: tot[k] + st[k] for k in st}
    print("TOTAL", tot)

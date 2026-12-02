# pushpull.py -- exact enumeration: "push dominates pull" (Lemma 4.3 of the note).
# State at rest, site k with a long first parabola, no helper (theta_k = 2(d_k+x_U) >= Ds), excess e = width - theta_k.
#   pulled system: first width of k shortened to theta_k (the cusp is brought back to the threshold): k fires, avalanche h_P.
#   pushed system: same landscape, well advanced at site k alone by delta' = c0 e/(m2 G0), c0 = max(1/2, 1-kappa G0): final h_Q.
# Claim: h_Q >= h_P site by site (and so for the total displacement).  Also tried: the smaller push e/(2 m2 G0).
import sys
sys.path.insert(0, '/home/claude/work/lemma5')
from cusp_exact import *
import collections
st = collections.Counter()
for (N, c, m2, lam, ratio, seed) in ((6, 0.5, 0.1, 0.5, 2.0, 11), (6, 2.0, 0.1, 0.5, 3.0, 12), (6, 0.15, 0.1, 0.5, 3.0, 13), (7, 4.0, 0.05, 0.5, 2.5, 14)):
    R = Ring(N, 1.0, c, m2, 1.0, lam, ratio, seed); z = tuple([0]*N); c0 = max(0.5, 1-R.kappa*R.G0)
    S = initial_state(R)
    for t in range(int(sys.argv[1])):
        lo, hi = next_trigger(S); Sm = push_well(S, 0.5*lo)        # a state at rest, half way to its next trigger
        for k in range(N):
            if Sm.width(k, 0) <= R.Ds: continue
            rs = explore(Sm, R.U, sealed=(k,), stop_at_negative=False)
            th = 2*max(Sm.pos(hh)[k] + np.sqrt(max(2*R.G0*(R.U-e), 0)) for (hh, bt, e) in rs["order"])
            if th < R.Ds or abs(th - 2*(Sm.d[k]+R.xU)) > 1e-9: continue
            e = Sm.width(k, 0) - th
            P = Sm.copy(); P.set_width(k, 0, th*(1-1e-11)); hP, _ = relax(P)
            for name, dl in (("push c0*e/(m2 G0)", c0*e/(m2*R.G0)), ("push e/(2 m2 G0)", 0.5*e/(m2*R.G0)*(1+1e-9))):
                Q = Sm.copy(); Q.d = Q.d + m2*dl*R.G[:, k]; hQ, _ = relax(Q)
                ok = (np.array(hQ) >= np.array(hP)).all()
                st[("kappa*G0=%.2f" % (R.kappa*R.G0), name, "dominates" if ok else "FAILS")] += 1
        Sa = push_well(S, hi); h, S = relax(Sa)
for key in sorted(st): print(key, st[key])

# q2_seal.py -- checks for the sealing lemma and the height-tail theorem of Section Q2 (random field, grid units).
# Ring of N sites, heights 0..HB (the "system" is the box system with caps HB; the theorem covers capped systems).
# Cell energies X_i(k) independent N(mu, sE^2).  Elastic (cE/2)(d_i-d_j)^2.
# usage: python3 -I q2_seal.py N HB Gam cE mu sE nland seed
import sys, math, random
sys.path.insert(0, '/home/claude/work/hard')
from grid import *
import numpy as np

def Phibar(x): return 0.5 * math.erfc(x / math.sqrt(2.0))

def main():
    N = int(sys.argv[1]); HB = int(sys.argv[2]); Gam = float(sys.argv[3]); cE = float(sys.argv[4]); mu = float(sys.argv[5]); sE = float(sys.argv[6])
    nland = int(sys.argv[7]); seed = int(sys.argv[8])
    rng = np.random.default_rng(seed); bonds = ring_bonds(N); chalf = cE / 2.0
    h = 1; A = 2; r = 1                     # slab of one cell, cone slope a = A*h = 2 steps per site, cone radius 1
    a = A * h
    cone = {0: h, 1: h + a, N - 1: h + a}   # caps of S' (site 0 and its two neighbours); sites 2..N-2 keep the cap HB
    capsS = [HB] * N
    capsS1 = [cone.get(i, HB) for i in range(N)]
    capsSi = [HB] * N; capsSi[0] = h        # S + (cap_0 = h)
    n_RS = 0; n_RS1 = 0; n_RSi = 0; n_prem = 0; n_viol = 0; n_blockthr = 0
    reach_hist = [0] * (HB + 2); nA = [0] * (HB + 2); touch = 0
    n_mp = 0; n_mp_bad = 0
    for L in range(nland):
        X = rng.normal(mu, sE, size=(N, HB + 1))       # cells 0..HB (cell HB is the cell just above the cap of the box; unused in S)
        # quick necessary condition for rest in any of the domains: no single first step downhill
        if np.any(X[:, 0] + cE < 0): continue
        sysS = Sys([list(X[i, :HB]) for i in range(N)], bonds, chalf)
        b1 = basin(sysS, Gam, capsS1); r1 = all(e >= 0 for e in b1.values())
        if not r1: continue          # R^S subset of R^{S+cap0} subset of R^{S'}: nothing to count
        n_RS1 += 1
        bi = basin(sysS, Gam, capsSi); ri = all(e >= 0 for e in bi.values()); n_RSi += ri
        bS = basin(sysS, Gam, capsS); rS = all(e >= 0 for e in bS.values()); n_RS += rS
        if rS:
            rch = max(d[0] for d in bS); reach_hist[rch] += 1
            if max(max(d) for d in bS) >= HB: touch += 1
            # maximum principle for the front rho_i = max of d_i over the basin (Lemma Q4.2)
            rho = [max(d[i] for d in bS) for i in range(N)]
            for i in range(N):
                if rho[i] >= 1:
                    n_mp += 1
                    if rho[i] > 0.5 * (rho[(i - 1) % N] + rho[(i + 1) % N]) + 0.5 + (Gam - X[i, rho[i] - 1]) / (2 * cE) + 1e-9: n_mp_bad += 1
        # events A_k of the chain (rest in the domain d_0<=k, and that domain's basin reaches d_0=k), k=1..3
        for k in (1, 2, 3):
            ck = [HB] * N; ck[0] = k
            bk = bi if k == 1 else basin(sysS, Gam, ck)
            if all(e >= 0 for e in bk.values()) and max(d[0] for d in bk) >= k: nA[k] += 1
        # sealing lemma: on R^{S'}, if every lowered site j has X_j(cap'_j) + cE + cE(2cap'_j - sup d_{j-1} - sup d_{j+1}) > Gam, then R^S
        sup = [max(d[i] for d in b1) for i in range(N)]
        ok = True
        for j in cone:
            cj = capsS1[j]
            if X[j, cj] + cE + cE * (2 * cj - sup[(j - 1) % N] - sup[(j + 1) % N]) <= Gam: ok = False
        if ok:
            n_prem += 1
            if not rS: n_viol += 1
        # the same with the deterministic thresholds of the theorem (valid when the outer reach is at most h + a(r+1))
        Mout = max(sup[2 % N], sup[(N - 2) % N])
        thr_ok = (X[0, h] + cE - 2 * cE * a > Gam) and (X[1, h + a] + cE > Gam) and (X[N - 1, h + a] + cE > Gam)
        if thr_ok and Mout <= h + a * (r + 1):
            n_blockthr += 1
            if not rS: n_viol += 1
    print("N=%d box=%d Gam=%g cE=%g mu=%g sE=%g landscapes=%d seed=%d" % (N, HB, Gam, cE, mu, sE, nland, seed))
    print("rest in S' (cone caps): %d ; rest in S+(cap_0=h): %d ; rest in S: %d ; basin of S touches the box top: %d" % (n_RS1, n_RSi, n_RS, touch))
    print("sealing lemma: premises held %d times (+%d with the fixed thresholds); violations: %d" % (n_prem, n_blockthr, n_viol))
    print("maximum principle for the front: %d site checks, violations %d" % (n_mp, n_mp_bad))
    W1 = Gam / sE; p1 = 2 * (1 - Phibar(W1 / 2)) - 1
    print("chain: P0(A_1), P0(A_2), P0(A_3) counts:", nA[1], nA[2], nA[3], " ratios %.4f %.4f  against p_1 = %.4f" % (nA[2] / max(nA[1], 1), nA[3] / max(nA[2], 1), p1))
    alpha = (Gam - cE - mu) / sE; beta = cE / sE
    pref = Phibar(alpha + 2 * beta * a) * Phibar(alpha) ** (2 * r)
    lhs = 8 * p1 ** (A * (r + 1))
    print("theorem: alpha=%.3f, p_1=%.4f, condition 8 p_1^{A(r+1)} = %.5f <= Phibar(alpha+2 beta a) Phibar(alpha)^{2r} = %.5f : %s" % (alpha, p1, lhs, pref, lhs <= pref))
    tot = sum(reach_hist)
    for k in range(1, 7):
        tail = sum(reach_hist[k:]) / max(tot, 1)
        print("   P(reach_0 >= %d | rest) = %.5f   bound 2 p_1^(k-1)/pref = %.4f   intermediate bound p_1^(k-1) P0(R^S')/P0(R^S) = %.5f" % (k, tail, 2 * p1 ** (k - 1) / pref, p1 ** (k - 1) * n_RS1 / max(n_RS, 1)))

main()

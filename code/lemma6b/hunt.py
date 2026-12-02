#!/usr/bin/env python3
"""
Counterexample hunt for the deterministic statements of step6_aftershock_attempt.md.

NOT a simulation of the physics and NOT evidence for any statistical statement.
Every test is a deterministic implication evaluated on small random landscapes
(rings of 2 to 6 sites, random couplings, jump lengths, thresholds). A violation
would be a counterexample.  The engine is written independently of the scripts in
/home/claude/work/lemma6.

T1  Lemma 2.2 of part 2, deterministic part, BOTH directions (Section 1 of the note):
    (late -> early) if e triggers at w_s and the calm stretch C^- of length x/m2 holds,
        then in the landscape with theta_e lowered by x, e triggers at w_s - x/m2;
    (early -> late) if e triggers at w' and the calm stretch C^+ holds (e held),
        then in the landscape with theta_e raised by x, e triggers at w' + x/m2.
T2  Twin identities for an arbitrary threshold e and w' < w (Section 1.2):
        A + D = A^- + C site by site, all four >= 0,
        R_cut - R_pre = S - S^-            (exact; sharper than Lemma 2.1 of part 2),
        R_cut = |ki(w)| - |fr(w) v ki(w')| ,  R_pre = |fr(w) ^ ki(w')| - |fr(w')|,
        S R_cut   <= 3/2 [S^2 - S^-2]_+ + S^- R_pre,
        S^- R_pre <= 3/2 [S^-2 - S^2]_+ + S R_cut.
T3  Two-kick commutation (Section 4): from the true state, for two occupied thresholds
    e1, e2 at different sites: R12 = relax(R1 with e2 kicked) = relax(R2 with e1 kicked),
    R12 >= max(R1,R2), min(R1,R2) >= u, and K_{2|1} - K_2 = K_{1|2} - K_1 = Syn - Red.
T4  Thread sandwich (Section 4.3): for an avalanche A (trigger e0 at w_s), x = 2 delta,
    w' = w_s - x/m2.  For every threshold e toppled in A, e != e0, let F_s, F' be the
    force on e in the copy (e0 kicked, e frozen) at w_s and at w' (-inf if not reached),
    K^(e) the part of A that does not happen when e is frozen.  Then
        (i)  F' < theta_e  ==>  R_cut >= K^(e);
        (ii) R_cut == sum of jump lengths of the thresholds of A with F' < theta_e
             (the trigger counted if its site is not past it in ki0(w')).
             This tests items 1 and 2 of Lemma 5.4 together, as an equality.
T6  Root cause of a cut (Lemma 5.5): for an avalanche with a calm seed and a non-empty
    set of lost thresholds, hold all lost thresholds (seed kicked) at w_s.  Then some
    lost threshold is occupied and over threshold there, and EVERY such threshold
    either had its site or a neighbour moved by the true copy inside the window
    ("foreign"), or is over threshold by less than 2 delta ("weak").  Counters:
    T6_weak = cut avalanches with a weak root cause, T6_foreign = those with foreign
    root causes only.
T5  Search (not a test): avalanches with the calm stretch C^-, with R_cut > S^-, in
    which, after the early launch A^-, NO site of supp(A^-) or its neighbours is within
    2 delta of its threshold.  Each one is a counterexample to the verbal description
    of the second half of (B) in part 2 ("the bulk follows from a site that this small
    launch leaves within 2 delta of threshold").  One instance is printed in full.

Run:  python3 -I hunt.py <seed> <ntrial>
"""
import sys
import numpy as np

INF = float("inf")
TOL = 1e-9


class Land:
    def __init__(self, rng, N, K=70):
        self.N, self.K = N, K
        self.c = float(rng.uniform(0.1, 0.7))
        self.m2 = float(rng.uniform(0.08, 0.4))
        z = rng.uniform(0.5, 1.5, size=(N, K))
        self.pos = np.concatenate([np.zeros((N, 1)), np.cumsum(z, axis=1)[:, :-1]], axis=1)
        self.jump = z
        self.th = rng.uniform(0.1, 1.7, size=(N, K))
        self.th[:, K - 1] = INF
        if N >= 3:
            self.nb = [((i - 1) % N, (i + 1) % N) for i in range(N)]
        elif N == 2:
            self.nb = [(1,), (0,)]
        else:
            self.nb = [()]

    def u(self, n):
        return self.pos[np.arange(self.N), n]

    def force(self, n, w, i):
        p = self.u(n)
        return self.c * sum(p[j] - p[i] for j in self.nb[i]) + self.m2 * (w - p[i])

    def relax(self, th, w, n0=None):
        n = np.zeros(self.N, dtype=int) if n0 is None else n0.copy()
        moved = True
        while moved:
            moved = False
            for i in range(self.N):
                while self.force(n, w, i) >= th[i, n[i]]:
                    n[i] += 1
                    moved = True
        return n

    def events(self, th, wmax, wmin=-1e9):
        """list of (w_s, site, well, n_before, n_after) for avalanches of landscape th"""
        n = self.relax(th, wmin)
        out = []
        while True:
            best, bi = INF, -1
            for i in range(self.N):
                wi = (th[i, n[i]] - self.force(n, 0.0, i)) / self.m2
                if wi < best:
                    best, bi = wi, i
            if best > wmax:
                return out
            before = n.copy()
            n = n.copy()
            n[bi] += 1
            n = self.relax(th, best, n)
            out.append((best, bi, int(before[bi]), before, n.copy()))
            if len(out) > 4000:
                raise RuntimeError("too many events")


def setthr(th, e, val):
    t = th.copy()
    t[e] = val
    return t


def tot(L, n):
    return float(L.u(n).sum())


def main(seed, ntrial):
    rng = np.random.default_rng(seed)
    cnt = dict(T1_late2early=0, T1_early2late=0, T2=0, T3=0, T4_i=0, T4_ii=0, T5_calm=0, T5_found=0,
               T6=0, T6_foreign=0, T6_weak=0)
    bad = []
    example = None
    for trial in range(ntrial):
        N = int(rng.integers(2, 7))
        L = Land(rng, N)
        m2 = L.m2
        delta = float(rng.uniform(0.01, 0.12))
        wmax = 12.0
        try:
            ev = L.events(L.th, wmax)
        except RuntimeError:
            continue
        if len(ev) < 8:
            continue
        if max(e[4].max() for e in ev) > L.K - 8:
            continue
        idx = int(rng.integers(3, len(ev) - 2))
        ws, t, k, nstar, nss = ev[idx]
        e = (t, k)
        th_fr = setthr(L.th, e, INF)
        th_ki = setthr(L.th, e, -INF)
        x = float(rng.uniform(0.02, 0.3))

        # ---------- T1 late -> early
        wp = ws - x / m2
        fr_p = L.relax(th_fr, wp)
        fr_s = L.relax(th_fr, ws - 1e-12)
        calm_minus = fr_p[t] == k and all(fr_p[j] == fr_s[j] for j in L.nb[t])
        if calm_minus:
            cnt["T1_late2early"] += 1
            th_low = setthr(L.th, e, L.th[e] - x)
            ev2 = L.events(th_low, wp + 1e-6, wmin=wp - 5.0)
            ok = any(abs(q[0] - wp) < 1e-7 and q[1] == t and q[2] == k for q in ev2)
            if not ok:
                bad.append(("T1 late->early", seed, trial))
        # ---------- T1 early -> late
        wl = ws + x / m2
        fr_l = L.relax(th_fr, wl)
        fr_0 = L.relax(th_fr, ws)
        calm_plus = all(fr_l[j] == fr_0[j] for j in L.nb[t])
        if calm_plus and fr_l.max() < L.K - 8:
            cnt["T1_early2late"] += 1
            th_up = setthr(L.th, e, L.th[e] + x)
            ev2 = L.events(th_up, wl + 1e-6, wmin=wl - 5.0)
            ok = any(abs(q[0] - wl) < 1e-7 and q[1] == t and q[2] == k for q in ev2)
            if not ok:
                bad.append(("T1 early->late", seed, trial))

        # ---------- T2 twin identities, arbitrary threshold and stretch
        t2 = int(rng.integers(0, N))
        w2 = float(rng.uniform(2.0, wmax - 1.0))
        n_true = L.relax(L.th, w2)
        k2 = int(n_true[t2] + rng.integers(-1, 2))
        if 0 <= k2 < L.K - 8:
            e2 = (t2, k2)
            thf, thk = setthr(L.th, e2, INF), setthr(L.th, e2, -INF)
            w2p = w2 - float(rng.uniform(0.02, 0.6)) / m2
            ufp, ufs = L.u(L.relax(thf, w2p)), L.u(L.relax(thf, w2))
            ukp, uks = L.u(L.relax(thk, w2p)), L.u(L.relax(thk, w2))
            A, Am, C, D = uks - ufs, ukp - ufp, uks - ukp, ufs - ufp
            cnt["T2"] += 1
            S, Sm = A.sum(), Am.sum()
            Rc, Rp = np.minimum(A, C).sum(), np.minimum(Am, D).sum()
            ok = (min(A.min(), Am.min(), C.min(), D.min()) > -TOL
                  and np.abs(A + D - Am - C).max() < TOL
                  and abs((Rc - Rp) - (S - Sm)) < 1e-8
                  and abs(Rc - (uks.sum() - np.maximum(ufs, ukp).sum())) < 1e-8
                  and abs(Rp - (np.minimum(ufs, ukp).sum() - ufp.sum())) < 1e-8
                  and S * Rc <= 1.5 * max(S * S - Sm * Sm, 0.0) + Sm * Rp + 1e-7
                  and Sm * Rp <= 1.5 * max(Sm * Sm - S * S, 0.0) + S * Rc + 1e-7)
            if not ok:
                bad.append(("T2", seed, trial))

        # ---------- T3 two-kick commutation from the true state at a random w
        if N >= 2:
            w3 = float(rng.uniform(2.0, wmax - 1.0))
            n0 = L.relax(L.th, w3)
            s1, s2 = rng.choice(N, size=2, replace=False)
            e1, e2 = (int(s1), int(n0[s1])), (int(s2), int(n0[s2]))
            th1, th2 = setthr(L.th, e1, -INF), setthr(L.th, e2, -INF)
            th12 = setthr(th1, e2, -INF)
            R1, R2, R12 = L.relax(th1, w3, n0), L.relax(th2, w3, n0), L.relax(th12, w3, n0)
            R12a, R12b = L.relax(th12, w3, R1), L.relax(th12, w3, R2)
            u0, u1, u2, u12 = L.u(n0), L.u(R1), L.u(R2), L.u(R12)
            syn = u12 - np.maximum(u1, u2)
            red = np.minimum(u1, u2) - u0
            cnt["T3"] += 1
            ok = (np.array_equal(R12, R12a) and np.array_equal(R12, R12b)
                  and syn.min() > -TOL and red.min() > -TOL
                  and abs((u12 - u1).sum() - (u2 - u0).sum() - (syn.sum() - red.sum())) < 1e-8
                  and abs((u12 - u2).sum() - (u1 - u0).sum() - (syn.sum() - red.sum())) < 1e-8)
            if not ok:
                bad.append(("T3", seed, trial))

        # ---------- T4 thread sandwich, and T5 search, stretch x = 2 delta
        xx = 2 * delta
        wp = ws - xx / m2
        ki_p = L.relax(th_ki, wp)
        fr_p = L.relax(th_fr, wp)
        u_star, u_ss, u_kip, u_frp = L.u(nstar), L.u(nss), L.u(ki_p), L.u(fr_p)
        A = u_ss - u_star
        C = u_ss - u_kip
        Am = u_kip - u_frp
        Rcut = float(np.minimum(A, C).sum())
        S, Sm = float(A.sum()), float(Am.sum())
        upper = 0.0
        if ki_p[t] <= k:
            upper += L.jump[t, k]
        for i in range(N):
            for kk in range(int(nstar[i]), int(nss[i])):
                ee = (i, kk)
                if ee == e:
                    continue
                th_x = setthr(th_ki, ee, INF)
                n_s = L.relax(th_x, ws)
                n_p = L.relax(th_x, wp)
                Ke = tot(L, nss) - tot(L, n_s)
                Fp = L.force(n_p, wp, i) if n_p[i] == kk else -INF
                lost = Fp < L.th[ee]
                if lost:
                    cnt["T4_i"] += 1
                    if Rcut < Ke - 1e-8:
                        bad.append(("T4 (i)", seed, trial))
                    upper += L.jump[i, kk]
        cnt["T4_ii"] += 1
        if abs(Rcut - upper) > 1e-8:
            bad.append(("T4 (ii)", seed, trial))

        fr_s = L.relax(th_fr, ws - 1e-12)
        calm = fr_p[t] == k and all(fr_p[j] == fr_s[j] for j in L.nb[t])
        # ---------- T6 root cause of a cut (Lemma 5.5), calm seed only
        if calm:
            lost = [(i, kk) for i in range(N)
                    for kk in range(max(int(nstar[i]), int(ki_p[i])), int(nss[i])) if (i, kk) != e]
            if lost:
                cnt["T6"] += 1
                th_L = th_ki.copy()
                for ee in lost:
                    th_L[ee] = INF
                n_L = L.relax(th_L, ws)
                nactive, any_foreign, any_weak = 0, False, False
                for (i, kk) in lost:
                    if n_L[i] != kk:
                        continue
                    f = L.force(n_L, ws, i)
                    if f < L.th[i, kk]:
                        continue
                    nactive += 1
                    # (F): the true copy moved site i or a neighbour inside the window
                    foreign = fr_p[i] != nstar[i] or any(fr_p[j] != nstar[j] for j in L.nb[i])
                    # (W): over threshold by less than the stretch
                    weak = f - L.th[i, kk] < xx + 1e-9
                    any_foreign |= foreign
                    any_weak |= weak
                    if not (foreign or weak):
                        bad.append(("T6 (neither F nor W)", seed, trial))
                if nactive == 0:
                    bad.append(("T6 (no active lost threshold)", seed, trial))
                if any_weak:
                    cnt["T6_weak"] += 1
                if any_foreign and not any_weak:
                    cnt["T6_foreign"] += 1
        if calm:
            cnt["T5_calm"] += 1
            if Rcut > Sm + 1e-9 and Sm > 0:
                # after the early launch: distances to threshold on supp(A^-) and neighbours
                supp = [i for i in range(N) if Am[i] > 0]
                zone = set(supp)
                for i in supp:
                    zone.update(L.nb[i])
                dist = {i: L.th[i, ki_p[i]] - L.force(ki_p, wp, i) for i in zone}
                if min(dist.values()) > xx + 1e-9:
                    cnt["T5_found"] += 1
                    if example is None:
                        example = dict(seed=seed, trial=trial, N=N, c=L.c, m2=m2, delta=delta,
                                       ws=ws, trigger=e, S=S, S_minus=Sm, R_cut=Rcut,
                                       A=A.round(3).tolist(), A_minus=Am.round(3).tolist(),
                                       C=C.round(3).tolist(),
                                       min_dist_after_early_launch=min(dist.values()),
                                       two_delta=xx)
    return cnt, bad, example


if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    ntrial = int(sys.argv[2]) if len(sys.argv) > 2 else 2000
    cnt, bad, example = main(seed, ntrial)
    print("seed", seed, "trials", ntrial)
    for key, v in cnt.items():
        print(f"  {key:16s} {v}")
    print("  violations:", len(bad))
    for b in bad[:10]:
        print("   ", b)
    if example:
        print("  T5 example:")
        for key, v in example.items():
            print(f"     {key}: {v}")

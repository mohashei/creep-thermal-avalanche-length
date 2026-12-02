#!/usr/bin/env python3
"""
Counterexample hunt for the deterministic statements of step6_lower_bound_part2.md.
Not a simulation: each test is a deterministic implication evaluated on small random
landscapes; a violation would be a counterexample.

T1  twin algebra (Section 2):  A + D = A^- + C, and the inequalities between
    R_cut, R_pre, S, S^- used in the duality theorem.
T2  twin transfer: in the landscape with theta_e lowered by x, e triggers at
    w' = w_s - x/m2, launches A^-, and the copy then moves by C up to w_s.
T3  soft-quiet lemma with a weak all-to-all coupling: if the kicks received by the
    held trigger in [w_s-2a, w_s+2a] total eps*delta < delta, the trigger is pivotal
    for |w - w_s| < (1-eps) a, for all other jitters in [-1,1].
T4  nesting: if t is toppled by the kick avalanche of t'', the kick avalanche of t
    is contained in it, site by site.
T5  pivotality with an asymmetric jitter range [-Gm, Gp] (used for Arrhenius jitter
    after the outliers are absorbed): on the quiet event for the window
    [w_s - a(Gp+Gm), w_s + a(Gp+Gm)], the step in g_e is at (w_s - w)/a for
    w in (w_s - a Gp, w_s + a Gm), and S_kick >= sum [A - C - B]_+ with C taken
    at w - a Gm and B at w + a Gp.
"""
import sys
import numpy as np

INF = float("inf")


class Land:
    def __init__(self, rng, N=5, K=60, c=0.35, m2=0.25, cg=0.0):
        self.N, self.K, self.c, self.m2, self.cg = N, K, c, m2, cg
        z = rng.uniform(0.5, 1.5, size=(N, K))
        self.u = np.concatenate([np.zeros((N, 1)), np.cumsum(z, axis=1)[:, :-1]], axis=1)
        self.theta = rng.uniform(0.2, 1.6, size=(N, K))
        self.theta[:, K - 1] = INF
        if N > 2:
            self.nb = [((i - 1) % N, (i + 1) % N) for i in range(N)]
        elif N == 2:
            self.nb = [(1,), (0,)]
        else:
            self.nb = [()]

    def pos(self, n):
        return np.array([self.u[i, n[i]] for i in range(self.N)])

    def force0(self, n, i):
        """force at w = 0"""
        p = self.pos(n)
        ui = p[i]
        s = sum(p[j] - ui for j in self.nb[i])
        return self.c * s + self.cg * (p.mean() - ui) - self.m2 * ui

    def force(self, n, w, i):
        return self.force0(n, i) + self.m2 * w

    def relax(self, thr, w, n0=None):
        n = np.zeros(self.N, dtype=int) if n0 is None else n0.copy()
        changed = True
        while changed:
            changed = False
            for i in range(self.N):
                while self.force(n, w, i) >= thr[i, n[i]]:
                    n[i] += 1
                    changed = True
        return n

    def events(self, thr, wmax):
        n = self.relax(thr, -1e9)
        ev = []
        while True:
            best, bi = INF, -1
            for i in range(self.N):
                wi = (thr[i, n[i]] - self.force0(n, i)) / self.m2
                if wi < best:
                    best, bi = wi, i
            if best > wmax:
                break
            nb = n.copy()
            n = n.copy()
            n[bi] += 1
            n = self.relax(thr, best, n)
            ev.append((best, bi, int(nb[bi]), nb, n.copy()))
            if len(ev) > 5000:
                raise RuntimeError("too many events")
        return ev


def with_thr(theta, tau, val):
    t = theta.copy()
    t[tau] = val
    return t


def main(seed, ntrial):
    rng = np.random.default_rng(seed)
    cnt = dict(twin=0, transfer=0, soft=0, soft_eps_pos=0, nest=0, asym=0)
    bad = []
    tol = 1e-9
    for trial in range(ntrial):
        N = int(rng.integers(2, 7))
        weak = rng.random() < 0.4
        L = Land(rng, N=N, K=60, c=float(rng.uniform(0.1, 0.6)), m2=float(rng.uniform(0.1, 0.4)),
                 cg=float(rng.uniform(0.002, 0.03)) if weak else 0.0)
        delta = float(rng.uniform(0.01, 0.12))
        a = delta / L.m2
        wmax = 14.0
        ev = L.events(L.theta, wmax)
        if len(ev) < 6:
            continue
        idx = int(rng.integers(3, len(ev) - 1))
        ws, t, k, nstar, nss = ev[idx]
        tau = (t, k)
        thF, thK = with_thr(L.theta, tau, INF), with_thr(L.theta, tau, -INF)
        # ---------------- T1, T2: twins (finite range only)
        if not weak:
            x = float(rng.uniform(0.0, 3.0 * delta))
            wp = ws - x / L.m2
            nFp, nFs = L.relax(thF, wp), L.relax(thF, ws)
            calm = (nFp[t] == k) and all(nFp[j] == nFs[j] for j in L.nb[t])
            if calm:
                nKp, nKs = L.relax(thK, wp), L.relax(thK, ws)
                Am = L.pos(nKp) - L.pos(nFp)
                A = L.pos(nKs) - L.pos(nFs)
                C = L.pos(nKs) - L.pos(nKp)
                D = L.pos(nFs) - L.pos(nFp)
                S, Sm = A.sum(), Am.sum()
                Rc, Rp = np.minimum(A, C).sum(), np.minimum(Am, D).sum()
                cnt["twin"] += 1
                ok = (np.abs(A + D - Am - C).max() < tol and C.min() > -tol and D.min() > -tol
                      and Rc <= max(S - Sm, 0) + 2 * Rp + tol
                      and Rp <= max(Sm - S, 0) + 2 * Rc + tol
                      and max(S - Sm, 0) <= Rc + tol and max(Sm - S, 0) <= Rp + tol
                      and S * Rc <= 2 * max(S * S - Sm * Sm, 0) + 2 * Sm * Rp + tol
                      and Sm * Rp <= 2 * max(Sm * Sm - S * S, 0) + 2 * S * Rc + tol)
                if not ok:
                    bad.append(("twin", seed, trial))
                # transfer: landscape with theta_e lowered by x
                if x > 1e-6:
                    thL = with_thr(L.theta, tau, L.theta[tau] - x)
                    evL = L.events(thL, ws + 1e-9)
                    hit = [e for e in evL if e[1] == t and e[2] == k]
                    cnt["transfer"] += 1
                    if len(hit) != 1 or abs(hit[0][0] - wp) > 1e-7:
                        bad.append(("transfer_time", seed, trial))
                    else:
                        _, _, _, nb_, na_ = hit[0]
                        if (np.abs(L.pos(na_) - L.pos(nb_) - Am).max() > tol
                                or np.abs(L.pos(L.relax(thL, ws)) - L.pos(na_) - C).max() > tol):
                            bad.append(("transfer_aval", seed, trial))
        # ---------------- T3: soft quiet (any coupling)
        nFm, nFp2 = L.relax(thF, ws - 2 * a), L.relax(thF, ws + 2 * a)
        if nFm[t] == k:
            jumps = (L.force(nFp2, ws + 2 * a, t) - L.force(nFm, ws - 2 * a, t)) - L.m2 * 4 * a
            eps = jumps / delta
            if eps < 0.95:
                g = rng.choice([-1.0, 1.0], size=L.theta.shape) if rng.random() < 0.5 else rng.uniform(-1, 1, size=L.theta.shape)
                thr_g = L.theta - delta * g
                thF_g, thK_g = with_thr(thr_g, tau, INF), with_thr(thr_g, tau, -INF)
                for _ in range(3):
                    w = ws + (1 - max(eps, 0.0)) * a * float(rng.uniform(-0.999, 0.999))
                    nFg = L.relax(thF_g, w)
                    Fg = L.force(nFg, w, t) if nFg[t] == k else -INF
                    cnt["soft"] += 1
                    if eps > 1e-9:
                        cnt["soft_eps_pos"] += 1
                    pivot = (L.theta[tau] - delta <= Fg + 1e-10) and (Fg < L.theta[tau] + delta + 1e-10)
                    nplus = L.relax(with_thr(thr_g, tau, L.theta[tau] - delta), w)
                    nminus = L.relax(with_thr(thr_g, tau, L.theta[tau] + delta), w)
                    nKg = L.relax(thK_g, w)
                    if not pivot or not np.array_equal(nplus, nKg) or not np.array_equal(nminus, nFg):
                        bad.append(("soft", seed, trial))
        # ---------------- T5: asymmetric range (finite range only)
        if not weak:
            Gp, Gm = float(rng.uniform(1.0, 3.0)), float(rng.uniform(0.5, 2.0))
            Gb = Gp + Gm
            if a * Gb < 1.2:
                nA, nB = L.relax(thF, ws - a * Gb), L.relax(thF, ws + a * Gb)
                if nA[t] == k and all(nA[j] == nB[j] for j in L.nb[t]):
                    g = rng.uniform(-Gm, Gp, size=L.theta.shape)
                    thr_g = L.theta - delta * g
                    thF_g, thK_g = with_thr(thr_g, tau, INF), with_thr(thr_g, tau, -INF)
                    A = L.pos(nss) - L.pos(nstar)
                    for _ in range(3):
                        w = float(rng.uniform(ws - a * Gp, ws + a * Gm))
                        ge = float(rng.uniform(-Gm, Gp))
                        yc = (ws - w) / a
                        if abs(ge - yc) < 1e-6:
                            continue
                        ntrue = L.relax(with_thr(thr_g, tau, L.theta[tau] - delta * ge), w)
                        nFg, nKg = L.relax(thF_g, w), L.relax(thK_g, w)
                        pred = nKg if ge >= yc else nFg
                        C = L.pos(nss) - L.pos(L.relax(thK, w - a * Gm))
                        B = L.pos(L.relax(thF, w + a * Gp)) - L.pos(nstar)
                        Sk = (L.pos(nKg) - L.pos(nFg)).sum()
                        cnt["asym"] += 1
                        if (not np.array_equal(pred, ntrue)) or Sk < np.maximum(A - C - B, 0).sum() - tol:
                            bad.append(("asym", seed, trial))
        # ---------------- T4: nesting
        w = float(rng.uniform(3.0, wmax - 3.0))
        n0 = L.relax(L.theta, w)
        i2 = int(rng.integers(0, N))
        nK2 = L.relax(with_thr(L.theta, (i2, int(n0[i2])), -INF), w)
        for i1 in range(N):
            if i1 != i2 and nK2[i1] > n0[i1]:
                nK1 = L.relax(with_thr(L.theta, (i1, int(n0[i1])), -INF), w)
                cnt["nest"] += 1
                if not np.all(nK1 <= nK2):
                    bad.append(("nest", seed, trial))
    return cnt, bad


if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    ntrial = int(sys.argv[2]) if len(sys.argv) > 2 else 300
    cnt, bad = main(seed, ntrial)
    print("tests run:", cnt)
    print("violations:", len(bad))
    from collections import Counter
    print(Counter(b[0] for b in bad))

#!/usr/bin/env python3
"""
Counterexample hunt for the deterministic lemmas of step6_lower_bound.md.

This is NOT a simulation of the physics and gives no evidence about any
statistical claim.  Every test below is a deterministic implication
("if the landscape and the jitters satisfy H, then C").  The script draws
small random landscapes and random jitters, evaluates H and C exactly
(floating point, generic landscapes) and reports any case with H true and
C false.

Model: ring of N sites, wells k = 0..K-1 at positions u[i,k] (increasing in k),
force f_i = c * sum_{j~i}(u_j - u_i) + m2 * (w - u_i),
site i in well k topples when f_i >= theta[i,k] - delta * g[i,k].
State at w = least blocked configuration above the all-zero configuration.
"""
import sys
import numpy as np

INF = float("inf")


class Land:
    def __init__(self, rng, N=5, K=60, c=0.35, m2=0.25):
        self.N, self.K, self.c, self.m2 = N, K, c, m2
        z = rng.uniform(0.5, 1.5, size=(N, K))
        self.u = np.concatenate([np.zeros((N, 1)), np.cumsum(z, axis=1)[:, :-1]], axis=1)
        self.theta = rng.uniform(0.2, 1.6, size=(N, K))
        self.theta[:, K - 1] = INF  # last well never left
        self.nb = [((i - 1) % N, (i + 1) % N) for i in range(N)] if N > 2 else (
            [((i + 1) % N,) for i in range(N)] if N == 2 else [()])

    def force(self, n, w, i):
        ui = self.u[i, n[i]]
        s = 0.0
        for j in self.nb[i]:
            s += self.u[j, n[j]] - ui
        return self.c * s + self.m2 * (w - ui)

    def relax(self, thr, w, n0=None):
        """least blocked configuration >= n0 for thresholds thr at well position w"""
        n = np.zeros(self.N, dtype=int) if n0 is None else n0.copy()
        changed = True
        while changed:
            changed = False
            for i in range(self.N):
                while self.force(n, w, i) >= thr[i, n[i]]:
                    n[i] += 1
                    changed = True
        return n

    def pos(self, n):
        return np.array([self.u[i, n[i]] for i in range(self.N)])

    def events(self, thr, wmax):
        """quasi-static history: list of (w_s, trigger site, well, n_before, n_after)"""
        n = self.relax(thr, -1e9)
        ev = []
        w = -1e9
        while True:
            best, bi = INF, -1
            for i in range(self.N):
                ui = self.u[i, n[i]]
                s = sum(self.u[j, n[j]] - ui for j in self.nb[i])
                wi = ui + (thr[i, n[i]] - self.c * s) / self.m2
                if wi < best:
                    best, bi = wi, i
            if best > wmax:
                break
            w = best
            nb = n.copy()
            n = n.copy()
            n[bi] += 1          # the trigger topples (guards against rounding)
            n = self.relax(thr, w, n)
            ev.append((w, bi, int(nb[bi]), nb, n.copy()))
            if len(ev) > 5000:
                raise RuntimeError("too many events")
        return ev


def with_thr(theta, tau, val):
    t = theta.copy()
    t[tau] = val
    return t


def main(seed, ntrial):
    rng = np.random.default_rng(seed)
    cnt = dict(sandwich=0, step=0, timing_amended=0, timing_claim_tests=0,
               timing_claim_fail=0, worst=0, trunc_up=0, trunc_dn=0, first_launch=0,
               quiet_cases=0)
    bad = []
    for trial in range(ntrial):
        N = int(rng.integers(1, 7))
        L = Land(rng, N=N, K=60, c=float(rng.uniform(0.1, 0.6)), m2=float(rng.uniform(0.1, 0.4)))
        delta = float(rng.uniform(0.01, 0.12))
        a = delta / L.m2
        wmax = 14.0
        ev = L.events(L.theta, wmax)
        if len(ev) < 6:
            continue
        # ---------- T1 sandwich, bounded jitter
        g = rng.choice([-1.0, 1.0], size=L.theta.shape) if rng.random() < 0.5 else rng.uniform(-1, 1, size=L.theta.shape)
        thr_g = L.theta - delta * g
        for _ in range(4):
            w = float(rng.uniform(2.0, wmax - 2.0))
            ng = L.relax(thr_g, w)
            lo = L.relax(L.theta, w - a)
            hi = L.relax(L.theta, w + a)
            cnt["sandwich"] += 1
            if not (np.all(lo <= ng) and np.all(ng <= hi)):
                bad.append(("sandwich", seed, trial))
        # ---------- pick an avalanche of the unjittered copy
        idx = int(rng.integers(3, len(ev) - 1))
        ws, t, k, nstar, nss = ev[idx]
        tau = (t, k)
        thF, thK = with_thr(L.theta, tau, INF), with_thr(L.theta, tau, -INF)
        thF_g, thK_g = with_thr(thr_g, tau, INF), with_thr(thr_g, tau, -INF)
        A = L.pos(nss) - L.pos(nstar)
        S = A.sum()
        # ---------- T2 exact one-coordinate formula (any w, any g_tau)
        for _ in range(4):
            w = float(rng.uniform(ws - 3 * a, ws + 3 * a))
            x = float(rng.uniform(-1.5, 1.5))
            thr_x = with_thr(thr_g, tau, L.theta[tau] - delta * x)
            n_true = L.relax(thr_x, w)
            nF = L.relax(thF_g, w)
            nK = L.relax(thK_g, w)
            Fg = L.force(nF, w, t) if nF[t] == k else -INF
            pred = nK if Fg >= L.theta[tau] - delta * x else nF
            cnt["step"] += 1
            if not np.array_equal(pred, n_true):
                bad.append(("step", seed, trial))
        # ---------- quiet event on [ws-2a, ws+2a] for the frozen unjittered copy
        nFm = L.relax(thF, ws - 2 * a)
        nFp = L.relax(thF, ws + 2 * a)
        quiet = (nFm[t] == k) and all(nFm[j] == nFp[j] for j in L.nb[t])
        # ---------- T3a amended timing lemma on the quiet event
        if quiet:
            cnt["quiet_cases"] += 1
            for _ in range(3):
                gt = float(rng.uniform(-1, 1))
                thr_x = with_thr(thr_g, tau, L.theta[tau] - delta * gt)
                wx = ws - a * gt
                eps = 1e-7
                before = L.relax(thr_x, wx - eps)[t] <= k
                after = L.relax(thr_x, wx + eps)[t] > k
                cnt["timing_amended"] += 1
                if not (before and after):
                    bad.append(("timing_amended", seed, trial))
            # ---------- T4 worst-case pivotality bound
            for _ in range(3):
                w = float(rng.uniform(ws - a, ws + a))
                nKg = L.relax(thK_g, w)
                nFg = L.relax(thF_g, w)
                Skick = (L.pos(nKg) - L.pos(nFg)).sum()
                nplus = L.relax(with_thr(thr_g, tau, L.theta[tau] - delta), w)
                nminus = L.relax(with_thr(thr_g, tau, L.theta[tau] + delta), w)
                Dlt = (L.pos(nplus) - L.pos(nminus)).sum()
                C = L.pos(nss) - L.pos(L.relax(thK, w - a))
                B = L.pos(L.relax(thF, w + a)) - L.pos(nstar)
                lower = np.maximum(A - C - B, 0.0).sum()
                cnt["worst"] += 1
                if abs(Dlt - Skick) > 1e-9 or Skick < lower - 1e-9 or C.min() < -1e-12 or B.min() < -1e-12:
                    bad.append(("worst", seed, trial))
        # ---------- T3b the claim as stated: hypothesis = no NEIGHBOUR of t toppled in [ws-2a, ws)
        n_m = L.relax(L.theta, ws - 2 * a)
        hyp = all(n_m[j] == nstar[j] for j in L.nb[t])
        if hyp:
            for _ in range(3):
                gt = float(rng.uniform(-1, 1))
                thr_x = with_thr(thr_g, tau, L.theta[tau] - delta * gt)
                cnt["timing_claim_tests"] += 1
                if not (L.relax(thr_x, ws - a * gt + 1e-7)[t] > k):
                    cnt["timing_claim_fail"] += 1
                    # the amended hypothesis must be violated in every such case
                    if n_m[t] == k:
                        bad.append(("timing_claim_fail_but_t_in_well", seed, trial))
        # ---------- T5 truncated sandwich, Gumbel jitter g = -ln E
        G = float(rng.uniform(0.5, 3.0))
        aG = a * G
        if aG < 1.5:
            gg = -np.log(rng.exponential(size=L.theta.shape))
            thr_gg = L.theta - delta * gg
            w = float(rng.uniform(3.0, wmax - 3.0))
            ngg = L.relax(thr_gg, w)
            hi = L.relax(L.theta, w + aG)
            xplus = np.array([L.theta[i, hi[i]] - L.force(hi, w + aG, i) for i in range(L.N)])
            cond_up = all(gg[i, hi[i]] < G + xplus[i] / delta for i in range(L.N))
            if cond_up:
                cnt["trunc_up"] += 1
                if not np.all(ngg <= hi):
                    bad.append(("trunc_up", seed, trial))
            lo = L.relax(L.theta, w - aG)
            cond_dn = all(gg[i, kk] >= -G for i in range(L.N) for kk in range(lo[i]))
            if cond_dn:
                cnt["trunc_dn"] += 1
                if not np.all(ngg >= lo):
                    bad.append(("trunc_dn", seed, trial))
            # ---------- T6 first-launch formula for a set of thresholds, any jitter law
            nref = L.relax(L.theta, w)
            sites = [i for i in range(L.N) if rng.random() < 0.6]
            Lset = [(i, int(nref[i] + rng.integers(0, 2))) for i in sites]
            thFL = thr_gg.copy()
            for tt in Lset:
                thFL[tt] = INF
            for _ in range(3):
                w2 = float(rng.uniform(w - 2 * a, w + 4 * a))
                nfr = L.relax(thFL, w2)
                fired_pred = False
                for (i, kk) in Lset:
                    if nfr[i] == kk:
                        x = L.theta[i, kk] - L.force(nfr, w2, i)
                        if x <= delta * gg[i, kk]:
                            fired_pred = True
                ntrue = L.relax(thr_gg, w2)
                fired_true = any(ntrue[i] > kk for (i, kk) in Lset)
                cnt["first_launch"] += 1
                if fired_pred != fired_true:
                    bad.append(("first_launch", seed, trial))
                if (not fired_true) and not np.array_equal(ntrue, nfr):
                    bad.append(("first_launch_cfg", seed, trial))
    return cnt, bad


if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    ntrial = int(sys.argv[2]) if len(sys.argv) > 2 else 300
    cnt, bad = main(seed, ntrial)
    print("tests run:", cnt)
    print("violations:", len(bad))
    from collections import Counter
    print(Counter(b[0] for b in bad))

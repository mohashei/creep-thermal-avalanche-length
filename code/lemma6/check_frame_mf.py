#!/usr/bin/env python3
"""
Exact enumerations for step6_lower_bound.md.  Not simulations: at a fixed
"landscape" every average over the jitters is an exact sum over all jitter
configurations.  Sizes are tiny, so the numbers printed in part B are NOT
evidence for any asymptotic statement; they are a hunt for a contradiction.

Part A  (Section 1): the interpolation identity for a general product law.
Part B  (Section 6): fully connected first-passage model, +-1 jitter:
        (i)  the proved bound  Var_g(M) <= (kappa^2/2) max_h N_delta(h)  on a record M;
        (ii) Q_1 <= Var_g <= Q_0 for f = number toppled at drive D, and their sizes.
"""
import itertools
import sys
import numpy as np


def part_A(rng):
    worst = 0.0
    for trial in range(20):
        n = int(rng.integers(2, 5))
        q = [int(rng.integers(2, 4)) for _ in range(n)]            # alphabet sizes
        probs = [rng.dirichlet(np.ones(k)) for k in q]
        f = rng.normal(size=q)
        P = probs[0]
        for p in probs[1:]:
            P = np.multiply.outer(P, p)
        mean = (P * f).sum()
        var = (P * f * f).sum() - mean ** 2

        def Ei(h, i):                                             # integrate coordinate i
            sh = [1] * n
            sh[i] = q[i]
            return np.broadcast_to((h * probs[i].reshape(sh)).sum(axis=i, keepdims=True), h.shape)

        # Efron-Stein / Hoeffding components
        comps = {}
        for S in itertools.product([0, 1], repeat=n):
            h = f
            for i in range(n):
                h = (h - Ei(h, i)) if S[i] else Ei(h, i)
            comps[S] = (P * h * h).sum()
        # Q_t from the definition: sum_i E[D_i f(g) D_i f(g^{t,i})]
        def Q_def(t):
            tot = 0.0
            for i in range(n):
                Dif = f - Ei(f, i)
                # noise operator on all coordinates except i
                h = Dif
                for j in range(n):
                    if j != i:
                        h = (1 - t) * h + t * Ei(h, j)
                tot += (P * Dif * h).sum()
            return tot

        def Q_formula(t):
            return sum(sum(S) * (1 - t) ** (sum(S) - 1) * v for S, v in comps.items() if sum(S) > 0)

        ts = np.linspace(0, 1, 2001)
        qd = np.array([Q_def(t) for t in ts])
        qf = np.array([Q_formula(t) for t in ts])
        integral = ((qd[1:] + qd[:-1]) / 2 * np.diff(ts)).sum()
        q1 = sum(v for S, v in comps.items() if sum(S) == 1)
        q0 = sum(sum(S) * v for S, v in comps.items())
        # Q_1 = sum_i Var(E[f|g_i]),  Q_0 = sum_i E Var_i f
        q1_direct, q0_direct = 0.0, 0.0
        for i in range(n):
            h = f
            for j in range(n):
                if j != i:
                    h = Ei(h, j)
            q1_direct += (P * (h - mean) ** 2).sum()
            Dif = f - Ei(f, i)
            q0_direct += (P * Dif * Dif).sum()
        errs = [np.abs(qd - qf).max(), abs(integral - var) , abs(qd[-1] - q1), abs(qd[0] - q0),
                abs(q1 - q1_direct), abs(q0 - q0_direct), max(0.0, np.diff(qd).max()),
                max(0.0, q1 - var), max(0.0, var - q0)]
        worst = max(worst, max(errs[:1] + errs[2:]), errs[1])
    print("Part A: largest violation / mismatch over 20 random functions "
          "(the integral is a trapezoid sum, so ~1e-6 is expected):", worst)


def part_B(rng, n=18, eps=0.15, nD=96):
    kappa = 1.0 - eps                     # nu = 1
    nconf = 1 << n
    bits = ((np.arange(nconf)[:, None] >> np.arange(n)[None, :]) & 1).astype(np.int8)
    gs = 2.0 * bits - 1.0                 # +1 = earlier toppling
    print("Part B: n =", n, "points, nu = 1, kappa =", kappa)
    print(" delta   n_delta  Var(M)   bound    int Q1   int Var   int Q0   Var/Q0   Q1/Var")
    for trial in range(3):
        x = np.sort(rng.uniform(0.0, float(n), size=n))
        for delta in (0.25, 0.5, 1.0, 2.0, 4.0):
            y = np.sort(x[None, :] - delta * gs, axis=1)
            c = y - kappa * np.arange(n)[None, :]
            run = np.maximum.accumulate(c, axis=1)
            M = run[:, -1]
            varM = M.var()
            hs = np.concatenate([x - delta, x + delta])
            Nmax = max(int(((x > h - delta) & (x <= h + delta)).sum()) for h in np.concatenate([hs, hs + 1e-9, hs - 1e-9]))
            bound = 0.5 * kappa ** 2 * Nmax
            if varM > bound + 1e-12:
                print("   VIOLATION of the record bound", varM, bound)
            Ds = np.linspace(run.min() - 0.1, run.max() + 0.1, nD)
            f = np.empty((nconf, nD), dtype=np.int16)
            for a in range(nD):
                f[:, a] = (run <= Ds[a]).sum(axis=1)
            fm = f.mean(axis=0)
            var = (f.astype(np.float64) ** 2).mean(axis=0) - fm ** 2
            q0 = np.zeros(nD)
            q1 = np.zeros(nD)
            idx = np.arange(nconf)
            for j in range(n):
                hi = idx[(idx >> j) & 1 == 1]
                lo = hi ^ (1 << j)
                d = f[hi].astype(np.float64) - f[lo].astype(np.float64)
                if d.min() < 0:
                    print("   VIOLATION of monotonicity")
                q0 += 0.25 * (d * d).mean(axis=0)
                q1 += 0.25 * d.mean(axis=0) ** 2
            if (q1 > var + 1e-9).any() or (var > q0 + 1e-9).any():
                print("   VIOLATION of Q1 <= Var <= Q0")
            dD = Ds[1] - Ds[0]
            I1, IV, I0 = q1.sum() * dD, var.sum() * dD, q0.sum() * dD
            print(" %5.2f  %6.2f  %7.4f  %7.4f  %7.3f  %7.3f  %7.3f  %6.3f  %6.3f"
                  % (delta, delta, varM, bound, I1, IV, I0, IV / I0, I1 / IV))
        print()


if __name__ == "__main__":
    rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 7)
    part_A(rng)
    part_B(rng, n=int(sys.argv[2]) if len(sys.argv) > 2 else 16)

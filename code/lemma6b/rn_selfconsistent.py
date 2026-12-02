#!/usr/bin/env python3
"""
Exact (deterministic) solution on a grid of the self-consistent equations of
step6_timing_without_seed.md, Section 2, for the sparse random graph in the tree limit.
NOT a simulation of the model and NOT evidence for it: it checks the closed forms that
the note derives from those equations, by solving the equations independently.

Units: a = delta/m^2 = 1.  n = a K / eps.

One copy.  tau = shift of the toppling time of a typical toppling.  With
  Nbar(t) = P(tau <= t),  lam_m(t) = int_{-inf}^t Nbar,  lam_p(t) = int_t^inf (1-Nbar),
  Lam = lam_m + lam_p,  N0(t) = P(-g <= t)  (shift of a seed),
the depth-averaged clamp dynamics gives
  Nbar (1 + n Lam) = n lam_m + N0 .
Closed form claimed:  lam_m(t) = M(t) = [ (n(t-mu) - 1) + sqrt((n(t-mu)-1)^2 + 4 n M0(t)) ] / (2n),
  M0(t) = int_{-inf}^t N0,  mu = E[-g].

Two copies (a fraction r of the jitters redrawn).  Ebar(t) = P(exactly one of tau, tau^r <= t),
  eps_m(t) = int_{-inf}^t Ebar,  eps_p = Delta - eps_m,  Delta = int Ebar = E|tau - tau^r|,
  Ebar (1 + n Lam + n Delta/2) = E0 + n eps_p Nbar + n eps_m (1 - Nbar),   E0 = 2 r N0 (1-N0).
Closed form claimed:  n Delta = sqrt(1 + 2 n r g1) - 1,   g1 = E|g - g'|,
and then  D_22' / D_LR = int_0^1 dr / (1 + n Delta_r) = 2 / (1 + sqrt(1 + 2 n g1)).
"""
import numpy as np

GAMMA = 0.5772156649015329


def grid(lo, hi, npts):
    t = np.linspace(lo, hi, npts)
    return t, t[1] - t[0]


def cumint(f, dt):
    out = np.zeros_like(f)
    out[1:] = np.cumsum((f[1:] + f[:-1]) * 0.5) * dt
    return out


def law(name, t):
    if name == "pm1":
        N0 = 0.5 * (t >= -1.0) + 0.5 * (t >= 1.0)
        return N0, 0.0, 1.0
    if name == "arrhenius":           # g = -ln E, shift -g = ln E
        N0 = 1.0 - np.exp(-np.exp(np.clip(t, -700, 50)))
        return N0, -GAMMA, 2.0 * np.log(2.0)
    raise ValueError(name)


def solve_one(n, N0, t, dt, iters=20000, tol=1e-12):
    Nb = N0.copy()
    for _ in range(iters):
        lam_m = cumint(Nb, dt)
        lam_p = cumint((1.0 - Nb)[::-1], dt)[::-1]
        new = (n * lam_m + N0) / (1.0 + n * (lam_m + lam_p))
        err = np.abs(new - Nb).max()
        Nb = 0.5 * Nb + 0.5 * new
        if err < tol:
            break
    return Nb


def solve_two(n, r, N0, Nb, t, dt, iters=20000, tol=1e-12):
    lam_m = cumint(Nb, dt)
    lam_p = cumint((1.0 - Nb)[::-1], dt)[::-1]
    Lam = lam_m + lam_p
    E0 = 2.0 * r * N0 * (1.0 - N0)
    Eb = E0.copy()
    for _ in range(iters):
        eps_m = cumint(Eb, dt)
        Delta = eps_m[-1]
        eps_p = Delta - eps_m
        new = (E0 + n * eps_p * Nb + n * eps_m * (1.0 - Nb)) / (1.0 + n * Lam + 0.5 * n * Delta)
        err = np.abs(new - Eb).max()
        Eb = 0.5 * Eb + 0.5 * new
        if err < tol:
            break
    return cumint(Eb, dt)[-1]


if __name__ == "__main__":
    for name, lo, hi in (("pm1", -3.0, 3.0), ("arrhenius", -30.0, 8.0)):
        t, dt = grid(lo, hi, 60001)
        N0, mu, g1 = law(name, t)
        M0 = cumint(N0, dt)
        print(f"jitter law: {name}   mean shift mu = {mu:.4f}   g1 = E|g-g'| = {g1:.4f}")
        print("   n     max|lam_m - M_closed|   E|tau-mu| grid / closed"
              "      n*Delta(r=1) grid / closed     D/D_LR grid / closed")
        for n in (0.1, 1.0, 10.0, 100.0):
            Nb = solve_one(n, N0, t, dt)
            lam_m = cumint(Nb, dt)
            X = n * (t - mu) - 1.0
            Mcl = (X + np.sqrt(X * X + 4.0 * n * M0)) / (2.0 * n)
            sel = (t > lo + 1.0) & (t < hi - 1.0)
            errM = np.abs(lam_m - Mcl)[sel].max()
            i0 = int(np.argmin(np.abs(t - mu)))
            lam_p0 = cumint((1.0 - Nb)[::-1], dt)[::-1][i0]
            spread_grid = lam_m[i0] + lam_p0
            spread_cl = 2.0 * Mcl[i0] - (t[i0] - mu)
            # int_0^1 dr/(1+n Delta_r) with r = s^2 (the integrand is steep near r = 0 for large n); Simpson in s
            ss = np.linspace(0.0, 1.0, 41)
            nD = np.array([n * solve_two(n, s * s, N0, Nb, t, dt) for s in ss])
            y = 2.0 * ss / (1.0 + nD)
            h = ss[1] - ss[0]
            ratio_grid = float(h / 3.0 * (y[0] + y[-1] + 4.0 * y[1:-1:2].sum() + 2.0 * y[2:-1:2].sum()))
            ratio_cl = 2.0 / (1.0 + np.sqrt(1.0 + 2.0 * n * g1))
            print(f"{n:6.1f}   {errM:10.2e}            {spread_grid:.5f} / {spread_cl:.5f}"
                  f"          {nD[-1]:.5f} / {np.sqrt(1 + 2 * n * g1) - 1:.5f}"
                  f"          {ratio_grid:.5f} / {ratio_cl:.5f}")
        print()

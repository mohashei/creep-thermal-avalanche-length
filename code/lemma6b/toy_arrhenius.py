#!/usr/bin/env python3
"""
Evaluation of a TOY (step6_timing_without_seed.md, Section 5), by quadrature of exact formulas.
Not a simulation and not evidence about any model.

Toy.  Time in units of a.  A firing time starts at X0 (the seed) and passes through barriers.
Barriers of each kind form a Poisson process of intensity Theta per unit offset s > 0:
  needed barrier       T <- max(T, X - s)
  pre-empting barrier  T <- min(T, X + s)
with X a fresh copy of the seed shift.  Two independent histories share the offsets and have
independent X.  Laws:  pm1:  X = +-1.   arrhenius:  X = ln E, P(X <= x) = 1 - exp(-e^x).

  u(t)  = E (X - t)_+          d(t)  = E (t - X)_+
  u2(t) = E (min(X,X') - t)_+  d2(t) = E (t - max(X,X'))_+

Mixed, both kinds with the same intensity (state after exposure Theta, started from the seed):
  dF/dTheta = d (1-F) - u F
  dA/dTheta = (u-u2)(F-A) + (d-d2)(1-F-A) - (u+d) A ,   A = P(T <= t < T')
  E|T-T'| = 2 int A dt.    Stationary:  F = d/(u+d),  A = alpha/(beta (beta+eta)),
  alpha = (u-u2) d + (d-d2) u,  beta = u+d,  eta = u+d-u2-d2.
  Sum-rule quantity: d/dr E|T-T^r| at r=0 in the stationary state = 2 int alpha/beta^2 dt.
Needed only:       P(T<=t) = F_X e^{-Theta u},  P(T<=t,T'<=t) = F_X^2 e^{-Theta (2u-u2)}.
Pre-empting only:  P(T>t)  = (1-F_X) e^{-Theta d},  P(T>t,T'>t) = (1-F_X)^2 e^{-Theta (2d-d2)}.
"""
import numpy as np


def cum_left(f, dt):          # int_{-inf}^t f
    out = np.zeros_like(f)
    out[1:] = np.cumsum((f[1:] + f[:-1]) * 0.5) * dt
    return out


def cum_right(f, dt):         # int_t^{inf} f
    return cum_left(f[::-1], dt)[::-1]


def setup(name):
    if name == "pm1":
        t = np.linspace(-3.0, 3.0, 600001)
        FX = 0.5 * (t >= -1.0) + 0.5 * (t >= 1.0)
        g1 = 1.0
    else:
        t = np.linspace(-45.0, 6.0, 1020001)
        FX = -np.expm1(-np.exp(t))
        g1 = 2.0 * np.log(2.0)
    dt = t[1] - t[0]
    u = cum_right(1.0 - FX, dt)
    d = cum_left(FX, dt)
    u2 = cum_right((1.0 - FX) ** 2, dt)
    d2 = cum_left(FX ** 2, dt)
    return t, dt, FX, g1, u, d, u2, d2


def mixed(Theta, FX, u, d, u2, d2):
    beta = u + d
    Finf = d / beta
    F = Finf + (FX - Finf) * np.exp(-beta * Theta)
    # dA/dTheta = p(Theta) - q A with q = beta + eta, p = (u-u2) F + (d-d2)(1-F), F as above
    eta = u + d - u2 - d2
    q = beta + eta
    p_inf = (u - u2) * Finf + (d - d2) * (1.0 - Finf)
    c1 = ((u - u2) - (d - d2)) * (FX - Finf)        # p = p_inf + c1 e^{-beta Theta}
    A0 = FX * (1.0 - FX)
    Ainf = p_inf / q
    # particular solution of A' + q A = c1 e^{-beta Theta}:  c1 e^{-beta Theta}/(q - beta) = c1 e^{-beta Theta}/eta
    with np.errstate(divide="ignore", invalid="ignore"):
        part = np.where(eta > 1e-300, c1 / eta, 0.0)
    A = Ainf + part * np.exp(-beta * Theta) + (A0 - Ainf - part) * np.exp(-q * Theta)
    return A


if __name__ == "__main__":
    for name in ("pm1", "arrhenius"):
        t, dt, FX, g1, u, d, u2, d2 = setup(name)
        sel = (t > t[0] + 1.0) & (t < t[-1] - 0.5) if name == "pm1" else (t > -40.0) & (t < 4.0)
        alpha = (u - u2) * d + (d - d2) * u
        beta = u + d
        eta = u + d - u2 - d2
        stat = 2.0 * np.sum((alpha / (beta * (beta + eta)))[sel]) * dt
        sumrule = 2.0 * np.sum((alpha / beta ** 2)[sel]) * dt
        o1 = 2.0 * np.sum((alpha / (beta + eta) ** 2)[sel]) * dt
        print(f"law {name}:  E|X-X'| = g1 = {g1:.4f}")
        print(f"  mixed, stationary:  E|T-T'| = {stat:.4f}  = {stat / g1:.4f} g1")
        print(f"  sum-rule quantity d/dr E|T-T^r| at r=0: {sumrule:.4f}  (linear response: {g1:.4f});"
              f"   at r=1: {o1:.4f}")
        print("  Theta    mixed E|T-T'|   needed only   pre-empting only     (all in units of a; seed alone = g1)")
        for Theta in (0.25, 1.0, 4.0, 16.0, 64.0, 256.0, 1024.0):
            A = mixed(Theta, FX, u, d, u2, d2)
            em = 2.0 * np.sum(A[sel]) * dt
            F1 = FX * np.exp(-Theta * u)
            F2 = FX ** 2 * np.exp(-Theta * (2.0 * u - u2))
            en = 2.0 * np.sum((F1 - F2)[sel]) * dt
            G1 = (1.0 - FX) * np.exp(-Theta * d)
            G2 = (1.0 - FX) ** 2 * np.exp(-Theta * (2.0 * d - d2))
            ep = 2.0 * np.sum((G1 - G2)[sel]) * dt
            extra = ""
            if name == "arrhenius":
                extra = f"    2 ln2/ln(Theta) = {2 * np.log(2) / np.log(Theta):.4f}" if Theta > 1.5 else ""
            else:
                extra = f"    4/(3 Theta) = {4.0 / (3.0 * Theta):.4f}"
            print(f"  {Theta:7.2f}   {em:.4f}          {en:.4f}        {ep:.4f}{extra}")
        print()

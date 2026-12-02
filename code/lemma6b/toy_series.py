#!/usr/bin/env python3
"""
Exact evaluation of the series toy of Section 6.3 of step6_aftershock_attempt.md.
NOT a simulation and NOT evidence about any model: it evaluates, by deterministic
recursion on a grid, a toy defined in the note.

Toy.  A bulk hangs below a path.  Time is measured from the unjittered firing w_s in
units of a = delta/m^2.  In one history the trigger fires at T_0 = -g_e, g_e = +-1.
Along the path the firing time passes through k barriers, in random order:
  AND barrier (a foreign kick that the node needs, unjittered time -s, s uniform on
      (0,2), own jitter g = +-1):  T <- max(T, -s - g);
  OR barrier  (a foreign kick that would topple the node, unjittered time +s):
      T <- min(T,  s - g).
Only barriers with value in (-1,1) can act; such a value is uniform on (-1,1) and the
barrier is "active" with probability 1/2, independently in the two histories, with
the SAME value in both.  Types AND / OR have probability 1/2 each.

Output: E|T - T'| for two independent histories after k barriers, and for a Poisson
number of barriers of mean mu.  Value 1 is the linear-response value (trigger alone).
The limit k -> infinity is 4/9 (closed form in the note: T uniform, P(T<=t,T'<=t) =
(t+1)(t+2)/6).

Also: pure AND (max only) and pure OR chains, for comparison (narrowing ~ 1/k).
"""
import numpy as np
from math import exp

n = 4001
t = np.linspace(-1.0, 1.0, n)
dt = t[1] - t[0]


def integrate(f):
    return float(np.sum((f[1:] + f[:-1]) * 0.5) * dt)


def step(F, phi, p_and=0.5):
    """one barrier; F = P(X<=t), phi = P(X<=t, Y<=t); returns updated (F, phi)"""
    up = (t + 1) / 2          # P(u <= t)
    dn = (1 - t) / 2          # P(u >  t)
    # AND (max): X active w.p. 1/2
    F_and = 0.5 * F + 0.5 * F * up
    phi_and = phi * (0.25 + 0.75 * up)
    # OR (min)
    F_or = 0.5 * F + 0.5 * (1 - (1 - F) * dn)
    psi = 1 - 2 * F + phi     # P(X>t, Y>t)
    psi_or = psi * (0.25 + 0.75 * dn)
    phi_or = 2 * F_or - 1 + psi_or
    return p_and * F_and + (1 - p_and) * F_or, p_and * phi_and + (1 - p_and) * phi_or


def run(kmax, p_and):
    F = np.full(n, 0.5)
    phi = np.full(n, 0.25)
    F[-1] = 1.0
    phi[-1] = 1.0
    out = []
    for k in range(kmax + 1):
        out.append(integrate(2 * F - 2 * phi))
        F, phi = step(F, phi, p_and)
    return out, F, phi


if __name__ == "__main__":
    kmax = 400
    mixed, F, phi = run(kmax, 0.5)
    pure_and, _, _ = run(kmax, 1.0)
    print("k barriers   E|T-T'| mixed   pure AND")
    for k in (0, 1, 2, 4, 8, 16, 32, 64, 128, 256, 400):
        print(f"{k:6d}       {mixed[k]:.4f}        {pure_and[k]:.4f}")
    print("limit, closed form 4/9 =", 4 / 9)
    print("max |F - (1+t)/2|       =", float(np.abs(F - (1 + t) / 2)[1:-1].max()))
    print("max |phi - (t+1)(t+2)/6| =", float(np.abs(phi - (t + 1) * (t + 2) / 6)[1:-1].max()))
    print("Poisson number of barriers, mean mu:")
    for mu in (0.0, 0.1, 0.3, 1.0, 3.0, 10.0, 30.0):
        w, acc, tot = exp(-mu), 0.0, 0.0
        for k in range(kmax + 1):
            acc += w * mixed[k]
            tot += w
            w *= mu / (k + 1)
        print(f"  mu = {mu:5.1f}   E|T-T'| = {acc / tot:.4f}")

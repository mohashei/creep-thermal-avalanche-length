"""Counterexample hunt for Corollary 2.6 of step6_lower_bound_part2.md (one particle).

NOT a simulation: every number is an exact (deterministic) sum over wells.
One particle, wells k at positions k*z, thresholds theta_k i.i.d. with density phi,
jitter +-1 with probability 1/2 (copy g has theta_k - delta*g_k).
The particle is in well K(w) = min{k : m2*(w - k z) < theta_k - delta g_k}.

  D        = (1/2) m^4 E[(u_g - u_g')^2]              (N = 1)
  chi      = m^4 <S^2> / (2 <S>)  of the unjittered state
  claim    : D >= (1 - 4 c_phi delta)^2 * chi * delta / m^2     (<|g-g'|> = 1)
  part 1   : D <= exp(2 c_phi delta) * chi_delta * delta / m^2
All quantities are averaged over w uniform in [0, z).
"""
import sys
import numpy as np


def cdf_pdf(name):
    if name == "laplace":        # c_phi = 1
        def Phi(y):
            y = np.asarray(y, float)
            return np.where(y < 0, 0.5 * np.exp(np.minimum(y, 0)), 1 - 0.5 * np.exp(-np.maximum(y, 0)))
        def phi(y):
            return 0.5 * np.exp(-np.abs(y))
        return Phi, phi, 1.0
    if name == "logistic":       # |phi'/phi| = |tanh(y/2)| <= 1
        def Phi(y):
            return 1.0 / (1.0 + np.exp(-np.asarray(y, float)))
        def phi(y):
            p = 1.0 / (1.0 + np.exp(-np.asarray(y, float)))
            return p * (1 - p)
        return Phi, phi, 1.0
    raise ValueError(name)


def tail_sum(F):
    """T[k] = sum_{k'>k} prod_{k<j<=k'} F[j]  (backward recursion)."""
    T = np.zeros(len(F))
    for k in range(len(F) - 2, -1, -1):
        T[k] = F[k + 1] * (1.0 + T[k + 1])
    return T


def avalanche_moments(Phi, phi, m2, z, w, ycut=45.0):
    """rho<S>, rho<S^2> at well position w (rate per unit w)."""
    kmin = int(np.floor((w - ycut / m2) / z)); kmax = int(np.ceil((w + ycut / m2) / z))
    k = np.arange(kmin, kmax + 1)
    y = m2 * (w - k * z)                       # decreasing in k
    F = Phi(y)
    occ = np.concatenate(([1.0], np.cumprod(F)[:-1]))   # prod_{j<k} F_j: particle reached well k
    T = tail_sum(F)                            # E[R-1 | launch from k]; R = run length
    # E[R^2] = sum_{r>=1} (2r-1) P(R>=r); P(R>=r) = prod_{j=k+1}^{k+r-1} F_j
    # sum_r r P(R>=r) via U[k] = sum_{r>=1} r * prod_{j=k+1}^{k+r-1} F_j = 1 + T[k] + F[k+1]*(U[k+1]) ...
    U = np.zeros(len(F))
    U[-1] = 1.0
    for i in range(len(F) - 2, -1, -1):
        # U[k] = 1 + F[k+1] * (U[k+1] + 1 + T[k+1])
        U[i] = 1.0 + F[i + 1] * (U[i + 1] + 1.0 + T[i + 1])
    ER = 1.0 + T
    ER2 = 2.0 * U - ER
    rate = m2 * occ * phi(y)                   # density of "trigger from well k at w"
    return z * np.sum(rate * ER), z * z * np.sum(rate * ER2)


def D_exact(Phi, m2, z, delta, w, ycut=45.0):
    kmin = int(np.floor((w - ycut / m2) / z)); kmax = int(np.ceil((w + ycut / m2) / z))
    k = np.arange(kmin, kmax + 1)
    y = m2 * (w - k * z)
    Fb = 0.5 * (Phi(y + delta) + Phi(y - delta))            # E Phi(y + delta g)
    Fm = 0.25 * Phi(y + delta) + 0.75 * Phi(y - delta)      # E Phi(y + delta min(g,g'))
    G = np.cumprod(Fb); H = np.cumprod(Fm)
    T = tail_sum(Fb)
    EK2 = 2.0 * np.sum((G - H) * (1.0 + 2.0 * T))           # E (K_g - K_g')^2
    return 0.5 * m2 * m2 * z * z * EK2


def run(name, m2, z, delta, nw=8):
    Phi, phi, cphi = cdf_pdf(name)
    ws = (np.arange(nw) + 0.5) / nw * z
    rs = rs2 = D = rs_d = rs2_d = 0.0
    # smoothed density of Proposition 4.2 of part 1
    Phis = lambda y: 0.5 * (Phi(y + delta) + Phi(y - delta))
    phis = lambda y: 0.5 * (phi(y + delta) + phi(y - delta))
    for w in ws:
        a, b = avalanche_moments(Phi, phi, m2, z, w); rs += a / nw; rs2 += b / nw
        a, b = avalanche_moments(Phis, phis, m2, z, w); rs_d += a / nw; rs2_d += b / nw
        D += D_exact(Phi, m2, z, delta, w) / nw
    chi = m2 * m2 * rs2 / (2 * rs); chi_d = m2 * m2 * rs2_d / (2 * rs_d)
    lin = chi * delta / m2
    lower = max(1 - 4 * cphi * delta, 0.0) ** 2 * lin
    upper = np.exp(2 * cphi * delta) * chi_d * delta / m2
    return dict(law=name, m2=m2, delta=delta, rhoS=rs, meanS=rs2 / rs, chi=chi,
                ratio=D / lin, lower=lower / lin, upper=upper / lin,
                ok=(D >= lower * (1 - 1e-9)) and (D <= upper * (1 + 1e-9)))


if __name__ == "__main__":
    bad = 0; n = 0
    print("law       m2      delta   rho<S>   <S^2>/<S>   D/(chi delta/m2)   lower    upper   ok")
    for name in ("laplace", "logistic"):
        for m2 in (1.0, 0.3, 0.1, 0.03, 0.01):
            for delta in (0.01, 0.03, 0.1, 0.2):
                for z in (1.0,):
                    r = run(name, m2, z, delta)
                    n += 1; bad += (not r["ok"])
                    print("%-9s %-7g %-7g %.6f %10.3f %12.5f %12.5f %8.5f  %s" % (
                        r["law"], r["m2"], r["delta"], r["rhoS"], r["meanS"], r["ratio"], r["lower"], r["upper"], r["ok"]))
    print("cases:", n, "violations:", bad)

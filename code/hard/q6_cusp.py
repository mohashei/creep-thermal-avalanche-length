# q6_cusp.py -- cusp chain of cusp_chain_proofs.md with memoryless spacings (spacing = Dm + exponential of rate lam).
# Part 1 (algebra): the hop formula, and Lemma S of hard_questions.md: a hop that leaves the chain inside the band [0,U]
#                   crosses a parabola of width at most Ds = 2 x_U/(kappa G0).
# Part 2 (small simulation, single-site range U<U1): given the centres, the margins are  max(x_U, z_i) + Exp(2 lam), independent;
#                   trigger rate = v_d * 2 lam * p_z ; mean avalanche size.
import numpy as np, sys
rng = np.random.default_rng(5)
N = 32; kappa = 1.0; c = 0.15; m2 = 0.02; Dm = 1.0; lam = 2.0
Lap = 2 * np.eye(N) - np.roll(np.eye(N), 1, 0) - np.roll(np.eye(N), -1, 0)
Hs = (kappa + m2) * np.eye(N) + c * Lap; G = np.linalg.inv(Hs); G0 = G[0, 0]
U1 = kappa ** 2 * G0 * Dm ** 2 / 8
print("G0 = %.5f, U1 = %.5f, sum_j G_0j = %.5f (1/(kappa+m2) = %.5f)" % (G0, U1, G[0].sum(), 1 / (kappa + m2)))

# ---------- Part 1 ----------
def Emin(a, w):
    b = kappa * a + m2 * w
    return 0.5 * kappa * (a @ a) + 0.5 * m2 * N * w * w - 0.5 * b @ G @ b
maxerr = 0.0; nviol = 0; nhop = 0; nshortok = 0
for trial in range(4000):
    a = np.cumsum(rng.uniform(-0.3, 0.3, N)); w = rng.uniform(-0.5, 0.5); U = rng.uniform(0.02, 0.6); xU = np.sqrt(2 * G0 * U)
    u = G @ (kappa * a + m2 * w); j = rng.integers(N); D = Dm + rng.exponential(1 / lam)
    x = a[j] + D / 2 - u[j]                         # margin of site j
    a2 = a.copy(); a2[j] += D
    dE = Emin(a2, w) - Emin(a, w); form = kappa * D * (x - 0.5 * kappa * G0 * D)
    maxerr = max(maxerr, abs(dE - form))
    E = rng.uniform(0, U)                           # energy of the cell being left, measured from the state
    # the hop is feasible and stays inside the band:  saddle E + x^2/(2G0) <= U (x>=0), and E + dE >= 0
    if (x <= 0 or E + x * x / (2 * G0) <= U) and E + form >= 0:
        nhop += 1
        if D > 2 * xU / (kappa * G0) + 1e-12: nviol += 1
print("Part 1: hop formula, largest error %.2e over 4000 random hops; hops inside the band: %d, of these wider than Ds: %d" % (maxerr, nhop, nviol))

# ---------- Part 2 ----------
U = 0.5 * U1; xU = np.sqrt(2 * G0 * U); vd = m2 / (kappa + m2)
a = np.zeros(N); w = 0.0
spc = Dm + rng.exponential(1 / lam, N)          # width of the current parabola of each site
bc = a + spc / 2                                 # forward cusps
nav = 0; nhops = 0; samples_y = []; samples_inzone = []; samples_x = []; wsamp = 0.0; dws = 0.37; wtot0 = None; hop_sp = []
T_burn = 200.0; T_end = 1400.0; trig = 0; S_tot = 0.0
while w < T_end:
    u = G @ (kappa * a + m2 * w); x = bc - u
    dwt = (x.min() - xU) / vd
    # sample at fixed well positions before the next trigger
    while wsamp < w + dwt and wsamp < T_end:
        if wsamp > T_burn:
            us = G @ (kappa * a + m2 * wsamp); xs = bc - us; z = Dm / 2 - (us - a)
            samples_y.append(xs - np.maximum(xU, z)); samples_inzone.append(z <= xU); samples_x.append(xs)
        wsamp += dws
    w += dwt + 1e-9
    u = G @ (kappa * a + m2 * w); x = bc - u; ubefore = u.sum(); n = 0
    while True:
        j = np.argmin(x)
        if x[j] > xU: break
        D = 2 * (bc[j] - a[j]); a[j] += D; hop_sp.append(D)
        spc[j] = Dm + rng.exponential(1 / lam); bc[j] = a[j] + spc[j] / 2
        u = G @ (kappa * a + m2 * w); x = bc - u; n += 1
    if w > T_burn and n > 0:      # n = 0 can only come from rounding
        trig += 1; nhops += n; S_tot += u.sum() - ubefore
y = np.concatenate(samples_y); inz = np.concatenate(samples_inzone); pz = inz.mean()
Wspan = T_end - T_burn
print("Part 2: U = %.4f = 0.5 U1, x_U = %.4f, %d avalanches, %d hops, %d fixed-w samples of %d sites" % (U, xU, trig, nhops, len(samples_y), N))
print("  y = margin - max(x_U, z): mean %.4f (1/(2 lam) = %.4f), variance %.4f (1/(2 lam)^2 = %.4f), P(y>1/(2lam)) = %.4f (e^-1 = %.4f), min %.2e"
      % (y.mean(), 1 / (2 * lam), y.var(), 1 / (2 * lam) ** 2, (y > 1 / (2 * lam)).mean(), np.exp(-1), y.min()))
print("  the same for sites in the zone only: mean %.4f ; out of the zone: mean %.4f ; fraction in the zone p_z = %.4f" % (y[inz].mean(), y[~inz].mean(), pz))
ys = np.stack(samples_y); cc = np.corrcoef(ys[:, 0], ys[:, 1])[0, 1]
print("  correlation of y between neighbouring sites: %.4f (%d samples)" % (cc, ys.shape[0]))
print("  triggers per site and unit w: %.5f ; formula v_d 2 lam p_z = %.5f" % (trig / (N * Wspan), vd * 2 * lam * pz))
print("  mean avalanche size (sum of advances): %.4f ; formula kappa/(2 lam m2 p_z) = %.4f" % (S_tot / trig, kappa / (2 * lam * m2 * pz)))
print("  mean width of hopped parabolas: %.4f (Dm + 1/lam = %.4f); hops per site and unit w %.5f (1/mean width = %.5f)" % (np.mean(hop_sp), Dm + 1 / lam, nhops / (N * Wspan), 1 / (Dm + 1 / lam)))
# density of the margin just above threshold, measured directly
xs_all = np.concatenate(samples_x)
for eps in (0.005, 0.01, 0.02):
    print("  density of (margin - x_U) below %.3f: %.3f ; 2 lam p_z = %.3f" % (eps, (xs_all - xU < eps).mean() / eps, 2 * lam * pz))

# ---------- Part 3: range of the theorem above U1 ----------
def cond(ratio, lam_, Dm_, kap_, G0_, GS_):
    Ds = Dm_ * np.sqrt(ratio); eps = 1 - np.exp(-lam_ * (Ds - Dm_)); xu = kap_ * G0_ * Ds / 2
    a_ = eps * np.exp(2 * lam_ * xu) / (1 - eps); b_ = 2 * lam_ * kap_ * Ds * GS_
    return a_ * b_ * np.e, np.exp(2 * lam_ * xu + 1) * eps, eps
print("Part 3: range of Theorem Q6.2 (condition a b e <= 1) and of the product bound with ratio theta < 1")
for (cc, lam_) in ((0.15, 2.0), (0.15, 0.5), (0.5, 0.5), (2.0, 0.5), (0.15, 0.1)):
    Gm = np.linalg.inv((kappa + m2) * np.eye(N) + cc * Lap); g0 = Gm[0, 0]; gs = Gm[0].sum() - g0
    r1 = max([r for r in np.arange(1.0, 6.0, 0.001) if cond(r, lam_, Dm, kappa, g0, gs)[0] <= 1] + [1.0])
    r2 = max([r for r in np.arange(1.0, 6.0, 0.001) if cond(r, lam_, Dm, kappa, g0, gs)[1] < 1] + [1.0])
    print("  c = %.2f, lam*Dm = %.2f: G0 = %.3f, sum of off-diagonal G = %.3f ; a b e <= 1 up to U = %.3f U1 (eps = %.3f); theta < 1 up to U = %.3f U1"
          % (cc, lam_ * Dm, g0, gs, r1, cond(r1, lam_, Dm, kappa, g0, gs)[2], r2))

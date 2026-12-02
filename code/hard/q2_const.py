# q2_const.py -- constants of the height-tail theorem (Section Q2) for given parameters, grid units (energies per cell).
# usage: python3 -I q2_const.py Gam sE cE G    (G = lower bound on -mean of the cell energies, i.e. means >= -G)
import sys, math
def Pb(x): return 0.5 * math.erfc(x / math.sqrt(2.0))
def lPb(x):  # log of Phibar, stable for large x
    if x < 20: return math.log(Pb(x))
    return -0.5 * x * x - math.log(x * math.sqrt(2 * math.pi))
Gam, sE, cE, G = map(float, sys.argv[1:5])
alpha = (Gam - cE + G) / sE; beta = cE / sE
best = None
for nh in range(1, 400):
    W1 = Gam / (sE * math.sqrt(nh)); p1 = 1 - 2 * Pb(W1 / 2)
    if p1 <= 0 or p1 >= 1: continue
    L1 = -math.log(p1)
    A0 = int(-2 * lPb(alpha) / L1) + 1
    for A in range(A0, A0 + 6):
        a = A * nh
        for r in range(0, 4000):
            lhs = math.log(8) - A * (r + 1) * L1
            rhs = lPb(alpha + 2 * beta * a) + 2 * r * lPb(alpha)
            if lhs <= rhs:
                lnC = math.log(2) - rhs            # P(reach >= k h | rest) <= C p1^(k-1)
                k1 = 1 + lnC / L1                  # bound below 1 from this k on
                cand = (k1 * nh, nh, A, r, lnC / math.log(10), p1)
                if best is None or cand < best: best = cand
                break
print("Gam=%g sE=%g cE=%g G=%g : alpha=%.3f beta=%.4f" % (Gam, sE, cE, G, alpha, beta))
print("best choice: slab of %d cells, cone slope A=%d slabs per site, radius r=%d, log10 C = %.1f, p_1 = %.4f; the bound is below 1 for heights above %.0f cells" % (best[1], best[2], best[3], best[4], best[5], best[0]))

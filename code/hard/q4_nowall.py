# q4_nowall.py -- Q4: no local increasing event can keep nuclei from straddling a site.
# Open chain  [frozen] L  K_1..K_k  R [frozen], heights in grid steps, elastic (c/2)(difference)^2.
# The block K is as strongly restoring as one likes: every cell of every block site costs V >> Gamma.
# The landscape of the outside sites L and R is chosen by the adversary (construction of the note, Section Q4.2):
#   L: cost f_L(a) = -Psi(a) + eps*a, with Psi(a) = min over block configurations y of the block energy when L stands at a;
#   R: one cell of cost XR0, then a deep sink.
# Output: the state is at rest below the pass height H; the lowest escaping pass has a saddle that displaces L, every block site and R;
#         with any block site frozen there is no escape at all.
import sys, itertools
sys.path.insert(0, '/home/claude/work/hard')
from grid import *

def build(k, V, c, Amax, eps, Ymax):
    chalf = c / 2.0
    # block alone with L at height a (R at 0): G(y;a) = sum V y_i + chalf[(a-y1)^2 - a^2 + sum (yi-yi+1)^2 + yk^2]
    def G(y, a):
        e = V * sum(y) + chalf * ((a - y[0]) ** 2 - a * a + y[-1] ** 2)
        for i in range(k - 1): e += chalf * (y[i] - y[i + 1]) ** 2
        return e
    Psi = []; ystar = []
    for a in range(Amax + 1):
        best = (0.0, tuple([0] * k))
        for y in itertools.product(range(Ymax + 1), repeat=k):
            g = G(y, a)
            if g < best[0] - 1e-12: best = (g, y)
        Psi.append(best[0]); ystar.append(best[1])
    fL = [-Psi[a] + eps * a for a in range(Amax + 1)]
    # cell costs of L with elastic terms removed: f_L(a) = sum_{k<a} XL[k] + c a^2  (one frozen neighbour, one bond to K_1 at 0)
    XL = [fL[a + 1] - fL[a] - c * (2 * a + 1) for a in range(Amax)]
    return chalf, XL, Psi, ystar

def run(k, V, c=1.0, Amax=None, eps=0.2, H0=1.0):
    # choose Amax so that the last block site is displaced by at least 2 steps when L stands at Amax
    A = max(2, int(V / c))
    while True:
        Ymax = max(4, A - int(V / c) + 4)     # a block site never stands higher than (height of L) - V/c
        chalf, XL, Psi, ystar = build(k, V, c, A, eps / A, Ymax)   # total cost of the soft mode: eps
        if ystar[A][-1] >= 2: break
        A += 1
        if A > 3000: raise SystemExit("Amax too large")
    yk = ystar[A][-1]
    # R: step 0->1 at (A, y*, 0) costs XR0 + c(1 - yk) (bond to K_k) + c/2 (frozen neighbour) ... computed by the library
    XK = [[V] * (A + 1) for _ in range(k)]
    XR = [0.0, -1e6]
    N = k + 2
    sysm = Sys([XL] + XK + [XR], chain_bonds(N), chalf, [1] + [0] * k + [1])
    d = (A,) + ystar[A] + (0,)
    e_before = sysm.E(d); st = sysm.step(d, N - 1, +1)
    XR[0] = H0 - e_before - st                  # so that the configuration (A, y*, 1) has energy exactly H0
    sysm = Sys([XL] + XK + [XR], chain_bonds(N), chalf, [1] + [0] * k + [1])
    res = lowest_pass(sysm)
    print("block of %d site(s), V = %g, c = %g: L must reach %d steps; block response at that point %s" % (k, V, c, A, ystar[A]))
    print("   cell cost of R: %.3f (alone R costs %.3f, far above the pass)" % (XR[0], XR[0] + c))
    print("   lowest escaping pass: height %.4f, saddle (L, block, R) = %s, ends at %s" % (res[0], res[1], res[2]))
    b = basin(sysm, res[0] - 1e-9)
    print("   just below that height the state is at rest: min energy on the basin = %.4f over %d configurations; max energy %.4f" % (min(b.values()), len(b), max(b.values())))
    for fz in range(1, k + 1):
        caps = [None] * N; caps[fz] = 0
        r2 = lowest_pass(sysm, caps)
        print("   with block site %d frozen: lowest escaping pass =" % fz, None if r2 is None else "%.3f" % r2[0])
    caps = [None] * N; caps[N - 1] = 0
    r3 = lowest_pass(sysm, caps); print("   with R frozen:", None if r3 is None else "%.3f" % r3[0])
    caps = [None] * N; caps[0] = 0
    r4 = lowest_pass(sysm, caps); print("   with L frozen:", None if r4 is None else "%.3f" % r4[0])
    # how atypical is the landscape of L: its cell costs
    print("   cell costs of L (elastic terms removed), first and last five:", ["%.2f" % x for x in XL[:5]], "...", ["%.2f" % x for x in XL[-5:]])
    return res

if __name__ == '__main__':
    for V in (10.0, 100.0, 1000.0):
        run(1, V)
    run(2, 10.0)
    run(3, 5.0)

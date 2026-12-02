# sts_check.py -- numerical check of an exact identity (local statistical tilt symmetry) for the rule at level U > U1:
#   mean total displacement produced by advancing the well at ONE site by delta  =  delta   (every delta > 0),
# and of the inequality: mean response to the kick  kappa*Delta*G e_k  (no change of the well)  <=  kappa*Delta/m2.
# This checks algebra.  It is not evidence for (H).
import sys
sys.path.insert(0, '/home/claude/work/lemma5')
from cusp_exact import *
N, c, m2, lam, ratio, seed, nsamp = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7])
R = Ring(N, 1.0, c, m2, 1.0, lam, ratio, seed); rng2 = np.random.default_rng(seed+1000)
S = initial_state(R); deltas = (0.5, 2.0, 8.0); DK = 1.2
resp = {dl: [] for dl in deltas}; kick = []; unif = []
def advance(S, dw):
    """state at well position +dw: the least configuration at rest ahead (one call of relax, since rest sets shrink with w)"""
    T = push_well(S, dw); h, T2 = relax(T); return T2, R.vd*dw*N + size(T, h)
# burn in
for i in range(60): S, _ = advance(S, 1.0)
for i in range(nsamp):
    S, mv = advance(S, 2.5); unif.append(mv/(2.5*N))
    k = int(rng2.integers(N))
    for dl in deltas:
        T = S.copy(); T.d = T.d + m2*dl*R.G[:, k]; h, _ = relax(T)
        resp[dl].append(m2*dl/(R.kappa+m2) + size(T, h))
    T = S.copy(); T.d = T.d + R.kappa*DK*R.G[:, k]; h, _ = relax(T)
    kick.append(R.kappa*DK/(R.kappa+m2) + size(T, h))
print("N=%d c=%g m2=%g lam=%g U=%.2f U1, %d samples (taken every 2.5 in w; not independent)" % (N, c, m2, lam, ratio, nsamp))
print("  uniform advance of the well: mean displacement per site / advance = %.4f +- %.4f (exact value 1)" % (np.mean(unif), np.std(unif)/np.sqrt(nsamp)))
for dl in deltas:
    a = np.array(resp[dl]); print("  local push delta = %4.1f: mean total displacement %.4f +- %.4f  (identity: %.1f); largest %.1f" % (dl, a.mean(), a.std()/np.sqrt(nsamp), dl, a.max()))
a = np.array(kick); print("  kick kappa*%.1f*G e_k: mean total displacement %.4f +- %.4f  (bound kappa*Delta/m2 = %.2f; the kick itself is %.3f)" % (DK, a.mean(), a.std()/np.sqrt(nsamp), R.kappa*DK/m2, R.kappa*DK/(R.kappa+m2)))

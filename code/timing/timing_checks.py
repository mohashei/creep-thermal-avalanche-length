# Monte Carlo checks of the timing statements of the new note (Section 2).
# Network model of cusp_chain_proofs.md Sec. 5 with equal widths s=1: Z_k = exp(X_k/s) = Z_enable(k) + c_k E_k, E_k unit exponentials,
# Z_enable = max (all predecessors needed) or min (any predecessor suffices); the trigger is the single root, Z_1 = E_1.
import numpy as np
from scipy.special import polygamma, exp1
rng = np.random.default_rng(20261125)
M = 400000
def two_hist(sim):            # returns X_n and D_n = X_n - X_1 for two independent thermal histories
    a = sim(); b = sim(); return a, b
def report(name, sim, extra=""):
    (Xa, Da), (Xb, Db) = two_hist(sim)
    lhs = np.mean(np.abs(Xa-Xb) >= 0.5) + np.mean(Da >= 0.5) + np.mean(Db >= 0.5)
    sdX = np.std(Xa); sdD = np.std(Da)
    print(f"{name:46s} SD(X_n)={sdX:6.3f}  SD(D)={sdD:6.3f}  sum={sdX+sdD:6.3f} (>= {np.pi/np.sqrt(6):.3f})   "
          f"P(|dX_n|>=1/2)+2P(D>=1/2)={lhs:6.3f} (>= {2/(1+np.e):.3f})   E[D]={Da.mean():6.3f} >= ln(1/SD)={np.log(1/sdX):6.3f} {extra}")
    return sdX
print("== A. trigger-uncertainty inequality, any network (widths in units of the trigger's) ==")
def series(c):                 # c: weights of steps 2..n in series after the trigger
    c = np.asarray(c, float)
    def sim():
        E1 = rng.exponential(size=M); R = (rng.exponential(size=(M, len(c)))*c).sum(1) if len(c) else 0.0
        return np.log(E1+R), np.log1p(R/E1)
    return sim
report("single event", series([]))
for k in (2, 5, 20, 100): report(f"{k-1} equal precursors in series, then the bulk", series(np.ones(k-1)), f"| sqrt(psi'({k}))={np.sqrt(float(polygamma(1,k))):.3f}")
report("weak bottlenecks, rho=0.1 (10 x 0.01)", series(np.full(10, 0.01)))
report("weak bottlenecks, rho=0.25 (5 x 0.05)", series(np.full(5, 0.05)))
def dag(nlayers, width, cmax, gate):       # layered random network, each node enabled by max or min over 2 random nodes of the previous layer
    def sim():
        Z = rng.exponential(size=(M, 1))
        for l in range(nlayers):
            idx = rng.integers(0, Z.shape[1], size=(2, width)); c = cmax*np.random.default_rng(l).random(width)
            pa, pb = Z[:, idx[0]], Z[:, idx[1]]
            Z = (np.maximum(pa, pb) if gate == "max" else np.minimum(pa, pb)) + c*rng.exponential(size=(M, width))
        Zn = Z[:, 0]; return np.log(Zn), np.log(Zn) - np.log(E1ref[0])
    return sim
# for the DAG keep the root exponential to form D: rebuild with explicit root
def dag2(nlayers, width, cmax, gate):
    def sim():
        E1 = rng.exponential(size=M); Z = E1[:, None]
        for l in range(nlayers):
            w = width if l < nlayers-1 else 1
            idx = np.random.default_rng(100+l).integers(0, Z.shape[1], size=(2, w)); c = cmax*np.random.default_rng(l).random(w)
            pa, pb = Z[:, idx[0]], Z[:, idx[1]]
            Z = (np.maximum(pa, pb) if gate == "max" else np.minimum(pa, pb)) + c*rng.exponential(size=(M, w))
        return np.log(Z[:, 0]), np.log(Z[:, 0]/E1)
    return sim
report("layered network, 6 layers x 8, 'all needed'", dag2(6, 8, 1.0, "max"))
report("layered network, 6 layers x 8, 'any suffices'", dag2(6, 8, 1.0, "min"))
report("layered network, 12 layers x 8, weights<0.2", dag2(12, 8, 0.2, "max"))
def unequal(s2, c2):           # trigger of width 1, then one step of width s2 in series: exp(X2/s2) = exp(X1/s2) + c2 E2
    def sim():
        X1 = np.log(rng.exponential(size=M)); X2 = s2*np.log(np.exp(X1/s2) + c2*rng.exponential(size=M)); return X2, X2-X1
    return sim
report("unequal widths: second step width 0.2, c=1", unequal(0.2, 1.0))
report("unequal widths: second step width 5, c=1", unequal(5.0, 1.0))

print("\n== B. the dichotomy of the proposals note: constants ==")
for rho in (0.05, 0.1, 0.2, 0.2499):
    b = 1 - rho*np.log(1+1/rho); ex = 1 - rho*np.exp(rho)*exp1(rho)
    print(f"rho={rho:6.4f}: Theorem-3 bound 1-rho ln(1+1/rho) = {b:.4f};  exact mean trigger share for R=rho fixed = {ex:.4f}")
for rho, n in ((0.25, 1), (0.25, 25), (1.0, 4), (4.0, 4), (4.0, 400)):
    c = np.full(n, rho/n); E1 = rng.exponential(size=M); R = (rng.exponential(size=(M, n))*c).sum(1)
    p = np.mean(np.log1p(R/E1) >= np.log1p(rho/2))
    print(f"rho={rho}, {n} equal bottlenecks: P(X_n-X_1 >= s ln(1+rho/2) = {np.log1p(rho/2):.3f} s) = {p:.3f}   (proposal's floor 0.032)")

print("\n== C. counting bound: all near-threshold stops in series (worst case) ==")
print("N = p0 f_T n_cov; overshoots y_k Poisson with density N/f_T, weights c_k=exp(-y_k/f_T), every one in series before step n")
print("    N    Var(X_n)/s^2 (MC)   1/(2N)    bound [1-r ln(1+1/r)]^2/(1+N_eps), eps=1/(4N)   ratio MC/bound")
Mc = 20000
for N in (0.25, 1, 4, 16, 64, 256):
    eps = min(1.0, 1/(4*N)); ymax = 30.0
    var_list = []; bound_list = []
    for rep in range(40):
        n = rng.poisson(N*ymax); y = rng.random(n)*ymax; c = np.exp(-y)
        E1 = rng.exponential(size=Mc); R = np.zeros(Mc)
        for j in range(0, n, 2000): R += (rng.exponential(size=(Mc, len(c[j:j+2000])))*c[j:j+2000]).sum(1)
        var_list.append(np.var(np.log(E1+R)))
        rho_eps = c[c < eps].sum(); Neps = (c >= eps).sum()
        bound_list.append((1 - rho_eps*np.log(1+1/rho_eps))**2/(1+Neps) if rho_eps > 0 else 1.0/(1+Neps))
    v = np.mean(var_list); b = np.mean(bound_list)
    print(f"{N:7.2f}   {v:10.5f}        {1/(2*N):8.5f}   {b:10.5f}                                   {v/b:6.2f}   (violations: {sum(x<y for x,y in zip(var_list,bound_list))} of 40)")

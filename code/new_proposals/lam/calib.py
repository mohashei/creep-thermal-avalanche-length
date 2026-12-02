# Single isolated clock with the two-width hazard: E|X_a - X_b| / (2 ln2 * s), and the share of firings on the wide branch.
import numpy as np
rng=np.random.default_rng(5); AK=1.0
def xinv(q,lam):   # in units of sigma
    d=np.maximum(q-AK,0); z=np.log1p(np.expm1(np.minimum(d,600))/lam)
    return np.where(q<=AK,-q,-AK-lam*z)
E1=rng.exponential(size=4_000_000); E2=rng.exponential(size=4_000_000)
for lam in (1,10,50,150):
    x1=xinv(np.log(E1),lam); x2=xinv(np.log(E2),lam)
    print(f"lam={lam:4d}: E|dX|/(2 ln2 s) = {np.mean(np.abs(x1-x2))/(2*np.log(2)):.4f}   SD(X)/s = {x1.std():.4f} (pure: {np.pi/np.sqrt(6):.4f})   share fired on wide branch = {np.mean(np.log(E1)>AK):.4f}")

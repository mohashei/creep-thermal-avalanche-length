# Check of the lattice-gas form of the cusp-chain energy:  for a set A of sites each hopped forward by one well (spacing D_j),
#   E_min(A) - E_min(0) = sum_{j in A} kap D_j (x_j - kap G0 D_j/2)  -  kap^2 sum_{j<k in A} G_jk D_j D_k ,
# x_j = margin of site j in the starting state.  Direct minimisation of the quadratic energy against the formula.
import numpy as np, itertools
rng=np.random.default_rng(3); N=12; kap=1.0; c=2.0; m2=0.01; w=0.7
H=(kap+m2)*np.eye(N)
for i in range(N): H[i,i]+=2*c; H[i,(i+1)%N]-=c; H[i,(i-1)%N]-=c
G=np.linalg.inv(H)
def Emin(a):
    u=G@(kap*a+m2*w); return 0.5*kap*np.sum((u-a)**2)+0.5*c*np.sum((np.roll(u,-1)-u)**2)+0.5*m2*np.sum((u-w)**2), u
worst=0; nt=0
for trial in range(200):
    a=rng.uniform(0,1,N); D=rng.uniform(0.5,1.5,N); E0,u=Emin(a); x=a+D/2-u
    k=rng.integers(1,7); A=rng.choice(N,k,replace=False); a2=a.copy(); a2[A]+=D[A]; E1,_=Emin(a2)
    Dv=np.zeros(N); Dv[A]=D[A]
    form=kap*np.sum(Dv*x)-0.5*kap**2*Dv@G@Dv
    worst=max(worst,abs(E1-E0-form)); nt+=1
print(f"{nt} random sets of 1 to 6 sites on a ring of {N}: largest |direct - formula| = {worst:.2e}")
print(f"G0={G[0,0]:.5f}  G1/G0={G[0,1]/G[0,0]:.4f}  G2/G0={G[0,2]/G[0,0]:.4f}  sum_j G_0j={G[0].sum():.5f} (1/(kap+m2)={1/(kap+m2):.5f})")
# wall energy of a long run of hopped sites with equal spacing D=1: kap^2 D^2 * sum_{r>=1} r G_r  (two walls)
big=200; Hb=(kap+m2)*np.eye(big)
for i in range(big): Hb[i,i]+=2*c; Hb[i,(i+1)%big]-=c; Hb[i,(i-1)%big]-=c
Gb=np.linalg.inv(Hb); r=np.arange(1,big//2); print(f"two-wall energy for D=1: kap^2 sum_r r G_r = {kap**2*np.sum(r*Gb[0,1:big//2]):.4f}")

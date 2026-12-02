# Convergence in the window of the search, on the same disorder: forces for windows of 4, 5, 6 hats at two well strengths (c=1.6, random field).
# Both runs of a pair start from the same configuration, so the difference of forces is -(m2) x (difference of the cumulated advance per site), averaged over the common range.
import numpy as np, os
def load(fn):
    R=[l.split() for l in open(fn)]; R=[r for r in R if len(r)==10]; return np.array([[float(x) for x in r] for r in R])
def meanM(X,N,wa,wb):
    w=X[:,1]; cum=np.cumsum(X[:,8])/N; i0,i1=np.searchsorted(w,[wa,wb]); pts=np.concatenate([[wa],w[i0:i1],[wb]]); lev=np.concatenate([[cum[i0-1] if i0>0 else 0.0],cum[i0:i1]]); return np.sum(lev*np.diff(pts))/(wb-wa)
for m2,N,files in ((0.0125,32,{4:"w4_m0.0125.out",5:"s16_m0.0125.out",6:"w6_m0.0125.out"}),(0.003125,64,{4:"w4_m0.003125.out",5:"s16_m0.003125.out",6:"w6_m0.003125.out"})):
    D={W:load(fn) for W,fn in files.items() if os.path.exists(fn) and os.path.getsize(fn)>5000}
    print(f"\nm2={m2} (L_m={np.sqrt(1.6/m2):.1f}), ring {N}")
    for W,X in sorted(D.items()):
        a=X[:,0]==1; sp=X[a,6]; print(f"   window {W}: events {len(X)}, activated {a.sum()}, mean S_dd {X[a,3].mean():.3f}, mean span {sp.mean():.2f}, share of saddles as wide as the window {np.mean(sp>=W):.3f}")
    for Wa,Wb in ((4,5),(5,6)):
        if Wa in D and Wb in D:
            A,B=D[Wa],D[Wb]; w0=max(A[len(A)//10,1],B[len(B)//10,1]); w1=min(A[-1,1],B[-1,1])-1.0; wm=0.5*(w0+w1)
            df=[-m2*(meanM(B,N,x,y)-meanM(A,N,x,y)) for x,y in ((w0,w1),(w0,wm),(wm,w1))]
            k=(A[:,0]==1)&(A[:,1]>w0)&(A[:,1]<w1); phi=np.sum(A[k,8]/A[k,3])/(N*(w1-w0))
            print(f"   window {Wa} -> {Wb}: range {w0:.0f}-{w1:.0f} ({int(k.sum())} activated events): force difference {df[0]:+.5f} (halves {df[1]:+.5f}, {df[2]:+.5f});  friction sum {phi:.3f};  equivalent rise of Gamma {-df[0]/phi:.4f}")

# Cluster lengths in short windows of well displacement Dw, from kmc_xi4 (single-site KMC, cusp chain, L_m=40, f near 0.110), three seeds.
# Clusters: runs of adjacent sites with a net forward hop in the window. Observables per window:
#   all  = length-weighted mean length of all runs (the observable of new_proposals.md 2.3)
#   l2x  = the same over runs of two or more sites (single sites are dominated by flicker: about 2 per snapshot whatever the window)
#   tail = decay length of the run-length histogram between 6 and 40 sites
# A window is "clean" when it lasts at least DTMIN fast-hop times (Dw/v) and Dw*l2x <= OCC (little chance adjacency).
import numpy as np, glob, re, sys
from scipy.optimize import least_squares
th=0.00125/1.00125; DTMIN=float(sys.argv[1]) if len(sys.argv)>1 else 500.0; OCC=0.3
R={}
for fn in sorted(glob.glob("y_L40_T*_s*.out")):
    mm=re.match(r"y_L40_T([0-9.]+)_s(\d+)\.out",fn); T=float(mm.group(1)); sd=int(mm.group(2)); L=open(fn).read().split("\n")
    if len(L)<5 or not L[0].startswith("N "): continue
    h=L[0].split(); rdot=float(h[9]); Y=np.array([float(x) for x in h[13:17]]); ev=int(h[18]); fw=int(h[20]); bk=int(h[22])
    lag=[l.split() for l in L if l.startswith("LAG")]; hist=[np.array([float(x) for x in l.split()[2:]]) for l in L if l.startswith("HIST")]
    nsnap=float([l for l in L if l.startswith("SNAP")][0].split()[-1]); D=dict(Dw=[],all=[],l2x=[],tail=[],single=[])
    for p,hh in zip(lag,hist):
        ln=np.arange(1,len(hh)+1); k=ln>=2; m=(ln>=6)&(ln<=40)&(hh>20)
        D["Dw"].append(float(p[3])); D["all"].append((hh*ln**2).sum()/(hh*ln).sum()); D["l2x"].append((hh[k]*ln[k]**2).sum()/(hh[k]*ln[k]).sum())
        D["tail"].append(-1/np.polyfit(ln[m],np.log(hh[m]),1)[0] if m.sum()>5 else np.nan); D["single"].append(hh[0]/nsnap)
    R[(T,sd)]=dict(f=0.00125*(1-th)*(-Y.mean()),v=rdot/th,waste=ev/(fw-bk),**{k:np.array(v) for k,v in D.items()})
Ts=sorted({k[0] for k in R})
for T in Ts:
    ks=[k for k in R if k[0]==T]; print(f"T={T}: seeds {[k[1] for k in ks]}  f={np.mean([R[k]['f'] for k in ks]):.4f} ({' '.join('%.4f'%R[k]['f'] for k in ks)})  v={R[ks[0]]['v']:.3e}  events per net hop {np.mean([R[k]['waste'] for k in ks]):.0f}  single-site runs per snapshot at the smallest window {np.mean([R[k]['single'][0] for k in ks]):.2f}")
def val(k,Dw,key):
    r=R[k]; x=r["Dw"]; y=r[key]; ok=np.isfinite(y)
    return np.exp(np.interp(np.log(Dw),np.log(x[ok]),np.log(y[ok]))) if x[ok][0]<=Dw<=x[ok][-1] else np.nan
def clean(T,Dw):
    ks=[k for k in R if k[0]==T]; l=np.nanmean([val(k,Dw,"l2x") for k in ks]); return (Dw/R[ks[0]]["v"]>=DTMIN) and (Dw*l<=OCC)
Dws=[0.0004,0.0008,0.0016,0.0032,0.0064,0.0128,0.0256]
for key,lab in (("l2x","length-weighted mean length, runs of two or more sites"),("tail","decay length of the run-length histogram"),("all","length-weighted mean length, all runs (observable of new_proposals.md)")):
    print(f"\n{lab}: mean over seeds +- s.e.;  * = window not clean;  in brackets the window in fast-hop times")
    print("    Dw     "+"".join(f"        T={T:<8g}     " for T in Ts)+"   power x in len ~ T^-x: lowest against highest T")
    for Dw in Dws:
        line=f"  {Dw:7.4f} "; M={}
        for T in Ts:
            ks=[k for k in R if k[0]==T]; v=np.array([val(k,Dw,key) for k in ks]); v=v[np.isfinite(v)]
            if len(v)==0: line+="           --           "; continue
            se=v.std(ddof=1)/np.sqrt(len(v)) if len(v)>1 else np.nan; M[T]=(v.mean(),se,clean(T,Dw))
            line+=f"  {v.mean():6.2f}+-{se:4.2f}{' ' if M[T][2] else '*'} ({Dw/R[ks[0]]['v']:6.0f}) "
        if len(M)>=2 and Ts[0] in M and Ts[-1] in M:
            a,b=M[Ts[0]],M[Ts[-1]]; x=np.log(a[0]/b[0])/np.log(Ts[-1]/Ts[0]); ex=np.hypot(a[1]/a[0],b[1]/b[0])/np.log(Ts[-1]/Ts[0]); line+=f"   x = {x:5.2f} +- {ex:4.2f}{'' if (a[2] and b[2]) else '  (not clean)'}"
        print(line)
# joint fits over clean windows
def collect(key,seed=None):
    P=[]
    for (T,sd),r in R.items():
        if seed is not None and sd!=seed: continue
        for Dw,y in zip(r["Dw"],r[key]):
            if np.isfinite(y) and clean(T,Dw): P.append((T,Dw,y))
    return np.array(P)
def fits(P,Ssc):
    T,Dw,l=P.T; ll=np.log(l)
    A=np.c_[np.ones(len(T)),-np.log(T),np.log(Dw)]; c=np.linalg.lstsq(A,ll,rcond=None)[0]; r2=np.sqrt(np.mean((A@c-ll)**2))
    # logarithmic form with the wait of a trigger fixed by the measured timing width: Dw0 = s = T/(m2*Sdd), Sdd = Ssc (no free scale)
    arg=T*np.log((T/(0.00125*Ssc))/Dw); B=np.c_[np.ones(len(T)),-np.log(arg)]; cb=np.linalg.lstsq(B,ll,rcond=None)[0]; rb=np.sqrt(np.mean((B@cb-ll)**2))
    def res(p): return ll-(p[0]-p[2]*np.log(np.maximum(T*np.log(np.exp(p[1])*T/Dw),1e-12)))
    best=None
    for a0 in (np.log(30),np.log(300),np.log(3000)):
        s=least_squares(res,[0.0,a0,1.3])
        if best is None or s.cost<best.cost: best=s
    return c,r2,cb,rb,best.x,np.sqrt(2*best.cost/len(T))
if len(Ts)>=2:
    for key in ("l2x","tail"):
        P=collect(key)
        if len(P)<6: continue
        c,r2,cb,rb,pf,rf=fits(P,0.95)
        print(f"\njoint fit, {key}: {len(P)} clean points, T {sorted(set(P[:,0]))}, Dw {P[:,1].min():.4g} to {P[:,1].max():.4g}")
        print(f"   pure power law   len = C T^-x Dw^y                        : x = {c[1]:.2f}, y = {c[2]:.2f}; r.m.s. residual in ln(len) {r2:.3f}")
        print(f"   logarithmic form len = A [T ln(s/Dw)]^-nu, s=T/(m2*0.95)  : nu = {cb[1]:.2f}; residual {rb:.3f}")
        print(f"   logarithmic form with the scale free, s = a T             : nu = {pf[2]:.2f}, a = {np.exp(pf[1]):.3g} (measured timing width gives a = {1/(0.00125*0.95):.0f}); residual {rf:.3f}")
        S=[]
        for sd in sorted({k[1] for k in R}):
            Ps=collect(key,sd)
            if len(Ps)>=6 and len(set(Ps[:,0]))>=2: cs,_,cbs,_,pfs,_=fits(Ps,0.95); S.append((cs[1],cs[2],cbs[1],pfs[2]))
        if len(S)>=2:
            S=np.array(S); se=lambda j: S[:,j].std(ddof=1)/np.sqrt(len(S)); print(f"   per seed ({len(S)}): x = {S[:,0].mean():.2f} +- {se(0):.2f};  y = {S[:,1].mean():.2f} +- {se(1):.2f};  nu(s fixed) = {S[:,2].mean():.2f} +- {se(2):.2f};  nu(scale free) = {S[:,3].mean():.2f} +- {se(3):.2f}")

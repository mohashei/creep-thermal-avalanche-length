# Independent check of the prefactor fit of proposals_worked.md Sec. 2.3.
# Reads the raw kmc output lines (path given as argument); no code from the archive is imported.
import sys, numpy as np
rows=[]
for l in open(sys.argv[1]):
    h=l.split()
    if len(h)<20 or h[0]!="N": continue
    m2=float(h[3]); T=float(h[7]); rdot=float(h[9]); Y=np.array([float(x) for x in h[13:17]]); th=float(h[24])
    rows.append((T,np.log(rdot/th),m2*(1-th)*(-Y)))   # same definitions as ana_prefactor.py
for l in open(sys.argv[2]):   # T=0.008 runs at m2=0.00125
    h=l.split()
    if len(h)<20 or h[0]!="N": continue
    m2=float(h[3]); T=float(h[7]); rdot=float(h[9]); Y=np.array([float(x) for x in h[13:17]]); th=float(h[24])
    if abs(m2-0.00125)<1e-9 and abs(T-0.008)<1e-9: rows.append((T,np.log(rdot/th),m2*(1-th)*(-Y)))
Ts=sorted({r[0] for r in rows})
print("temperatures",Ts)
for T in Ts:
    pts=sorted([(r[1],r[2].mean(),r[2].std(ddof=1)/2) for r in rows if r[0]==T])
    print(T," ".join(f"lnv={p[0]:.2f}:f={p[1]:.4f}+-{p[2]:.4f}" for p in pts))
def lnv(T,ft,b=None,lin=False):
    pts=sorted([(r[1],(r[2].mean() if b is None else r[2][b])) for r in rows if r[0]==T]); x=np.array([p[0] for p in pts]); y=np.array([p[1] for p in pts])
    if lin:
        return np.interp(ft,y,x) if y[0]<=ft<=y[-1] else np.nan
    idx=np.sort(np.argsort(np.abs(y-ft))[:min(4,len(y))]); deg=2 if len(idx)>=3 else 1
    return np.polyval(np.polyfit(y[idx],x[idx],deg),ft)
A=np.array([[1,-1/T,-np.log(T)] for T in Ts]); C=np.linalg.inv(A.T@A)
print("design: sd of p per unit sd of ln v (independent errors) = %.1f ; sd of U = %.3f"%(np.sqrt(C[2,2]),np.sqrt(C[1,1])))
for ft in (0.105,0.110,0.115,0.120):
    y=np.array([lnv(T,ft) for T in Ts]); c=np.linalg.lstsq(A,y,rcond=None)[0]
    yl=np.array([lnv(T,ft,lin=True) for T in Ts])
    out=f"f={ft}: p(all data, quad interp)={c[2]:.2f}"
    if not np.isnan(yl).any():
        cl=np.linalg.lstsq(A,yl,rcond=None)[0]; out+=f"  p(linear interp)={cl[2]:.2f}"
    else: out+="  (linear interp: f outside the data at T="+",".join(str(T) for T,v in zip(Ts,yl) if np.isnan(v))+")"
    # leave-one-T-out
    loo=[]
    for k in range(len(Ts)):
        idx=[i for i in range(len(Ts)) if i!=k]; loo.append(np.linalg.lstsq(A[idx],y[idx],rcond=None)[0][2])
    out+="  leave-one-T-out p: "+" ".join(f"{x:.2f}" for x in loo)
    # block-to-block
    pb=[np.linalg.lstsq(A,np.array([lnv(T,ft,b) for T in Ts]),rcond=None)[0][2] for b in range(4)]
    out+="  per block: "+" ".join(f"{x:.2f}" for x in pb)
    print(out)

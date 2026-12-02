# Creep prefactor at fixed force: fit ln v = c - U/T - p ln T over the temperatures of the scan (L_m = 40), per block of the window.
import numpy as np, sys
rows={}
for fn in sys.argv[1:]:
    for l in open(fn):
        h=l.split()
        if len(h)<20 or h[0]!="N": continue
        m2=float(h[3]); T=float(h[7]); rdot=float(h[9]); Y=np.array([float(x) for x in h[13:17]]); th=float(h[24])
        if abs(m2-0.00125)>1e-9 or int(h[21+0-0] if False else 0): continue
        rows[(T,round(np.log(rdot/th),5))]=(np.log(rdot/th),m2*(1-th)*(-Y))
Ts=sorted({k[0] for k in rows})
def lnv_at(T,ft,b):
    pts=sorted([v for k,v in rows.items() if k[0]==T],key=lambda p:p[0]); x=np.array([p[0] for p in pts]); y=np.array([p[1][b] for p in pts])
    idx=np.sort(np.argsort(np.abs(y-ft))[:min(4,len(y))]); deg=2 if len(idx)>=3 else 1
    return np.polyval(np.polyfit(y[idx],x[idx],deg),ft)
print("fit of ln v(T) at fixed force:  ln v = c - U/T - p ln T      (p = exponent of the prefactor T^-p; four blocks of the window -> mean +- s.e.)")
for Tset,lab in ((Ts,"all five T"),(Ts[:-1],"without T=0.014"),(Ts[1:],"without T=0.006")):
    print(f"-- {lab}: {Tset}")
    for ft in (0.105,0.110,0.115,0.120):
        P=[];U=[];P0=[]
        for b in range(4):
            y=np.array([lnv_at(T,ft,b) for T in Tset]); A=np.array([[1,-1/T,-np.log(T)] for T in Tset]); c=np.linalg.lstsq(A,y,rcond=None)[0]; U.append(c[1]); P.append(c[2])
            A2=A[:,:2]; c2=np.linalg.lstsq(A2,y,rcond=None)[0]; P0.append(np.sqrt(np.mean((A2@c2-y)**2)))
        # also: chi2 of forcing p=10
        yb=np.mean([[lnv_at(T,ft,b) for T in Tset] for b in range(4)],0); r={}
        for pf in (0.0,2.0,10.0):
            A2=np.array([[1,-1/T] for T in Tset]); c2=np.linalg.lstsq(A2,yb+pf*np.log(Tset),rcond=None)[0]; r[pf]=np.sqrt(np.mean((A2@c2-(yb+pf*np.log(Tset)))**2))
        print(f"   f={ft:.3f}:  p = {np.mean(P):5.2f} +- {np.std(P,ddof=1)/2:4.2f}   U = {np.mean(U):.4f} +- {np.std(U,ddof=1)/2:.4f}   r.m.s. residual in ln v with p fixed at 0, 2, 10: {r[0.0]:.3f}, {r[2.0]:.3f}, {r[10.0]:.3f}")
print("statistical error of ln v at fixed force is about (s.e. of f)/F = 0.0006/0.009 = 0.07")

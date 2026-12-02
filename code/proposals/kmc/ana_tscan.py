# Macroscopic activation volume T/(df/dln v) at matched force, against temperature, at one large scale (L_m = 40).
# Force against ln v at each T is interpolated by a quadratic through all available speeds (linear if only two).
import numpy as np, sys
rows={}
for fn in sys.argv[1:]:
    for l in open(fn):
        h=l.split()
        if len(h)<20 or h[0]!="N": continue
        N=int(h[1]); m2=float(h[3]); T=float(h[7]); rdot=float(h[9]); Y=np.array([float(x) for x in h[13:17]]); th=float(h[24])
        if abs(m2-0.00125)>1e-9: continue
        f=m2*(1-th)*(-Y); rows[(T,round(np.log(rdot/th),5))]=(np.log(rdot/th),f.mean(),f.std(ddof=1)/2,f)
Ts=sorted({k[0] for k in rows})
print("L_m = 40 (N=512, m2=0.00125), one disorder realisation (seed 11).  S_dd = T/(df/dln v)")
targets=(0.105,0.110,0.115,0.120)
res={}
for T in Ts:
    pts=sorted([v for k,v in rows.items() if k[0]==T]); x=np.array([p[0] for p in pts]); y=np.array([p[1] for p in pts]); fb=np.array([p[3] for p in pts])
    print(f"\nT={T}: "+"  ".join(f"v={np.exp(a):.3g}:f={b:.4f}" for a,b in zip(x,y)))
    for ft in targets:
        if not (y.min()-0.004<=ft<=y.max()+0.004): continue
        # use the (up to) four speeds nearest in force; fit per block to get an error
        idx=np.argsort(np.abs(y-ft))[:min(4,len(y))]; idx=np.sort(idx); deg=2 if len(idx)>=3 else 1
        vals=[]; lv=[]
        for b in range(4):
            c=np.polyfit(y[idx]*0+fb[idx,b], x[idx], deg)      # ln v as a function of f
            lv.append(np.polyval(c,ft)); vals.append(T*np.polyval(np.polyder(c),ft))   # S_dd = T dln v/df
        res[(T,ft)]=(np.mean(vals),np.std(vals,ddof=1)/2,np.mean(lv))
print("\nactivation volume S_dd(f;T) = T dln v/df (block s.e.)")
print("   T     "+"".join(f"   f={ft:.3f}      " for ft in targets))
for T in Ts:
    print(f"{T:6.3f}  "+"".join((f"  {res[(T,ft)][0]:5.2f}+-{res[(T,ft)][1]:4.2f}   " if (T,ft) in res else "       --       ") for ft in targets))
print("\nArrhenius: ln v at fixed force against 1/T; barrier U(f) from successive temperatures, and from a straight-line fit over all T")
for ft in targets:
    P=[(1/T,res[(T,ft)][2]) for T in Ts if (T,ft) in res]
    if len(P)<3: continue
    a=np.array(P); sl=-np.diff(a[:,1])/np.diff(a[:,0]); c=np.polyfit(a[:,0],a[:,1],1)
    print(f"f={ft:.3f}: U between successive T: "+" ".join(f"{s:.4f}" for s in sl)+f"   fit: U={-c[0]:.4f}, ln v0={c[1]:.2f}, max residual in ln v {np.abs(np.polyval(c,a[:,0])-a[:,1]).max():.2f}")
print("\nwhat growth of the nucleus with the avalanche would give: S_dd ~ l_av(T)^(2-z).  Over the range of T above (factor %.2f):"%(Ts[-1]/Ts[0]))
print("   l_av ~ T^-1.33, power 0.57: factor %.2f;   l_av ~ T^-5.4: factor %.1f"%((Ts[-1]/Ts[0])**(1.33*0.57),(Ts[-1]/Ts[0])**(5.4*0.57)))

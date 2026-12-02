# Friction at matched FORCE (not matched speed), from the raw kmc lines of the first round. Paths are arguments.
import sys, numpy as np
rows=[]
for fn in sys.argv[1:]:
    for l in open(fn):
        h=l.split()
        if len(h)<20 or h[0]!="N": continue
        N=int(h[1]); m2=float(h[3]); c=float(h[5]); T=float(h[7]); rdot=float(h[9]); Y=np.array([float(x) for x in h[13:17]]); th=float(h[24])
        seed=None
        rows.append((T,m2,np.sqrt(c/m2),rdot/th,m2*(1-th)*(-Y)))
T=0.008
Ls=sorted({round(r[2],1) for r in rows if abs(r[0]-T)<1e-9})
tab={}
for L in Ls:
    d={}
    for r in rows:
        if abs(r[0]-T)<1e-9 and abs(r[2]-L)<0.06:
            d.setdefault(round(np.log10(r[3]),3),[]).append(r[4])
    # keep the first run at each speed (seed 11 runs come first in the files given)
    pts=sorted((v,f[0]) for v,f in d.items())
    pairs=[]
    for i,(v1,f1) in enumerate(pts):
        for v2,f2 in pts:
            if abs(v2-v1-1.0)<0.01:
                F=(f2-f1)/np.log(10); pairs.append((0.5*(f1.mean()+f2.mean()),F.mean(),F.std(ddof=1)/2,v1))
    tab[L]=sorted(pairs)
    print(f"L_m={L:6.1f}: "+"  ".join(f"[f={p[0]:.4f} F={1e3*p[1]:.2f}+-{1e3*p[2]:.2f}]" for p in tab[L]))
print("\nfriction at matched mean force (linear interpolation of F against the mean force of the pair), x1000, and ratio to L_m=10")
ref=tab[10.0]
for ft in (0.100,0.105,0.110,0.115,0.120,0.125,0.130):
    out=f"f={ft:.3f}: "; base=None
    for L in Ls:
        p=tab[L]; x=np.array([q[0] for q in p]); y=np.array([q[1] for q in p])
        if len(x)<2 or ft<x[0]-0.004 or ft>x[-1]+0.004: out+=f" L={L:.0f}: --   "; continue
        val=np.interp(ft,x,y) if x[0]<=ft<=x[-1] else np.polyval(np.polyfit(x[-2:] if ft>x[-1] else x[:2],y[-2:] if ft>x[-1] else y[:2],1),ft)
        if abs(L-10)<0.1: base=val
        out+=f" L={L:.0f}: {1e3*val:.2f}"+(f" ({val/base:.2f})" if base else "")+" "
    print(out)

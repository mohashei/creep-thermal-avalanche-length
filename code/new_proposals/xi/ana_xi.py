# Lengths of clusters of advancing sites in windows of well displacement Dw, from kmc_xi (single-site KMC, cusp chain, L_m = 40, f close to 0.110).
import sys, numpy as np
th=0.00125/1.00125
res={}
for T in (0.006,0.007,0.008,0.010,0.012,0.014):
    try: L=open(f"x_T{T:.3f}.out").read().split("\n")
    except Exception: continue
    h=L[0].split(); rdot=float(h[9]); Y=np.array([float(x) for x in h[13:17]]); f=0.00125*(1-th)*(-Y.mean()); v=rdot/th; ev=int(h[18]); fw=int(h[20]); bk=int(h[22])
    rows=[]
    for l in L:
        p=l.split()
        if p and p[0]=="LAG": rows.append([float(p[3]),float(p[7]),float(p[9]),float(p[11]),float(p[13]),float(p[15]),float(p[17]),float(p[19]),float(p[21]),float(p[23])])
    res[T]=dict(f=f,v=v,rows=np.array(rows),waste=ev/(fw-bk))
    print(f"T={T}: f={f:.4f} v={v:.3e} U/T~ln(1/v)={np.log(1/v):.1f}  events per net hop {ev/(fw-bk):.0f}")
print("\nlength-weighted mean cluster length (runs of sites with a net forward hop in the window, no gaps), by window")
print("   columns: Dw (window in well displacement), Dt = Dw/v (window in units of the fastest hop time), runs per snapshot, length")
for T,r in res.items():
    print(f" T={T}")
    for row in r['rows']: print(f"     Dw={row[0]:.4f}  Dt={row[0]/r['v']:10.1f}  runs={row[1]:4.0f}  len2={row[3]:6.2f}   mass-weighted {row[4]:6.2f}   (gap<=1: {row[8]:6.2f})")
def interp(T,x,col,key):   # key: 'Dw' or 'Dt'
    r=res[T]['rows']; xs=r[:,0] if key=='Dw' else r[:,0]/res[T]['v']
    if not (xs[0]<=x<=xs[-1]): return np.nan
    return np.exp(np.interp(np.log(x),np.log(xs),np.log(r[:,col])))
print("\nat fixed window in well displacement Dw (same mean advance per site):")
for Dw in (0.0146,0.03,0.06,0.12):
    vals=[(T,interp(T,Dw,3,'Dw')) for T in res]; print(f"   Dw={Dw}: "+"  ".join(f"T={T}: {x:.2f}" for T,x in vals))
print("at fixed window in time Dt:")
for Dt in (100,300,1000,3000):
    vals=[(T,interp(T,Dt,3,'Dt')) for T in res]; print(f"   Dt={Dt}: "+"  ".join(f"T={T}: {x:.2f}" for T,x in vals))
print("\nlocal exponents x in length ~ T^-x between the three lowest temperatures (time-scale separation holds only there):")
for key,xs in (('Dw',(0.0146,0.03,0.06)),('Dt',(1000,3000))):
    for x in xs:
        a=[interp(T,x,3,key) for T in (0.006,0.007,0.008)]
        if np.all(np.isfinite(a)): print(f"   fixed {key}={x}: lengths {a[0]:.2f} {a[1]:.2f} {a[2]:.2f}   x(0.006/0.008) = {np.log(a[0]/a[2])/np.log(0.008/0.006):.2f}")

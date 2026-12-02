# Break-up of zero-temperature avalanches under a threshold raise delta: stops before the largest piece, against extent, at fixed degree of break-up.
# Criterion (new_proposals.md 1.4): power a of rho ~ extent^a at fixed mean mass outside the largest piece (0.3 and 0.5), extents 350 to 5000, errors from seeds.
import numpy as np, glob, sys, re
ND=8; dels=10.0**(-4+0.5*np.arange(ND)); NF=5+6*ND
runs={}
for f in sorted(glob.glob("z_m*_s*.sum")):
    mm=re.match(r"z_m([0-9e.-]+)_s(\d+)\.sum",f); m2=float(mm.group(1)); sd=int(mm.group(2))
    h=open(f).read().split("\n")[0].split(); d={h[i]:float(h[i+1]) for i in range(0,len(h),2)}
    av=np.fromfile(f[:-4]+".av").reshape(-1,NF); d["av"]=av[av[:,3]<=d["N"]/4]; runs[(m2,sd)]=d
seeds=sorted({k[1] for k in runs}); m2s=sorted({k[0] for k in runs},reverse=True)
print("runs:"," ".join(f"m2={k[0]:g}/seed{k[1]}:{len(d['av'])}av" for k,d in sorted(runs.items())))
edges=2.0**np.arange(6,13)      # 64 ... 4096
names=["cuts","rho_mass","R_before","cuts_before","rho_inside"]; cols=[6,7,8,9,10]
def table(av):
    T=[]
    for a,b in zip(edges[:-1],edges[1:]):
        m=(av[:,3]>=a)&(av[:,3]<b)
        if m.sum()<40: T.append(None); continue
        row=dict(l=np.exp(np.log(av[m,3]).mean()),n=int(m.sum()),out=np.array([(1-av[m,5+6*k]).mean() for k in range(ND)]))
        for nm,cc in zip(names,cols): row[nm]=np.array([av[m,cc+6*k].mean() for k in range(ND)])
        T.append(row)
    return T
def at_level(row,lev):   # interpolate in delta (log) to a fixed mean mass outside the largest piece
    o=row["out"]
    if not (o[0]<lev<o[-1]): return None
    res={"delta":np.exp(np.interp(lev,o,np.log(dels)))}
    for nm in names: res[nm]=np.exp(np.interp(lev,o,np.log(np.maximum(row[nm],1e-9))))
    return res
def powers(T,lev,lmin=350):
    L=[];V={nm:[] for nm in names+["delta"]}
    for row in T:
        if row is None or row["l"]<lmin: continue
        r=at_level(row,lev)
        if r is None: continue
        L.append(row["l"]); [V[nm].append(r[nm]) for nm in V]
    if len(L)<3: return None
    return {nm:np.polyfit(np.log(L),np.log(V[nm]),1)[0] for nm in V}, L, V
def report(title,groups):
    print("\n"+"="*8,title)
    allT=[table(np.concatenate(g)) for g in groups]; pooled=table(np.concatenate([x for g in groups for x in g]))
    for lev in (0.1,0.3,0.5):
        print(f"\n-- mean mass outside the largest piece = {lev}:   values pooled over seeds, by extent bin (number of avalanches)")
        hdr="   quantity       "+"".join(f"{row['l']:8.0f}({row['n']:5d})" for row in pooled if row is not None); print(hdr)
        for nm in ["delta"]+names:
            line=f"   {nm:14s} "
            for row in pooled:
                if row is None: continue
                r=at_level(row,lev); line+=(f"{r[nm]:15.4g}" if r else "             --")
            print(line)
        P=[powers(T,lev) for T in allT]; P=[p for p in P if p]
        if len(P)>=2:
            print(f"   powers against extent, extents >= 350, per seed -> mean +- s.e. ({len(P)} seeds; bins used: {[round(x) for x in P[0][1]]})")
            for nm in ["delta"]+names:
                v=np.array([p[0][nm] for p in P]); print(f"      {nm:14s} {v.mean():+.3f} +- {v.std(ddof=1)/np.sqrt(len(v)):.3f}    ({' '.join(f'{x:+.2f}' for x in v)})")
        pp=powers(pooled,lev)
        if pp: print("   powers from the pooled table: "+"  ".join(f"{nm} {pp[0][nm]:+.3f}" for nm in ["delta"]+names))
report("all curvatures pooled (as in ana0.py)",[[runs[(m,s)]["av"] for m in m2s if (m,s) in runs] for s in seeds])
for m in m2s:
    g=[[runs[(m,s)]["av"]] for s in seeds if (m,s) in runs]
    if g: report(f"m2 = {m:g} alone (L_m = {np.sqrt(0.5/m):.0f})",g)

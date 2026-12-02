# Two-width clock runs: does the two-history spread of avalanches change when the number of weighty near-threshold stops is multiplied?
# r = D2 / (2*slope*2 ln2*s), q = overlap, g = s/u_m  (definitions of archive ana1.py); slope and u_m from the zero-temperature run on the same window.
import glob, re, numpy as np, sys
def rd(fn):
    h=open(fn).readline().split(); return {h[i]:float(h[i+1]) for i in range(0,len(h)-1,2)}
out={}
for tag in ("A","B"):
    for sd in (1,2,3):
        try: z=rd(f"z_{tag}_s{sd}.sum")
        except Exception: continue
        slope=z["sumS2"]/(2*z["W"]); um=z["varY"]/slope
        for lam in (1,10,50,150):
            try: d=rd(f"r_{tag}_s{sd}_l{lam}.cl")
            except Exception: continue
            s=d["sig"]/d["th"]; g=s/um; r=d["D2"]/(2*slope*2*np.log(2)*s); q=(d["varYA"]+d["varYB"]-d["D2"])/(2*np.sqrt(d["varYA"]*d["varYB"]))
            out[(tag,sd,lam)]=dict(g=g,r=r,q=q,D2=d["D2"],mY=0.5*(d["meanYA"]+d["meanYB"]),vr=0.5*(d["varYA"]+d["varYB"])/z["varY"],Lm=np.sqrt(d["c"]/d["m2"]),N=d["N"],sig=d["sig"],hops=d["hopsA"])
for tag in ("A","B"):
    ks=[k for k in out if k[0]==tag]
    if not ks: continue
    o=out[ks[0]]; p0=7.0
    print(f"set {tag}: N={o['N']:.0f}  L_m={o['Lm']:.1f}  sigma={o['sig']:g}   count of stops within sigma in a block avalanche, p0*sigma*L_m = {p0*o['sig']*o['Lm']:.2f} (p0=7 from the archive)")
    print("   lam   weight factor   seeds   g        r (mean, each seed)                 1-q (mean, each seed)             D2/D2(lam=1)      shift of mean lag / s")
    base=None
    for lam in (1,10,50,150):
        v=[out[(tag,sd,lam)] for sd in (1,2,3) if (tag,sd,lam) in out]
        if not v: continue
        r=np.array([x['r'] for x in v]); q=np.array([1-x['q'] for x in v]); D=np.array([x['D2'] for x in v]); g=np.mean([x['g'] for x in v])
        if lam==1: base={sd:out[(tag,sd,1)] for sd in (1,2,3) if (tag,sd,1) in out}
        rat=[out[(tag,sd,lam)]['D2']/base[sd]['D2'] for sd in (1,2,3) if (tag,sd,lam) in out and sd in base]
        sh=[(out[(tag,sd,lam)]['mY']-base[sd]['mY'])/(out[(tag,sd,lam)]['sig']/0.5*0+ (o['sig']/(1.0))) for sd in (1,2,3) if (tag,sd,lam) in out and sd in base]
        wf=(1-np.exp(-1))+np.exp(-1)*lam
        print(f"   {lam:4d}   {wf:8.1f}       {len(v)}     {g:.3f}   {r.mean():.3f}  ("+" ".join(f"{x:.3f}" for x in r)+f")      {q.mean():.4f}  ("+" ".join(f"{x:.4f}" for x in q)+f")     "+" ".join(f"{x:.3f}" for x in rat))

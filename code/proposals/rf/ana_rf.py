# Table of nucleus statistics for the random-field runs; same quantities as code/droplet/ana2.py plus the friction weight.
import numpy as np, sys, os
def load(fn,W,dl=0.2,skip=0.1):
    rows=[l.split() for l in open(fn)]; rows=[r for r in rows if len(r)==4+W+3]; rows=rows[int(skip*len(rows)):]
    act=np.array([int(r[0]) for r in rows]); d=np.array([[int(x) for x in r[4:4+W]] for r in rows])*dl
    S=np.array([float(r[4+W]) for r in rows]); nm=np.array([int(r[6+W]) for r in rows]); return act,d,S,nm
def stats(fn,W):
    act,d,S,nm=load(fn,W); a=act==1; da=d[a]; Sd=da.sum(1); Sa=S[a]; n10=(da>=0.1*Sd[:,None]).sum(1)
    rng=np.random.default_rng(1); sl=np.polyfit(np.log(Sa),np.log(Sd),1)[0]
    bs=[np.polyfit(np.log(Sa[i]),np.log(Sd[i]),1)[0] for i in (rng.integers(0,len(Sa),len(Sa)) for _ in range(200))]
    q=np.quantile(Sa,[0.5,0.9]); 
    return dict(n=int(a.sum()),share=Sa.sum()/S.sum(),m=Sd.mean(),se=Sd.std()/np.sqrt(len(Sd)),inv=(1/Sd).mean(),invS=(Sa/Sd).sum()/Sa.sum(),
                n10=n10.mean(),p=[(n10>=k).mean() for k in (2,3,4)],sl=sl,sle=np.std(bs),lo=Sd[Sa<=q[0]].mean(),hi=Sd[Sa>q[1]].mean(),mS=Sa.mean(),q95=np.quantile(Sd,0.95),sites=nm[a].mean())
runs=[("rf_N1.out",1,"c=0.2 N=1"),("rf_N2.out",2,"c=0.2 N=2"),("rf_N3.out",3,"c=0.2 N=3"),("rf_N4.out",4,"c=0.2 N=4"),("rf_N6.out",6,"c=0.2 N=6"),
      ("rf_N16_W5.out",5,"c=0.2 N=16 W=5"),("rf_N32_W5.out",5,"c=0.2 N=32 W=5"),("rf_m005_N16_W5.out",5,"c=0.2 N=16 W=5 m2=0.005"),("rf_c4_N4.out",4,"c=0.4 N=4"),("rf_c4_N16_W5.out",5,"c=0.4 N=16 W=5")]
print("random-field ring (independent force per grid cell, r.m.s. 1.58, grid 0.2, Gamma=1): activated triggers")
print("%-26s %6s %6s %13s %6s %7s %8s %5s %20s %14s %13s %7s %6s"%("run","n_act","share","mean S_dd","95%","<1/S>","<1/S>_S","n10","P(n10>=2,3,4)","dlnSdd/dlnS","Sdd lo50/hi10","<S>","sites"))
for fn,W,lab in runs:
    if not os.path.exists(fn) or os.path.getsize(fn)==0: continue
    try: o=stats(fn,W)
    except Exception as e: print(lab,"failed",e); continue
    print("%-26s %6d %6.3f %6.3f+-%.3f %6.2f %7.3f %8.3f %5.2f %20s %6.3f+-%.3f %6.2f/%5.2f %7.1f %6.2f"%(lab,o['n'],o['share'],o['m'],o['se'],o['q95'],o['inv'],o['invS'],o['n10'],
          " ".join("%.4f"%x for x in o['p']),o['sl'],o['sle'],o['lo'],o['hi'],o['mS'],o['sites']))

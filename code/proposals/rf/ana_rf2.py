# nucleus volume against avalanche size, binned, for the random-field runs and (for comparison) the stored Brownian runs
import numpy as np, os
def load(fn,W,dl=0.2,skip=0.1):
    rows=[l.split() for l in open(fn)]; rows=[r for r in rows if len(r)==4+W+3]; rows=rows[int(skip*len(rows)):]
    a=np.array([int(r[0]) for r in rows])==1; d=np.array([[int(x) for x in r[4:4+W]] for r in rows])*dl; S=np.array([float(r[4+W]) for r in rows]); return d[a].sum(1),S[a]
B="/home/claude/archive/code/droplet/runs/"
runs=[("rf_N6.out",6,"RF c=0.2 N=6"),("rf_N16_W5.out",5,"RF c=0.2 N=16 W=5"),("rf_N32_W5.out",5,"RF c=0.2 N=32 W=5"),("rf_m005_N16_W5.out",5,"RF c=0.2 N=16 W=5 m2=0.005"),("rf_c4_N4.out",4,"RF c=0.4 N=4"),("rf_c4_N16_W5.out",5,"RF c=0.4 N=16 W=5"),
      (B+"rA_N16_W5.out",5,"Brownian c=0.2 N=16 W=5"),(B+"rA_N32_W5.out",5,"Brownian c=0.2 N=32 W=5"),(B+"rB_m005_N16_W5.out",5,"Brownian c=0.2 N=16 W=5 m2=0.005")]
print("mean activation volume by avalanche size, in units of the mean activation volume m of the run;  x = S/m")
print("%-30s %6s %6s | %-13s %-13s %-13s %-13s %-13s | slope for x>10"%("run","n","m","x<3","3-10","10-30","30-100",">100"))
for fn,W,lab in runs:
    if not os.path.exists(fn) or os.path.getsize(fn)==0: continue
    Sd,S=load(fn,W); m=Sd.mean(); x=S/m; line="%-30s %6d %6.3f |"%(lab,len(Sd),m)
    for lo,hi in ((0,3),(3,10),(10,30),(30,100),(100,1e9)):
        k=(x>=lo)&(x<hi); line+=(" %5.3f+-%.3f(%4d)"%(Sd[k].mean()/m,Sd[k].std()/m/np.sqrt(k.sum()),k.sum()) if k.sum()>20 else "      --         ")
    k=x>10
    if k.sum()>50:
        rng=np.random.default_rng(2); sl=np.polyfit(np.log(S[k]),np.log(Sd[k]),1)[0]; idx=np.where(k)[0]
        bs=[np.polyfit(np.log(S[i]),np.log(Sd[i]),1)[0] for i in (rng.choice(idx,len(idx)) for _ in range(200))]; line+=" | %+.3f+-%.3f (n=%d)"%(sl,np.std(bs),k.sum())
    print(line)
print("growth of the nucleus as (extent)^0.57 with S ~ extent^(1+zeta), zeta=1.25: slope 0.25 in S")

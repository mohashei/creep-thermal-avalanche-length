# Friction sum phi = sum_act S/S_dd / total advance, against the well strength, for the multi-scale search (random field).
# usage: python3 ana_ms.py  file:N:c:m2:label ...
import numpy as np, sys, os
def load(fn,skip=0.1):
    R=[l.split() for l in open(fn)]; R=[r for r in R if len(r)==10]; R=R[int(skip*len(R)):]; return np.array([[float(x) for x in r] for r in R])
def stats(X,N,nb=20):
    a=X[:,0]==1; S=X[:,8]; Sd=X[:,3]; n=len(S)
    def q(idx):
        aa=a[idx]; s=S[idx]; sd=Sd[idx]; tot=s.sum(); return np.array([(s[aa]/sd[aa]).sum()/tot, s[aa].sum()/tot, (s[aa]/sd[aa]).sum()/s[aa].sum(), sd[aa].mean(), (1/sd[aa]).mean()])
    full=q(np.arange(n)); blocks=np.array_split(np.arange(n),nb); rng=np.random.default_rng(3)
    bs=np.array([q(np.concatenate([blocks[j] for j in rng.integers(0,nb,nb)])) for _ in range(300)])
    sa=S[a]; sda=Sd[a]; o=np.argsort(sa); cs=np.cumsum(sa[o])/sa.sum(); big=o[cs>0.5]; small=o[cs<=0.5]
    return full,bs.std(0),dict(n=n,n_act=int(a.sum()),meanS=sa.mean(),part=X[a,5].mean(),span=X[a,6].mean(),p95=np.quantile(X[a,6],0.95),big=(sa[big]/sda[big]).sum()/sa[big].sum(),small=(sa[small]/sda[small]).sum()/sa[small].sum(),
                               adv=S.sum()/(N*(X[-1,1]-X[0,1])),scales={int(b):int((X[a,2]==b).sum()) for b in sorted(set(X[a,2]))},sizes=(sa,sda))
print("   label                      m2        L_m   ring  events  n_act   <S>    span  (95%)  particip.  <S_dd>        share    <1/S_dd>_S       phi              larger/smaller half   advance   trigger scales")
rows=[]
for arg in sys.argv[1:]:
    fn,N,c,m2,lab=arg.split(":"); N=int(N); c=float(c); m2=float(m2)
    if not os.path.exists(fn) or os.path.getsize(fn)<2000: continue
    X=load(fn); f,e,x=stats(X,N); Lm=np.sqrt(c/m2); rows.append((lab,c,Lm,f[0],e[0],x))
    print(f"   {lab:24s} {m2:<9g} {Lm:5.1f}  {N:4d}  {x['n']:6d} {x['n_act']:6d} {x['meanS']:7.1f}  {x['span']:4.2f}  ({x['p95']:.0f})    {x['part']:4.2f}    {f[3]:.3f}+-{e[3]:.3f}   {f[1]:.3f}   {f[2]:.4f}+-{e[2]:.4f}   {f[0]:.4f}+-{e[0]:.4f}    {x['big']:.3f} / {x['small']:.3f}       {x['adv']:.3f}    {x['scales']}")
for c in sorted({r[1] for r in rows}):
    rr=[r for r in rows if r[1]==c and r[0].startswith("scan")]
    if len(rr)>=3:
        L=np.array([r[2] for r in rr]); ph=np.array([r[3] for r in rr]); er=np.array([r[4] for r in rr]); o=np.argsort(L); L,ph,er=L[o],ph[o],er[o]
        print(f"\n   c={c}: phi against L_m: "+"  ".join(f"{l:.1f}: {p:.3f}+-{e:.3f}" for l,p,e in zip(L,ph,er)))
        print(f"      last/first {ph[-1]/ph[0]:.2f} (L^-0.57: {(L[-1]/L[0])**-0.57:.2f});  last/second-last {ph[-1]/ph[-2]:.2f}+-{ph[-1]/ph[-2]*np.hypot(er[-1]/ph[-1],er[-2]/ph[-2]):.2f} (L^-0.57: {(L[-1]/L[-2])**-0.57:.2f});  last/third-last {ph[-1]/ph[-3]:.2f}+-{ph[-1]/ph[-3]*np.hypot(er[-1]/ph[-1],er[-3]/ph[-3]):.2f} (L^-0.57: {(L[-1]/L[-3])**-0.57:.2f})")
        # activation volume against avalanche size, pooled over the two weakest wells
        sa=np.concatenate([r[5]['sizes'][0] for r in rr if r[2]>=L[-2]-1e-9]); sd=np.concatenate([r[5]['sizes'][1] for r in rr if r[2]>=L[-2]-1e-9]); m=sd.mean(); x=sa/m
        line="      mean S_dd by avalanche size (two weakest wells), in units of the mean; x=S/<S_dd>: "
        for lo,hi in ((0,3),(3,10),(10,30),(30,100),(100,300),(300,1e9)):
            k=(x>=lo)&(x<hi)
            if k.sum()>30: line+=f" [{lo}-{hi if hi<1e8 else 'up'}: {sd[k].mean()/m:.3f}+-{sd[k].std()/m/np.sqrt(k.sum()):.3f} ({k.sum()})]"
        print(line)

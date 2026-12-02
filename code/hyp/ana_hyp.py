# Direct test of hypothesis (H) of proposals_worked.md 2.2 with the exact rule (ring, grid 0.2, Gamma=1 unless stated).
#   phi = (1/N W) sum over activated events of S/S_dd  =  -df/dGamma   (the friction identity; exact for the rule)
# Part B: phi against the well strength m2 at fixed Gamma.   Part A: f(G1)-f(G2) against the integral of phi over Gamma, same disorder.
import numpy as np, os, sys, glob
dl=0.2; c=0.2
def rd(fn,W,skip=0.1):
    R=[l.split() for l in open(fn)]; nc=max(set(len(r) for r in R),key=[len(r) for r in R].count); R=[r for r in R if len(r)==nc]
    ext=nc-(4+W+3)                       # 0 for droplet2 files, 2 for droplet3 files
    act=np.array([int(r[0]) for r in R]); w=np.array([float(r[1]) for r in R]); Sdd=np.array([sum(int(x) for x in r[4:4+W]) for r in R])*dl; S=np.array([float(r[4+W]) for r in R])
    I=np.array([float(r[7+W]) for r in R]) if ext>=2 else None; ub=np.array([float(r[8+W]) for r in R]) if ext>=2 else None
    k=int(skip*len(R)); return dict(act=act[k:],w=w[k:],Sdd=Sdd[k:],S=S[k:],I=None if I is None else I[k:],ub=None if ub is None else ub[k:])
def stats(d,N,nb=20):
    a=d["act"]==1; S=d["S"]; Sd=d["Sdd"]; n=len(S)
    def q(idx):
        aa=a[idx]; s=S[idx]; sd=Sd[idx]; tot=s.sum()
        return np.array([(s[aa]/sd[aa]).sum()/tot, s[aa].sum()/tot, (s[aa]/sd[aa]).sum()/s[aa].sum(), (1/sd[aa]).mean(), sd[aa].mean()])
    full=q(np.arange(n)); blocks=np.array_split(np.arange(n),nb); rng=np.random.default_rng(3)
    bs=np.array([q(np.concatenate([blocks[j] for j in rng.integers(0,nb,nb)])) for _ in range(300)])
    # half of the activated motion is carried by avalanches above S_half: the weighted mean of 1/S_dd among those
    sa=S[a]; sda=Sd[a]; o=np.argsort(sa); cs=np.cumsum(sa[o])/sa.sum(); big=o[cs>0.5]; small=o[cs<=0.5]
    return full,bs.std(0),dict(n_act=int(a.sum()),meanS=sa.mean(),Shalf=sa[big].min() if len(big) else np.nan,inv_big=(sa[big]/sda[big]).sum()/sa[big].sum(),inv_small=(sa[small]/sda[small]).sum()/sa[small].sum(),
                               adv=S.sum()/(N*(d["w"][-1]-d["w"][0])))
print("== Part B: the friction sum against the well strength, resolution Gamma=1, c=0.2")
print("   phi = sum_act S/S_dd / total advance;  share = part of the advance in activated avalanches;  <1/S_dd>_S = S-weighted over activated;  errors: block bootstrap (20 blocks)")
RF="/home/claude/work/rf/"; BR="/home/claude/archive/code/droplet/runs/"
sets={"random field (independent force per grid cell, r.m.s. 1.58)":[(0.08,32,5,"B_rf_m0.08.out"),(0.04,32,5,"B_rf_m0.04.out"),(0.02,32,5,RF+"rf_N32_W5.out"),(0.02,16,5,RF+"rf_N16_W5.out"),(0.01,32,5,"B_rf_m0.01.out"),(0.005,32,5,"B_rf_m0.005.out"),(0.005,16,5,RF+"rf_m005_N16_W5.out"),(0.0025,32,5,"B_rf_m0.0025.out")],
      "Brownian force":[(0.08,32,5,"B_br_m0.08.out"),(0.04,32,5,"B_br_m0.04.out"),(0.02,32,5,BR+"rA_N32_W5.out"),(0.02,16,5,BR+"rA_N16_W5.out"),(0.01,32,5,"B_br_m0.01.out"),(0.005,16,5,BR+"rB_m005_N16_W5.out")]}
for name,L in sets.items():
    print(f"\n-- {name}")
    print("   m2      L_m   ring  n_act   <S>     phi              share    <1/S_dd>_S        <1/S_dd>       <S_dd>      larger half / smaller half of the motion: <1/S_dd>_S   (S_half)   advance check")
    ref=None; rows=[]
    for m2,N,W,fn in L:
        if not os.path.exists(fn) or os.path.getsize(fn)<1000: continue
        d=rd(fn,W); f,e,x=stats(d,N); Lm=np.sqrt(c/m2); rows.append((Lm,f[0],e[0],N))
        print(f"   {m2:<7g} {Lm:4.1f}   {N:3d}  {x['n_act']:6d} {x['meanS']:7.1f}   {f[0]:.4f}+-{e[0]:.4f}   {f[1]:.3f}   {f[2]:.4f}+-{e[2]:.4f}   {f[3]:.4f}+-{e[3]:.4f}  {f[4]:.3f}+-{e[4]:.3f}      {x['inv_big']:.4f} / {x['inv_small']:.4f}   ({x['Shalf']:.0f})    {x['adv']:.4f}")
    r32=[r for r in rows if r[3]==32]
    if len(r32)>=3:
        Lx=np.array([r[0] for r in r32]); ph=np.array([r[1] for r in r32]); er=np.array([r[2] for r in r32]); p=np.polyfit(np.log(Lx),np.log(ph),1,w=ph/er)
        print(f"   ring 32: power of phi against L_m over L_m = {Lx.min():.1f} to {Lx.max():.1f}: {p[0]:+.3f};  ratio last/first {ph[np.argmax(Lx)]/ph[np.argmin(Lx)]:.2f}   (growth of nuclei as L^0.57 would give power -0.57, ratio {(Lx.max()/Lx.min())**-0.57:.2f})")
# ---- Part A
def partA(tag,files,N=16,W=4,m2=0.02):
    D={}
    for G,fn in files:
        if os.path.exists(fn) and os.path.getsize(fn)>1000: D[G]=rd(fn,W,skip=0.0)
    if len(D)<3: return
    wmin=max(d["w"][len(d["w"])//10] for d in D.values()); wmax=min(d["w"].max() for d in D.values())-5
    def Iat(d,wq):
        i=np.searchsorted(d["w"],wq); return d["I"][i]-0.5*((d["w"][i]-d["ub"][i])**2-(wq-d["ub"][i])**2)
    Gs=sorted(D); f={G:m2*(Iat(D[G],wmax)-Iat(D[G],wmin))/(wmax-wmin) for G in Gs}; phi={}
    for G in Gs:
        d=D[G]; k=(d["act"]==1)&(d["w"]>wmin)&(d["w"]<wmax); phi[G]=np.sum(d["S"][k]/d["Sdd"][k])/(N*(wmax-wmin))
    print(f"\n-- {tag}: ring {N}, window {W}, m2={m2}, same disorder; common range of well positions {wmin:.0f} to {wmax:.0f}")
    print("   Gamma     force per site    phi = friction sum     activated events in range")
    for G in Gs: print(f"   {G:5.3f}    {f[G]:.6f}        {phi[G]:.5f}              {int(((D[G]['act']==1)&(D[G]['w']>wmin)&(D[G]['w']<wmax)).sum())}")
    if len(Gs)==5:
        h=Gs[1]-Gs[0]; simp=h/3*(phi[Gs[0]]+4*phi[Gs[1]]+2*phi[Gs[2]]+4*phi[Gs[3]]+phi[Gs[4]]); trap=sum(0.5*(phi[a]+phi[b])*(b-a) for a,b in zip(Gs[:-1],Gs[1:]))
        df=f[Gs[0]]-f[Gs[-1]]; print(f"   f({Gs[0]})-f({Gs[-1]}) = {df:.6f};  integral of phi: Simpson {simp:.6f}, trapezoid {trap:.6f};  ratio force difference / integral = {df/simp:.4f}")
        for a,b in zip(Gs[:-1],Gs[1:]): print(f"      interval {a}-{b}: force difference {f[a]-f[b]:.6f}, mean of phi at the ends x width {0.5*(phi[a]+phi[b])*(b-a):.6f}, ratio {(f[a]-f[b])/(0.5*(phi[a]+phi[b])*(b-a)):.4f}")
print("\n== Part A: the difference of forces at two resolutions against the integral of the friction sum")
partA("Brownian force",[(0.8,"A_br_G0.8.out"),(0.9,"A_br_G0.9.out"),(1.0,"/home/claude/archive/code/alltools/runs/tr_a.out"),(1.1,"A_br_G1.1.out"),(1.2,"A_br_G1.2.out")])
partA("random field",[(0.8,"A_rf_G0.8.out"),(0.9,"A_rf_G0.9.out"),(1.0,"A_rf_G1.0.out"),(1.1,"A_rf_G1.1.out"),(1.2,"A_rf_G1.2.out")])
partA("random field, weaker well",[(0.8,"C_rf_m005_G0.8.out"),(0.9,"C_rf_m005_G0.9.out"),(1.0,"C_rf_m005_G1.0.out"),(1.1,"C_rf_m005_G1.1.out"),(1.2,"C_rf_m005_G1.2.out")],m2=0.005)

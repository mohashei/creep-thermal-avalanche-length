# Friction at matched well speed (decade pairs) against scale; stored fixed-rdot comparison; other disorder seeds; T=0.012.
import numpy as np, sys, glob
def read(fns):
    R={}
    for fn in fns:
        for l in open(fn):
            h=l.split()
            if len(h)<27 or h[0]!="N": continue
            N=int(h[1]); m2=float(h[3]); T=float(h[7]); rdot=float(h[9]); Y=np.array([float(x) for x in h[13:17]]); th=float(h[24]); ev=float(h[18]); fw=float(h[20]); bk=float(h[22])
            R[(fn if "seed" in fn else "s11", T, m2, round(np.log10(rdot/th),3))]=dict(f=m2*(1-th)*(-Y), v=rdot/th, L=np.sqrt(2/m2), waste=(ev-(fw-bk))/max(fw-bk,1))
    return R
R=read(["/home/claude/archive/code/cusp/kmc_runs.out","runs_T008.out","runs_Tscan.out","runs_T012.out"])
def table(T,pairs,Ls):
    print(f"\nT={T}: friction F = [f(10v)-f(v)]/ln 10 at matched well speed, x1000 (block s.e.); in brackets the mean force of the pair")
    print("   pair of speeds        "+"".join(f"   L_m={L:<5.0f}          " for L in Ls))
    out={}
    for lo,hi in pairs:
        line=f" {10**lo:8.2e},{10**hi:8.2e}  "
        for L in Ls:
            a=[r for k,r in R.items() if k[0]=="s11" and k[1]==T and abs(r["L"]-L)<1 and abs(k[3]-lo)<3e-3]; b=[r for k,r in R.items() if k[0]=="s11" and k[1]==T and abs(r["L"]-L)<1 and abs(k[3]-hi)<3e-3]
            if a and b:
                Fb=(b[0]["f"]-a[0]["f"])/np.log(b[0]["v"]/a[0]["v"]); out[(lo,L)]=(Fb.mean(),Fb.std(ddof=1)/2,(a[0]["f"].mean()+b[0]["f"].mean())/2)
                line+=f" {1e3*Fb.mean():6.2f}+-{1e3*Fb.std(ddof=1)/2:4.2f} [{out[(lo,L)][2]:.3f}] "
            else: line+="          --             "
        print(line)
    for lo,hi in pairs:
        have=[L for L in Ls if (lo,L) in out and L>=9]
        if len(have)>=3:
            x=np.log(have); y=np.log([out[(lo,L)][0] for L in have]); w=[out[(lo,L)][0]/out[(lo,L)][1] for L in have]
            print(f"   pair {10**lo:8.2e}: power of F against L_m over L_m={have[0]:.0f}..{have[-1]:.0f}: {np.polyfit(x,y,1,w=w)[0]:+.3f};  ratio largest/smallest scale {out[(lo,have[-1])][0]/out[(lo,have[0])][0]:.2f}  (L^-0.57 would give {(have[-1]/have[0])**-0.57:.2f})")
    return out
vs=sorted({k[3] for k in R if k[1]==0.008 and k[0]=="s11"})
print("speeds at T=0.008 (log10 v):",vs)
o8=table(0.008,[(vs[0],vs[2]),(vs[1],vs[4]),(vs[3],vs[6]),(vs[5],vs[7])],[5.0,10.0,20.0,40.0,81.6,163.3])
v12=sorted({k[3] for k in R if k[1]==0.012 and k[0]=="s11"}); print("\nspeeds at T=0.012 (log10 v):",v12)
o12=table(0.012,[(-4.0,-3.0)],[10.0,20.0,40.0,81.6])
print("\nstored runs, fixed rate of fall of margins (the comparison of cusp_numerics.md Sec. 11): F x1000 at L_m=10,20,40,82")
for T,rd in ((0.008,(1e-7,1e-6)),(0.012,(3e-8,3e-7))):
    line=f" T={T}: "
    for m2 in (0.02,0.005,0.00125,3e-4):
        th=m2/(1+m2); a=R[("s11",T,m2,round(np.log10(rd[0]/th),3))]; b=R[("s11",T,m2,round(np.log10(rd[1]/th),3))]; Fb=(b["f"]-a["f"])/np.log(10)
        line+=f" {1e3*Fb.mean():6.2f}+-{1e3*Fb.std(ddof=1)/2:4.2f} [f={a['f'].mean():.3f}] "
    print(line)
print("\ndecomposition of the rise of the force from L_m=10 to 82 at fixed rate of fall of margins, T=0.008 (slow runs):")
f10=R[("s11",0.008,0.02,vs[0])]["f"].mean(); f10b=R[("s11",0.008,0.02,vs[5])]["f"].mean(); f82=R[("s11",0.008,3e-4,vs[5])]["f"].mean()
print(f"  f(L=10,v=5.1e-6)={f10:.4f}; f(L=10,v=3.3e-4)={f10b:.4f}; f(L=82,v=3.3e-4)={f82:.4f}: total rise {f82-f10:.4f} = speed at fixed scale {f10b-f10:.4f} ({100*(f10b-f10)/(f82-f10):.0f} %) + scale at fixed speed {f82-f10b:.4f}")
print("\nthree disorder realisations, T=0.008, pair of speeds 3.33e-4, 3.33e-3: F x1000 (block s.e.) [force at the slower speed], L_m=10,20,40,82")
import collections
runs=collections.defaultdict(dict)
def add(fn,sd=None):
    for l in open(fn):
        h=l.split()
        if len(h)<27 or h[0]!="N" or float(h[7])!=0.008: continue
        m2=float(h[3]); th=float(h[24]); v=float(h[9])/th; f=m2*(1-th)*(-np.array([float(x) for x in h[13:17]]))
        key=sd if sd else None
        runs[(SEED[0],m2)][round(np.log10(v),2)]=(f,v)
SEED=[11]; add("/home/claude/archive/code/cusp/kmc_runs.out"); add("runs_T008.out")
lines=open("runs_seed.out").read().splitlines()
for sd in (12,13):
    SEED[0]=sd; open("_tmp.out","w").write("\n".join(l for l in lines if True)+"\n")
tmp=collections.defaultdict(dict)
# the seed is not printed by kmc; runs_seed.out was written by one process at a time in job order: first 8 lines seed 12, last 8 seed 13
for j,l in enumerate(lines):
    h=l.split(); m2=float(h[3]); th=float(h[24]); v=float(h[9])/th; f=m2*(1-th)*(-np.array([float(x) for x in h[13:17]]))
    runs[(12 if j<8 else 13,m2)][round(np.log10(v),2)]=(f,v)
for sd in (11,12,13):
    line=f" seed {sd}: "; Fs=[]
    for m2 in (0.02,0.005,0.00125,3e-4):
        d=runs[(sd,m2)]; a=d[-3.48]; b=d[-2.48]; Fb=(b[0]-a[0])/np.log(b[1]/a[1]); Fs.append(Fb.mean()); line+=f" {1e3*Fb.mean():6.2f}+-{1e3*Fb.std(ddof=1)/2:4.2f} [{a[0].mean():.4f}] "
    print(line+f"  ratio L=82/L=10: {Fs[3]/Fs[0]:.2f}")

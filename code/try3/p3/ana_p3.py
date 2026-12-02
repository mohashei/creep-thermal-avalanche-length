# Langevin ring: displacement A of the trace against the exact zero-temperature trace, as in code/cusp/ana1.py, for each time step.
# Prediction to test (new_proposals.md 3.1):  U/T = ln(1/(th v)) + (1/2) ln(T/(2 pi G0)) - ln(eta) + ln(1 - x_U/(kap G0 Da))
# Discrete monitoring of a diffusing coordinate shifts the level by about 0.5826*sqrt(2 T dt/eta) (the standard continuity correction).
import numpy as np, glob, os, re, sys
m2=0.01; kap=1.0; c=0.5; th=m2/(kap+m2); b=kap+m2+2*c; G0=1/np.sqrt(b*b-4*c*c)
z=np.fromfile(sys.argv[1] if len(sys.argv)>1 else "z64.tr"); wz=0.25*(np.arange(len(z))+0.5)
def disp(fn):
    y=np.fromfile(fn); wy=0.25*(np.arange(len(y))+0.5); m=(wy>25)&(wy<105); best=(1e9,0,0)
    for A in np.arange(0,45,0.05):
        d=y[m]-np.interp(wy[m]+A,wz,z); sd=d.std()
        if sd<best[0]: best=(sd,A,d.mean())
    return best
def Upred(T,v,corr=0.0):   # solve the level self-consistently
    x=0.1
    for _ in range(50):
        U=T*(np.log(1/(th*v))+0.5*np.log(T/(2*np.pi*G0))+np.log(1-x/(kap*G0*1.0))+corr); x=np.sqrt(2*G0*U)
    return U/T, x
R={}
for fn in sorted(glob.glob("L_T*")):
    mm=re.match(r"L_T([0-9.e-]+)_v([0-9.e-]+)_dt([0-9.]+)_s(\d+)(_N\d+)?$",os.path.basename(fn))
    if not mm: continue
    T,v,dt,sn=float(mm.group(1)),float(mm.group(2)),float(mm.group(3)),int(mm.group(4))
    if mm.group(5): continue
    sd,A1,A2=disp(fn); xU=th*0.5*(A1+A2); R.setdefault((T,v),[]).append((dt,sn,A1,A2,sd,xU,xU**2/(2*G0*T)))
for (T,v),rows in sorted(R.items()):
    up,xp=Upred(T,v)
    print(f"\nT={T:g} v={v:g}:  ln(1/v)={np.log(1/v):.2f};  predicted U/T (leading rate) = {up:.2f}, x_U = {xp:.4f};  stored run of the archive: U/T = {{(1e-3,1e-4):8.08,(1e-3,1e-5):9.82}}".replace("{(1e-3,1e-4):8.08,(1e-3,1e-5):9.82}",str({(1e-3,1e-4):8.08,(1e-3,1e-5):9.82}.get((T,v),'--'))))
    print("   dt     seed  A(shape) A(level)  resid    x_U      U/T     x_U + 0.5826*sqrt(2 T dt)   U/T after that correction")
    for dt,sn,A1,A2,sd,xU,UT in sorted(rows):
        xc=xU+0.5826*np.sqrt(2*T*dt); print(f"   {dt:<6g} {sn}    {A1:6.2f}   {A2:6.2f}   {sd:5.3f}   {xU:.4f}   {UT:5.2f}        {xc:.4f}                 {xc**2/(2*G0*T):5.2f}")
    small=[r for r in rows if r[0]<=0.005]
    if small:
        x=np.mean([r[5] for r in small]); dtm=min(r[0] for r in small); xc=x+0.5826*np.sqrt(2*T*dtm)
        print(f"   steps <= 0.005: x_U = {x:.4f}, U/T = {x**2/(2*G0*T):.2f};  with the asymptotic correction for the smallest step: {xc**2/(2*G0*T):.2f};  leading formula {up:.2f}")
    print(f"   the correction 0.5826*sqrt(2 T dt) is asymptotic for sqrt(2 T dt) << sigma = G0 T/x_U = {G0*T/xp:.4f}, i.e. dt << {(G0*T/xp)**2/(2*T):.4f}")
print("\nslope of U/T against ln(1/v) between v=1e-4 and 1e-5 at each time step (T=1e-3; seed 1):")
for dt in (0.1,0.05,0.02,0.01):
    a=[r for r in R.get((1e-3,1e-4),[]) if r[0]==dt and r[1]==1]; b=[r for r in R.get((1e-3,1e-5),[]) if r[0]==dt and r[1]==1]
    if a and b: print(f"   dt={dt}: {(b[0][6]-a[0][6])/np.log(10):.2f}     (U/T {a[0][6]:.2f} -> {b[0][6]:.2f})")
print("   leading formula: %.2f"%((Upred(1e-3,1e-5)[0]-Upred(1e-3,1e-4)[0])/np.log(10)))

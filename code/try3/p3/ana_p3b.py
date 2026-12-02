# Same T, same time step, same margin rate th*v: the level x_U from the displacement of the Langevin trace, at three curvatures and two ring sizes.
import numpy as np, os
kap=1.0; c=0.5; T=1e-3
def disp(fn,zfn,m2,W):
    th=m2/(1+m2); z=np.fromfile(zfn); wz=0.25*(np.arange(len(z))+0.5); y=np.fromfile(fn); wy=0.25*(np.arange(len(y))+0.5); m=(wy>0.23*W)&(wy<0.95*W); best=(1e9,0,0)
    for xu in np.arange(0.05,0.16,0.0005):
        A=xu/th; d=y[m]-np.interp(wy[m]+A,wz,z); sd=d.std()
        if sd<best[0]: best=(sd,A,d.mean())
    sd,A1,A2=best; b=kap+m2+2*c; G0=1/np.sqrt(b*b-4*c*c); xU=th*0.5*(A1+A2); return A1,A2,sd,y[m].std(),xU,xU**2/(2*G0*T),G0
print("T=1e-3, dt=0.02, th*v=9.90e-7, seed 1.   Reference: ring 64, m2=0.01, dt=0.02: x_U = 0.1005 and 0.0987 (two noise seeds)")
print("  N    m2      L_m    A(shape)  A(level)  resid/rms of trace   x_U      U/T")
for N,m2,W,fn,zfn in ((64,0.01,110,"L_T1e-3_v1e-4_dt0.02_s1","z64.tr"),(64,0.01,110,"L_T1e-3_v1e-4_dt0.02_s2","z64.tr"),(256,0.01,110,"M_N256_m0.01","z256m10.tr"),(128,0.003,365,"M_N128_m0.003","z128m3.tr"),(256,0.001,1100,"M_N256_m0.001","z256m1.tr")):
    if not (os.path.exists(fn) and os.path.exists(zfn)): continue
    A1,A2,sd,rms,xU,UT,G0=disp(fn,zfn,m2,W); print(f" {N:4d}  {m2:<6g} {np.sqrt(c/m2):5.1f}   {A1:7.2f}   {A2:7.2f}     {sd:.3f}/{rms:.3f}       {xU:.4f}   {UT:5.2f}")

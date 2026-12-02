# cuspmargins.py -- zero-temperature cusp chain (ring, parabolic wells joined at cusps), written 28 Nov 2026.
# Checks the prediction: given the positions d_i of the sites in their wells, the forward margins are independent,
# each distributed as the remaining half-spacing given survival.
# Spacing law 'exp': Dmin + exponential(rate lam).  Spacing law 'uni': uniform on [lo, hi].
# usage: python3 -I cuspmargins.py law N kappa c m2 p1 p2 seed nsamp
import sys, numpy as np
law=sys.argv[1]; N=int(sys.argv[2]); kap=float(sys.argv[3]); c=float(sys.argv[4]); m2=float(sys.argv[5])
p1=float(sys.argv[6]); p2=float(sys.argv[7]); seed=int(sys.argv[8]); nsamp=int(sys.argv[9])
rng=np.random.default_rng(seed)
def draw(n=None):
    if law=='exp': return p1+rng.exponential(1.0/p2,n)
    return rng.uniform(p1,p2,n)
q=2*np.pi*np.arange(N)/N; lamq=kap+m2+2*c*(1-np.cos(q)); g=np.real(np.fft.ifft(1.0/lamq))   # G_{0j}
G0=g[0]; r=m2/(kap+m2)
a=np.zeros(N); D=draw(N); w=0.0
ustar=np.real(np.fft.ifft(np.fft.fft(kap*a+m2*w)/lamq))
nhops=0; ntrig=0
def relax():
    global ustar,nhops
    while True:
        x=a+D/2-ustar
        i=int(np.argmin(x))
        if x[i]>0: break
        ustar=ustar+kap*D[i]*np.roll(g,i); a[i]+=D[i]; D[i]=draw(); nhops+=1
relax()
def advance(dw):
    global w,ustar,ntrig
    wend=w+dw
    while True:
        x=a+D/2-ustar; i=int(np.argmin(x)); step=x[i]/r
        if w+step>=wend:
            ustar=ustar+r*(wend-w); w=wend; return
        ustar=ustar+r*step; w+=step
        ntrig+=1
        ustar=ustar+kap*D[i]*np.roll(g,i); a[i]+=D[i]; D[i]=draw(); 
        global nhops; nhops+=1
        relax()
mean_sp=(p1+1/p2) if law=='exp' else 0.5*(p1+p2)
advance(40*mean_sp/r/ (kap/(kap+m2))*0.05 if False else 3.0/r*mean_sp)     # transient: the line advances about three spacings
ntrig=0; nhops=0; w0=w
dws=0.5*mean_sp/r                                    # between samples the line advances about half a spacing
E=[]; Dd=[]; X=[]; SP=[]
for s in range(nsamp):
    advance(dws)
    x=a+D/2-ustar; d=ustar-a
    X.append(x.copy()); Dd.append(d.copy()); SP.append(D.copy())
X=np.array(X); Dd=np.array(Dd); SP=np.array(SP)
W=w-w0
print("law=%s N=%d kappa=%g c=%g m2=%g p=(%g,%g) samples=%d  G0=%.4f  hops per trigger=%.1f"%(law,N,kap,c,m2,p1,p2,nsamp,G0,nhops/max(ntrig,1)))
def corr(u,v): u=u-u.mean(); v=v-v.mean(); return (u*v).mean()/np.sqrt((u*u).mean()*(v*v).mean())
ns=X.size
if law=='exp':
    lam=p2; sh=np.maximum(0.0,p1/2-Dd); e=X-sh
    print("excess margin e = x - max(0, Dmin/2 - d): mean %.4f (predicted %.4f), variance %.5f (predicted %.5f)"%(e.mean(),1/(2*lam),e.var(),1/(4*lam*lam)))
    se=np.sqrt(1/(4*lam*lam)/ns)*np.sqrt(1.0)   # naive standard error; successive samples are not independent
    for t in (0.1,0.25,0.5,1.0):
        print("  share with e > %.2f: %.4f (predicted %.4f)"%(t,(e>t).mean(),np.exp(-2*lam*t)))
    print("correlation of e with d at the same site: %.4f ; of raw margin x with d: %.4f"%(corr(e.ravel(),Dd.ravel()),corr(X.ravel(),Dd.ravel())))
    print("correlation of e between neighbours: %.4f ; second neighbours: %.4f ; of raw margin x between neighbours: %.4f ; of d between neighbours: %.4f"%(corr(e.ravel(),np.roll(e,1,axis=1).ravel()),corr(e.ravel(),np.roll(e,2,axis=1).ravel()),corr(X.ravel(),np.roll(X,1,axis=1).ravel()),corr(Dd.ravel(),np.roll(Dd,1,axis=1).ravel())))
    print("correlation of small-margin indicators (e<0.1) between neighbours: %.4f"%corr((e<0.1).ravel()*1.0,np.roll(e<0.1,1,axis=1).ravel()*1.0))
    exposed=(Dd>=p1/2)
    print("share of sites past the point Dmin/2: %.4f"%exposed.mean())
    print("triggers per site per unit of well advance: measured %.5f ; predicted r*2*lam*share = %.5f"%(ntrig/(N*W),r*2*lam*exposed.mean()))
    print("naive standard error of the mean of e: %.4f (samples at one site are correlated in time; see blocks)"%se)
    # block errors: one block = one sample time (all sites)
    em=e.mean(axis=1); print("mean of e by sample time: %.4f +- %.4f"%(em.mean(),em.std(ddof=1)/np.sqrt(len(em))))
else:
    lo,hi=p1,p2
    # remaining half-spacing given survival: Delta uniform on [max(lo,2d),hi]; probability integral transform
    low=np.maximum(lo,2*Dd); u=(SP-low)/(hi-low)
    print("probability integral transform u of the spacing ahead: mean %.4f (predicted 0.5), variance %.5f (predicted %.5f)"%(u.mean(),u.var(),1/12))
    for t in (0.1,0.25,0.5,0.75):
        print("  share with u < %.2f: %.4f"%(t,(u<t).mean()))
    print("correlation of u with d: %.4f ; of raw margin x with d: %.4f"%(corr(u.ravel(),Dd.ravel()),corr(X.ravel(),Dd.ravel())))
    print("correlation of u between neighbours: %.4f ; of raw margin x between neighbours: %.4f"%(corr(u.ravel(),np.roll(u,1,axis=1).ravel()),corr(X.ravel(),np.roll(X,1,axis=1).ravel())))
    haz=np.where(2*Dd>=lo,1.0/(hi-np.maximum(lo,2*Dd)),0.0)*1.0
    dens=np.where(2*Dd>=lo,2.0/(hi-2*Dd),0.0)
    print("triggers per site per unit of well advance: measured %.5f ; predicted r*mean(2*hazard) = %.5f"%(ntrig/(N*W),r*dens.mean()))
    um=u.mean(axis=1); print("mean of u by sample time: %.4f +- %.4f"%(um.mean(),um.std(ddof=1)/np.sqrt(len(um))))

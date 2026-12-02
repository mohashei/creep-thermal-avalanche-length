# ana_obs.py -- compare the landscape ahead of the state (a) with a redrawn landscape conditioned on rest (b).
# usage: python3 -I ana_obs.py file.obs Gamma
import sys, numpy as np
d=np.loadtxt(sys.argv[1]); G=float(sys.argv[2]); a=d[:,1:7]; b=d[:,7:13]; n=len(d)
print("landscapes with a redraw at rest: %d"%n)
def row(name,xa,xb):
    df=xa-xb; se=df.std(ddof=1)/np.sqrt(len(df))
    print("%-46s actual %9.4f  redrawn %9.4f  difference %8.4f +- %.4f  (%.1f s.e.)"%(name,xa.mean(),xb.mean(),df.mean(),se,df.mean()/se if se>0 else 0))
row("force in the first cell ahead, site 0",a[:,0],b[:,0])
va=a[:,1]>=0; vb=b[:,1]>=0
row("share with a pass below 3 Gamma",va*1.0,vb*1.0)
for thr in (1.1,1.25,1.5,2.0):
    row("share with lowest pass below %.2f Gamma"%thr,(va&(a[:,1]<=thr*G))*1.0,(vb&(b[:,1]<=thr*G))*1.0)
m=va&vb
row("height of lowest pass (both found)",a[m,1],b[m,1])
row("activation volume of that pass",a[m,2],b[m,2])
row("share of those with saddle on >=2 sites",(a[m,3]>=2)*1.0,(b[m,3]>=2)*1.0)
ca=a[:,4]<0; cb=b[:,4]<0
print("no change of state within the window: actual %d, redrawn %d"%(ca.sum(),cb.sum()))
wa=np.where(ca,np.nan,a[:,4]); wb=np.where(cb,np.nan,b[:,4]); m2=~ca&~cb
row("advance of the well to the next change",wa[m2],wb[m2])
for thr in (0.2,0.5,1.0,2.0):
    row("share changing within %.1f"%thr,((~ca)&(a[:,4]<=thr))*1.0,((~cb)&(b[:,4]<=thr))*1.0)
row("size of the next jump",a[m2,5],b[m2,5])
row("share of next jumps above 2.0",(a[m2,5]>2.0)*1.0,(b[m2,5]>2.0)*1.0)

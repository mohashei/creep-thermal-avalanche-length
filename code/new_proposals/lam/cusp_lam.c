// Ring of N sites in parabolic wells (curvature kap) joined at cusps, elastic constant c, moving well of curvature m2.
// Exact threshold dynamics; no time step.  Margins x_i = cusp - u*_i fall at the rate th = m2/(kap+m2) per unit w.
//   mode 0: zero temperature, most unstable site first. Writes avalanche records, margin histogram, trace of the lag.
//   mode 1: activated clocks of width sig (in margin): site fires when its accumulated rate, growing as exp(-x/sig), reaches a unit exponential.
//           Two thermal histories in the same disorder, advanced together.
// usage: cusp mode N m2 c sig W seedD seedA seedB out
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include "dis.h"
#define ND 8
#ifndef FINIT
#define FINIT 0.38
#endif
typedef struct { int N; double *key,*k,*q,*Df; int64_t *n; int *heap,*pos; double M; uint64_t sE; long hops; } H;
static int N,R,mode; static double kap=1.0,c,m2,th,sig,G[64]; static uint64_t sD;
static void up(H*h,int p){ int*a=h->heap; int i=a[p]; double v=h->key[i]; while(p>0){ int pp=(p-1)>>1; if(h->key[a[pp]]<=v)break; a[p]=a[pp]; h->pos[a[p]]=p; p=pp;} a[p]=i; h->pos[i]=p; }
static void dn(H*h,int p){ int*a=h->heap; int i=a[p]; double v=h->key[i]; for(;;){ int l=2*p+1; if(l>=N)break; if(l+1<N&&h->key[a[l+1]]<h->key[a[l]])l++; if(h->key[a[l]]>=v)break; a[p]=a[l]; h->pos[a[p]]=p; p=l;} a[p]=i; h->pos[i]=p; }
static inline void fix(H*h,int i){ up(h,h->pos[i]); dn(h,h->pos[i]); }
static inline double lae(double a,double b){ double mx=a>b?a:b, mn=a>b?b:a; return mx+log1p(exp(mn-mx)); }
#ifndef LAM
#define LAM 1.0
#endif
#ifndef AK
#define AK 1.0
#endif
/* two-width clock: cumulative hazard C(x)=exp(-x/sig) for x>=-AK*sig; below that the hazard grows with width LAM*sig (C and dC/dx continuous) */
static inline double lnC(double x){ if(x>=-AK*sig) return -x/sig; double z=(-AK*sig-x)/(LAM*sig); if(z>35) return AK+log(LAM)+z+log1p((1-LAM)/LAM*exp(-z)); return AK+log1p(LAM*expm1(z)); }
static inline double xinv(double q){ if(q<=AK) return -sig*q; double d=q-AK, z; if(d>35) z=d-log(LAM)+log1p((LAM-1)*exp(-d)); else z=log1p(expm1(d)/LAM); return -AK*sig-LAM*sig*z; }
static inline void setkey(H*h,int i,double lrem,double w){ if(mode==0){ h->key[i]=h->k[i]; } else { double xn=h->k[i]-th*w; h->q[i]=lae(lrem,lnC(xn)); h->key[i]=(h->k[i]-xinv(h->q[i]))/th; } }
static inline void kick(H*h,int j,double amt,double w){ double lrem=0;
  if(mode==1){ double a=lnC(h->k[j]-th*w)-h->q[j]; lrem=(a>=-1e-15)?-1e300:h->q[j]+log1p(-exp(a)); }
  h->k[j]-=amt; setkey(h,j,lrem,w); fix(h,j); }
static double hop(H*h,int i,double w){ double Do=h->Df[i]; h->n[i]++; double Dn=spacing(sD,i,h->n[i]); h->M+=Do; h->hops++;
  for(int r=1;r<=R;r++){ double a=kap*Do*G[r]; int j=i+r; if(j>=N)j-=N; kick(h,j,a,w); j=i-r; if(j<0)j+=N; kick(h,j,a,w); }
  h->k[i]+=0.5*(Do+Dn)-kap*G[0]*Do; h->Df[i]=Dn;
  setkey(h,i,(mode==1)?log(-log(u01(h->sE,i,(uint64_t)h->n[i]))):0,w); fix(h,i); return Do; }
static void init(H*h,uint64_t sE){ h->N=N; h->sE=sE; h->M=0; h->hops=0; h->key=malloc(8*N); h->k=malloc(8*N); h->q=calloc(N,8); h->Df=malloc(8*N); h->n=calloc(N,8); h->heap=malloc(4*N); h->pos=malloc(4*N);
  double *a=malloc(8*N); for(int i=0;i<N;i++){ a[i]=offset0(sD,i); h->Df[i]=spacing(sD,i,0);} 
  for(int i=0;i<N;i++){ double u=G[0]*kap*a[i]; for(int r=1;r<=R;r++) u+=G[r]*kap*(a[(i+r)%N]+a[(i-r+N)%N]); h->k[i]=a[i]+0.5*h->Df[i]-u; }
  for(int i=0;i<N;i++){ h->heap[i]=i; h->pos[i]=i; setkey(h,i,(mode==1)?log(-log(u01(sE,i,0))):0,FINIT/th); }
  for(int p=N/2;p>=0;p--) dn(h,p); free(a); }
int main(int ac,char**av){ mode=atoi(av[1]); N=atoi(av[2]); m2=atof(av[3]); c=atof(av[4]); sig=atof(av[5]); double W=atof(av[6]); sD=atoll(av[7]); uint64_t sA=atoll(av[8]), sB=atoll(av[9]); char*out=av[10];
  double b=kap+m2+2*c, rt=(b-sqrt(b*b-4*c*c))/(2*c), g0=1/sqrt(b*b-4*c*c); th=m2/(kap+m2); R=0; for(int r=0;r<64;r++){ G[r]=g0*pow(rt,r); if(G[r]>1e-10*g0) R=r; }
  double Wt, w, w0; char fn[512];
  if(mode==0){ H h; init(&h,0); w0=FINIT/th; w=w0; Wt=w0+0.02/th+0.3*W; W+=Wt; /* start with the lag already near its steady value, then let the force and the roughness settle */ double del[ND]; for(int d=0;d<ND;d++) del[d]=pow(10,-4+0.5*d);
    snprintf(fn,512,"%s.av",out); FILE*fa=fopen(fn,"wb"); long hist[80]; memset(hist,0,sizeof hist); long nsamp=0; double wsamp=Wt, dws=(W-Wt)/200;
    double sY=0,sY2=0,sS2=0; long nav=0; double dtr=0.25; long nb=(long)((W-w0)/dtr)+2; double*tr=calloc(nb,8);
    while(1){ int i=h.heap[0]; double wt=h.k[i]/th; if(wt<w)wt=w; if(wt>W)wt=W;
      // integrate Y = M/N - w over [w,wt], into totals and trace bins
      { double a=w; while(a<wt){ long ib=(long)((a-w0)/dtr); double e=w0+(ib+1)*dtr; if(e<=a) e=a+1e-9; if(e>wt)e=wt; double Y0=h.M/N-a, d=e-a; tr[ib]+=Y0*d-0.5*d*d; if(e>Wt){ double a2=(a>Wt)?a:Wt, Y2=h.M/N-a2, d2=e-a2; sY+=Y2*d2-0.5*d2*d2; sY2+=Y2*Y2*d2-Y2*d2*d2+d2*d2*d2/3; } a=e; if(d<=0)break; } }
      w=wt; if(w>=W)break;
      double Mst=h.M; long k=0; int t=i, lo=0, hi=0; double cur[ND],mx[ND],Rr[ND],acc[ND]; int nc[ND]; for(int d=0;d<ND;d++){cur[d]=mx[d]=Rr[d]=acc[d]=0; nc[d]=0;}
      for(;;){ i=h.heap[0]; double y=th*w-h.k[i]; if(k>0&&y<0)break; if(y<0)y=0; k++;
        int off=((i-t+N+N/2)%N)-N/2; if(off<lo)lo=off; if(off>hi)hi=off;
        double mj=hop(&h,i,w);
        for(int d=0;d<ND;d++){ if(k>1){ if(y<del[d]){ nc[d]++; if(cur[d]>mx[d])mx[d]=cur[d]; cur[d]=0; } Rr[d]+=exp(-y/del[d]); } cur[d]+=mj; acc[d]+=mj*Rr[d]; } }
      double Ma=h.M-Mst; if(w>=Wt){ nav++; sS2+=(Ma/N)*(Ma/N); double rec[5+3*ND]; rec[0]=w; rec[1]=Ma; rec[2]=k; rec[3]=hi-lo+1; rec[4]=t+0.5*(lo+hi);
        for(int d=0;d<ND;d++){ if(cur[d]>mx[d])mx[d]=cur[d]; rec[5+3*d]=mx[d]/Ma; rec[6+3*d]=nc[d]; rec[7+3*d]=acc[d]/Ma; } fwrite(rec,8,5+3*ND,fa);
        if(w>=wsamp){ wsamp+=dws; nsamp++; for(int j=0;j<N;j++){ double x=h.k[j]-th*w; int ib=(int)floor((log10(x)+6)*10); if(ib<0)ib=0; if(ib>79)ib=79; hist[ib]++; } } } }
    fclose(fa); double Wm=W-Wt, mY=sY/Wm, vY=sY2/Wm-mY*mY;
    snprintf(fn,512,"%s.sum",out); FILE*fs=fopen(fn,"w"); fprintf(fs,"w0 %.12g N %d m2 %g c %g W %g th %.10g G0 %.10g hops %ld nav %ld meanY %.10g varY %.10g sumS2 %.10g nsamp %ld\n",w0,N,m2,c,W-Wt,th,G[0],h.hops,nav,mY,vY,sS2,nsamp);
    for(int ib=0;ib<80;ib++) fprintf(fs,"%g %ld\n",pow(10,-6+0.1*(ib+0.5)),hist[ib]); fclose(fs);
    snprintf(fn,512,"%s.tr",out); FILE*ft=fopen(fn,"wb"); for(long ib=0;ib<nb;ib++) tr[ib]/=dtr; fwrite(tr,8,nb,ft); fclose(ft);
  } else { H A,B; init(&A,sA); init(&B,sB); w0=FINIT/th; w=w0; Wt=w0+0.02/th+0.3*W; W+=Wt; double sD2=0,sYA=0,sY2A=0,sYB=0,sY2B=0;
    while(1){ double wa=A.key[A.heap[0]], wb=B.key[B.heap[0]]; H*h=(wa<=wb)?&A:&B; double we=(wa<=wb)?wa:wb; if(we<w)we=w; if(we>W)we=W;
      if(we>Wt){ double a=(w>Wt)?w:Wt, d=we-a; if(d>0){ double D=(A.M-B.M)/N; sD2+=D*D*d; double Y0=A.M/N-a; sYA+=Y0*d-0.5*d*d; sY2A+=Y0*Y0*d-Y0*d*d+d*d*d/3; Y0=B.M/N-a; sYB+=Y0*d-0.5*d*d; sY2B+=Y0*Y0*d-Y0*d*d+d*d*d/3; } }
      w=we; if(w>=W)break; hop(h,h->heap[0],w); }
    double Wm=W-Wt; snprintf(fn,512,"%s.cl",out); FILE*fs=fopen(fn,"w");
    fprintf(fs,"N %d m2 %g c %g sig %g W %g th %.10g hopsA %ld hopsB %ld varYA %.10g varYB %.10g meanYA %.10g meanYB %.10g D2 %.10g\n",N,m2,c,sig,W-Wt,th,A.hops,B.hops,sY2A/Wm-pow(sYA/Wm,2),sY2B/Wm-pow(sYB/Wm,2),sYA/Wm,sYB/Wm,sD2/Wm); fclose(fs); }
  return 0; }

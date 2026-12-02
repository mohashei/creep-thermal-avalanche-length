// Kinetic Monte Carlo on the cusp chain: single-site events only, forward and backward, uphill included.
// Rate of a hop = exp(-B/T), B = exact single-hop pass energy (0 if the site is past its cusp; x^2/2G0; or the energy rise if the
// neighbouring assignment has no minimum of its own).  Prefactor 1 for every hop.  The well advances in small steps dw and is
// held fixed for a time dw/v in each; dw is chosen so that margins move by a small fraction of the timing width.
// usage: kmc N m2 c T rdot W seedD seedR      rdot = th*v, the rate at which margins fall.   Compile with -DDLO=0.5 -DDHI=1.5
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include "dis.h"
static int N,R,P; static double kap=1,c,m2,th,T,G[64],G0,*k,*Sf,*Sb,*tree,w,M; static long *n; static uint64_t sD,rs[2];
static inline double rnd(void){ uint64_t a=rs[0],b=rs[1]; rs[0]=b; a^=a<<23; rs[1]=a^b^(a>>17)^(b>>26); return ((rs[1]+b)>>11)*(1.0/9007199254740992.0)+1e-300; }
static inline double fp(double x,double D){ return x<0?0:(x>kap*G0*D?kap*D*(x-0.5*kap*G0*D):x*x/(2*G0)); }
static inline void setr(int i){ double x=k[i]-th*w, xb=0.5*(Sf[i]+Sb[i])-x; int p=P+2*i; tree[p]=exp(-fp(x,Sf[i])/T); tree[p+1]=exp(-fp(xb,Sb[i])/T); for(p>>=1;p;p>>=1) tree[p]=tree[2*p]+tree[2*p+1]; }
int main(int ac,char**av){ N=atoi(av[1]); m2=atof(av[2]); c=atof(av[3]); T=atof(av[4]); double rdot=atof(av[5]), W=atof(av[6]); sD=atoll(av[7]); rs[0]=atoll(av[8])*0x9E3779B97F4A7C15ULL+7; rs[1]=0x2545F4914F6CDD1DULL;
  double b=kap+m2+2*c, rt=(b-sqrt(b*b-4*c*c))/(2*c); G0=1/sqrt(b*b-4*c*c); th=m2/(kap+m2); R=0; for(int r=0;r<64;r++){ G[r]=G0*pow(rt,r); if(G[r]>1e-7*G0) R=r; }
  k=malloc(8*N); Sf=malloc(8*N); Sb=malloc(8*N); n=calloc(N,sizeof(long)); double*a=malloc(8*N); P=1; while(P<2*N)P<<=1; tree=calloc(2*P,8);
  for(int i=0;i<N;i++){ a[i]=offset0(sD,i); Sf[i]=spacing(sD,i,0); Sb[i]=spacing(sD,i,-1); }
  for(int i=0;i<N;i++){ double u=G[0]*kap*a[i]; for(int r=1;r<=R;r++) u+=G[r]*kap*(a[(i+r)%N]+a[(i-r+N)%N]); k[i]=a[i]+0.5*Sf[i]-u; }
  double v=rdot/th, dw=0.05*(G0*T/0.2)/th, w0=0.25/th, Wt=w0+0.25/th+0.3*W, We=Wt+W, sY[4]={0,0,0,0}, sT[4]={0,0,0,0}; long ev=0, fw=0, bk=0; w=w0; M=0;
  while(w<We){ for(int i=0;i<N;i++){ double x=k[i]-th*w, xb=0.5*(Sf[i]+Sb[i])-x; tree[P+2*i]=exp(-fp(x,Sf[i])/T); tree[P+2*i+1]=exp(-fp(xb,Sb[i])/T); } for(int p=P-1;p>0;p--) tree[p]=tree[2*p]+tree[2*p+1];
    double t=0, tau=dw/v; int blk=(w>=Wt)?(int)(4*(w-Wt)/W):-1; if(blk>3)blk=3;
    for(;;){ double dt=-log(rnd())/tree[1]; if(t+dt>tau){ if(blk>=0){ sY[blk]+=(M/N-w)*(tau-t); sT[blk]+=tau-t; } break; }
      if(blk>=0){ sY[blk]+=(M/N-w)*dt; sT[blk]+=dt; } t+=dt;
      double r=rnd()*tree[1]; int p=1; while(p<P){ if(r<tree[2*p]) p=2*p; else { r-=tree[2*p]; p=2*p+1; } } int ch=p-P, i=ch>>1; if(i>=N) continue; ev++;
      if(!(ch&1)){ double Do=Sf[i]; n[i]++; double Dn=spacing(sD,i,n[i]); for(int q=1;q<=R;q++){ k[(i+q)%N]-=kap*Do*G[q]; k[(i-q+N)%N]-=kap*Do*G[q]; } k[i]+=0.5*(Do+Dn)-kap*G0*Do; Sb[i]=Do; Sf[i]=Dn; M+=Do; fw++; }
      else { double Db=Sb[i], So=Sf[i]; n[i]--; double Dbb=spacing(sD,i,n[i]-1); for(int q=1;q<=R;q++){ k[(i+q)%N]+=kap*Db*G[q]; k[(i-q+N)%N]+=kap*Db*G[q]; } k[i]+=-0.5*(Db+So)+kap*G0*Db; Sf[i]=Db; Sb[i]=Dbb; M-=Db; bk++; }
      for(int q=-R;q<=R;q++) setr((i+q+N)%N); }
    w+=dw; }
  printf("N %d m2 %g c %g T %g rdot %g W %g Y %.8f %.8f %.8f %.8f events %ld forward %ld backward %ld th %.8g G0 %.8g\n",N,m2,c,T,rdot,W,sY[0]/sT[0],sY[1]/sT[1],sY[2]/sT[2],sY[3]/sT[3],ev,fw,bk,th,G0); return 0; }

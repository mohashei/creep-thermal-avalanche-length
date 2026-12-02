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

/* ---- added for new_proposals: snapshots of the hop counts n[i] at KS equal times inside every well step (measuring window only).
   For lags of 1,2,4,...,64 snapshots: increments d_i = n_i(now)-n_i(before); connected correlations sum_i d_i d_{i+r}; runs of sites with d_i>0. ---- */
#define KS 1024
#define NL 11
#define RM 128
static long *ring_; static long nsnap=0; static double Cr[NL][RM+1], sd1[NL], ns[NL], rn[NL], rs1[NL], rs2[NL], rm_[NL], rml[NL], rg_n[NL], rg_s1[NL], rg_s2[NL], rg_m[NL], rg_ml[NL];
static double HLs[NL][RM+2]; static double *HL=0;
static void runs(const long*d,int tol,double*pn,double*ps1,double*ps2,double*pm,double*pml){ /* runs of d>0 on the ring, joined across at most tol inactive sites */
  int st=-1; for(int i=0;i<N;i++){ int ok=1; for(int q=0;q<=tol;q++) if(d[(i+q)%N]>0){ok=0;break;} if(ok){ st=i; break; } }
  if(st<0){ double m=0; for(int i=0;i<N;i++) m+=d[i]; *pn+=1; *ps1+=N; *ps2+=(double)N*N; *pm+=m; *pml+=m*N; return; }
  int i=0; while(i<N){ int a=(st+i)%N; if(d[a]<=0){ i++; continue; } int len=0, gap=0, last=0; double m=0; int j=i; while(j<N){ int b=(st+j)%N; if(d[b]>0){ m+=d[b]; last=j-i+1; gap=0; } else { gap++; if(gap>tol) break; } j++; } len=last; if(HL) HL[len<RM?len:RM]+=1; *pn+=1; *ps1+=len; *ps2+=(double)len*len; *pm+=m; *pml+=m*len; i=i+len; } }
static void snap(void){ long *cur=ring_+(nsnap%(KS+1))*N; for(int i=0;i<N;i++) cur[i]=n[i]; nsnap++;
  static long *d=0; static int *nz=0; if(!d){ d=malloc(sizeof(long)*N); nz=malloc(sizeof(int)*N); }
  for(int a=0;a<NL;a++){ long L=1L<<a; if(nsnap<=L) continue; long *prev=ring_+((nsnap-1-L)%(KS+1))*N; int k=0; double s=0; for(int i=0;i<N;i++){ d[i]=cur[i]-prev[i]; if(d[i]){ nz[k++]=i; s+=d[i]; } }
    sd1[a]+=s; ns[a]+=1; for(int q=0;q<k;q++){ int i=nz[q]; double di=d[i]; for(int r=0;r<=RM;r++){ int j=i+r; if(j>=N) j-=N; Cr[a][r]+=di*d[j]; } }
    HL=HLs[a]; runs(d,0,&rn[a],&rs1[a],&rs2[a],&rm_[a],&rml[a]); HL=0; runs(d,1,&rg_n[a],&rg_s1[a],&rg_s2[a],&rg_m[a],&rg_ml[a]); } }
int main(int ac,char**av){ N=atoi(av[1]); m2=atof(av[2]); c=atof(av[3]); T=atof(av[4]); double rdot=atof(av[5]), W=atof(av[6]); sD=atoll(av[7]); rs[0]=atoll(av[8])*0x9E3779B97F4A7C15ULL+7; rs[1]=0x2545F4914F6CDD1DULL;
  double b=kap+m2+2*c, rt=(b-sqrt(b*b-4*c*c))/(2*c); G0=1/sqrt(b*b-4*c*c); th=m2/(kap+m2); R=0; for(int r=0;r<64;r++){ G[r]=G0*pow(rt,r); if(G[r]>1e-7*G0) R=r; }
  ring_=malloc(sizeof(long)*(size_t)N*(KS+1)); k=malloc(8*N); Sf=malloc(8*N); Sb=malloc(8*N); n=calloc(N,sizeof(long)); double*a=malloc(8*N); P=1; while(P<2*N)P<<=1; tree=calloc(2*P,8);
  for(int i=0;i<N;i++){ a[i]=offset0(sD,i); Sf[i]=spacing(sD,i,0); Sb[i]=spacing(sD,i,-1); }
  for(int i=0;i<N;i++){ double u=G[0]*kap*a[i]; for(int r=1;r<=R;r++) u+=G[r]*kap*(a[(i+r)%N]+a[(i-r+N)%N]); k[i]=a[i]+0.5*Sf[i]-u; }
  double v=rdot/th, dw=0.05*(G0*T/0.2)/th, w0=0.25/th, Wt=w0+0.25/th+0.3*W, We=Wt+W, sY[4]={0,0,0,0}, sT[4]={0,0,0,0}; long ev=0, fw=0, bk=0; w=w0; M=0;
  while(w<We){ for(int i=0;i<N;i++){ double x=k[i]-th*w, xb=0.5*(Sf[i]+Sb[i])-x; tree[P+2*i]=exp(-fp(x,Sf[i])/T); tree[P+2*i+1]=exp(-fp(xb,Sb[i])/T); } for(int p=P-1;p>0;p--) tree[p]=tree[2*p]+tree[2*p+1];
    double t=0, tau=dw/v; int blk=(w>=Wt)?(int)(4*(w-Wt)/W):-1; if(blk>3)blk=3; int js=1;
    for(;;){ double dt=-log(rnd())/tree[1]; { double te=(t+dt>tau)?tau:t+dt; while(js<=KS && js*tau/KS<=te){ if(blk>=0) snap(); js++; } } if(t+dt>tau){ if(blk>=0){ sY[blk]+=(M/N-w)*(tau-t); sT[blk]+=tau-t; } break; }
      if(blk>=0){ sY[blk]+=(M/N-w)*dt; sT[blk]+=dt; } t+=dt;
      double r=rnd()*tree[1]; int p=1; while(p<P){ if(r<tree[2*p]) p=2*p; else { r-=tree[2*p]; p=2*p+1; } } int ch=p-P, i=ch>>1; if(i>=N) continue; ev++;
      if(!(ch&1)){ double Do=Sf[i]; n[i]++; double Dn=spacing(sD,i,n[i]); for(int q=1;q<=R;q++){ k[(i+q)%N]-=kap*Do*G[q]; k[(i-q+N)%N]-=kap*Do*G[q]; } k[i]+=0.5*(Do+Dn)-kap*G0*Do; Sb[i]=Do; Sf[i]=Dn; M+=Do; fw++; }
      else { double Db=Sb[i], So=Sf[i]; n[i]--; double Dbb=spacing(sD,i,n[i]-1); for(int q=1;q<=R;q++){ k[(i+q)%N]+=kap*Db*G[q]; k[(i-q+N)%N]+=kap*Db*G[q]; } k[i]+=-0.5*(Db+So)+kap*G0*Db; Sf[i]=Db; Sb[i]=Dbb; M-=Db; bk++; }
      for(int q=-R;q<=R;q++) setr((i+q+N)%N); }
    w+=dw; }
  printf("N %d m2 %g c %g T %g rdot %g W %g Y %.8f %.8f %.8f %.8f events %ld forward %ld backward %ld th %.8g G0 %.8g\n",N,m2,c,T,rdot,W,sY[0]/sT[0],sY[1]/sT[1],sY[2]/sT[2],sY[3]/sT[3],ev,fw,bk,th,G0); printf("SNAP dw %.8g KS %d nsnap %ld\n",dw,KS,nsnap);
  for(int a=0;a<NL;a++){ if(ns[a]<1) continue; double md=sd1[a]/(ns[a]*N); printf("LAG %d Dw %.6g mean_d %.6g runs0 %.0f len1 %.4f len2 %.4f lenm %.4f mass %.4f runs1 %.0f len1 %.4f len2 %.4f lenm %.4f\n",1<<a,(1<<a)*dw/KS,md,rn[a]/ns[a],rs1[a]/rn[a],rs2[a]/rs1[a],rml[a]/rm_[a],rm_[a]/rn[a],rg_n[a]/ns[a],rg_s1[a]/rg_n[a],rg_s2[a]/rg_s1[a],rg_ml[a]/rg_m[a]);
    printf("HIST %d",1<<a); for(int r=1;r<=RM;r++) printf(" %.0f",HLs[a][r]); printf("\n"); printf("CORR %d",1<<a); for(int r=0;r<=RM;r++) printf(" %.6g",Cr[a][r]/(ns[a]*N)-md*md); printf("\n"); }
  return 0; }

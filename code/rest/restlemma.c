// restlemma.c -- test of the conditioning lemma on small rings (written 26 Nov 2026, independent of the archive code).
// Ring of N sites, heights on a grid of step dl, well at w, rule at level Gam.
// Disorder: random field (independent force in every cell, r.m.s. RFs) or Brownian force (BR=1, increments sqrt(2 sig dl)).
// State at w = least configuration at rest ahead of the initial one, computed by: zero-temperature relaxation,
// minimax search in the band Gam, jump to the first lower configuration found, repeat.
// usage: ./restlemma N c m2 dl Gam BR seed nland ntrial T dw [T2]
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#include <string.h>
#define MAXN 8
#define HB 21
#define HC (1u<<HB)
#define MAXNODES 1500000
#define MAXHEAP (4*MAXNODES)
static int N; static double c,m2,dl,Gam; static int BR=0; static double RFs=1.58, sig=1.0;
static long Lmax=8000, K0=40; static int keep=0; static long seenmax[MAXN];
static double *F[MAXN], *F0[MAXN]; static long kx[MAXN]; static double w;
typedef struct { uint64_t k; double dA,key; int sad; unsigned char closed; } Node;
typedef struct { double key,dA; int idx; } HE;
static Node *nd; static int nn; static int *ht; static unsigned *used; static int nused; static HE *hp; static int hn;
static long overflow=0, nsearch=0, nclosedtot=0, ovf_rest=0, ovf_obs=0;
static uint64_t rs1=88172645463325252ULL, rs2=0x9E3779B97F4A7C15ULL;
static double urand(uint64_t*s){ *s^=*s<<13; *s^=*s>>7; *s^=*s<<17; return (*s>>11)*(1.0/9007199254740992.0); }
static double grand(uint64_t*s){ double u=urand(s),v=urand(s); if(u<1e-300)u=1e-300; return sqrt(-2*log(u))*cos(6.283185307179586*v); }
static inline unsigned hsh(uint64_t a){ uint64_t x=a*0x9E3779B97F4A7C15ULL; x^=x>>29; x*=0xBF58476D1CE4E5B9ULL; x^=x>>32; return (unsigned)(x&(HC-1)); }
static inline int lt(HE a,HE b){ return a.key<b.key || (a.key==b.key && a.dA<b.dA); }
static void hpush(double key,double dA,int idx){ if(hn>=MAXHEAP){overflow=1;return;} int i=hn++; HE e={key,dA,idx};
  while(i>0){ int p=(i-1)/2; if(lt(e,hp[p])){hp[i]=hp[p]; i=p;} else break; } hp[i]=e; }
static HE hpop(void){ HE top=hp[0]; HE e=hp[--hn]; int i=0; for(;;){ int l=2*i+1,r=l+1,m=i; HE b=e;
    if(l<hn && lt(hp[l],b)){m=l;b=hp[l];} if(r<hn && lt(hp[r],b)){m=r;b=hp[r];} if(m==i)break; hp[i]=hp[m]; i=m; } hp[i]=e; return top; }
static void reset(void){ for(int i=0;i<nused;i++) ht[used[i]]=-1; nused=0; nn=0; hn=0; }
static int find(uint64_t a){ unsigned h=hsh(a);
  for(;;){ int j=ht[h]; if(j<0){ if(nn>=MAXNODES){overflow=1;return -1;} ht[h]=nn; used[nused++]=h; nd[nn].k=a; nd[nn].closed=0; nd[nn].key=1e300; return nn++; }
    if(nd[j].k==a) return j; h=(h+1)&(HC-1); } }
static inline void unpack(uint64_t a,unsigned char*d){ for(int i=0;i<8;i++){d[i]=a&255;a>>=8;} }
static inline uint64_t pack(const unsigned char*d){ uint64_t x=0; for(int i=7;i>=0;i--) x=(x<<8)|d[i]; return x; }
// energy change at the current w for moving site i by dir, the line being at kx+d
static inline double dAmove(int i,int dir,const unsigned char*d){ long ka=kx[i]+d[i]; double e=0;
  int nb[2]={(i+1)%N,(i+N-1)%N};
  for(int q=0;q<2;q++){ long kj=kx[nb[q]]+d[nb[q]]; e+=0.5*c*dl*dl*(2.0*dir*(ka-kj)+1.0); }
  e+=0.5*m2*dl*(2.0*dir*(dl*ka-w)+dl);
  if(dir>0) e-=dl*F[i][ka]; else e+=dl*F[i][ka-1];
  return e; }
// minimax search ahead of kx in the band 'band'. returns -1 if no lower configuration is reachable (at rest),
// else the node of the first lower configuration; *hstar = height of the pass, *sadn = node of the saddle.
static int search(double band,double*hstar,int*sadn){
  reset(); unsigned char d[8]; memset(d,0,8); nsearch++;
  int r=find(pack(d)); nd[r].dA=0; nd[r].key=0; nd[r].sad=r; hpush(0,0,r);
  while(hn>0){ HE e=hpop(); int n=e.idx; if(nd[n].closed) continue; if(e.key>nd[n].key) continue; nd[n].closed=1; nclosedtot++;
    if(nd[n].key>band) break;
    if(nd[n].dA<-1e-13){ if(hstar)*hstar=nd[n].key; if(sadn)*sadn=nd[n].sad; return n; }
    unpack(nd[n].k,d);
    for(int i=0;i<N;i++) for(int dir=1;dir>=-1;dir-=2){
      if(dir<0 && d[i]==0) continue; if(dir>0 && d[i]>=250){ overflow=2; continue; }
      if(dir>0 && kx[i]+d[i]>seenmax[i]) seenmax[i]=kx[i]+d[i]; double dA2=nd[n].dA+dAmove(i,dir,d); d[i]+=dir; uint64_t a=pack(d); d[i]-=dir;
      int j=find(a); if(j<0) return -2; if(nd[j].closed) continue;
      double nk; int sad2; if(dA2>nd[n].key){ nk=dA2; sad2=j; } else { nk=nd[n].key; sad2=nd[n].sad; }
      if(nk<nd[j].key){ nd[j].key=nk; nd[j].dA=dA2; nd[j].sad=sad2; hpush(nk,dA2,j); } } }
  return -1; }
static long njump=0, njump2=0;   // jumps over a pass; of these, saddles with two or more displaced sites
// bring the line to the least configuration at rest ahead of kx at the current w
static int relaxR(void){ unsigned char z[8]; memset(z,0,8); unsigned char d[8];
  for(;;){
    for(;;){ int bi=-1; double be=-1e-13; for(int i=0;i<N;i++){ double e=dAmove(i,1,z); if(e<be){be=e;bi=i;} } if(bi<0)break; kx[bi]++; }
    double hs; int sn; int s=search(Gam,&hs,&sn); if(s==-2) return -2; if(s<0) return 0;
    if(hs>1e-12){ njump++; unpack(nd[sn].k,d); int ns=0; for(int i=0;i<N;i++) ns+=(d[i]>0); if(ns>=2) njump2++; }
    unpack(nd[s].k,d); for(int i=0;i<N;i++) kx[i]+=d[i];
    for(int i=0;i<N;i++) if(kx[i]>Lmax-600) return -3; } }
static int at_rest(void){ int s=search(Gam,0,0); if(s==-2) ovf_rest++; return s==-1; }
static void gen(uint64_t*s){ for(int i=0;i<N;i++){ double f=0; for(long l=0;l<Lmax;l++){ if(BR){ F[i][l]=f; f+=sqrt(2*sig*dl)*grand(s); } else F[i][l]=RFs*grand(s); } } }
static void redraw_ahead(const long*q,uint64_t*s){ for(int i=0;i<N;i++){ long a=q[i]+keep; if(BR){ double f=F[i][a-1]; for(long l=a;l<Lmax;l++){ f+=sqrt(2*sig*dl)*grand(s); F[i][l]=f; } } else for(long l=a;l<Lmax;l++) F[i][l]=RFs*grand(s); } }
#define TMAX 2000
static long traj[TMAX][MAXN], seen[TMAX][MAXN];
// run from the initial configuration for T steps of the well; store the states if st!=0
static int run(int T,double dw,int st){ for(int i=0;i<N;i++){ kx[i]=K0; seenmax[i]=0; } w=dl*K0; int rc=relaxR(); if(rc<0) return rc;
  for(int t=0;t<T;t++){ w+=dw; rc=relaxR(); if(rc<0) return rc; if(st) for(int i=0;i<N;i++){ traj[t][i]=kx[i]; seen[t][i]=seenmax[i]; } } return 0; }
// observables of the line at rest at kx, w, in the current landscape: continue the drive
static void observe(double dw,int T2,double*o){ long q[MAXN]; double w0=w; for(int i=0;i<N;i++) q[i]=kx[i];
  o[0]=F[0][q[0]]-(BR?F[0][q[0]-1]:0.0);                      // first cell ahead of site 0 (increment for Brownian forces)
  double hs=0; int sn=-1; long ov=overflow; int s=search(3.0*Gam,&hs,&sn); unsigned char d[8]; if(s==-2){ ovf_obs++; overflow=ov; }
  if(s>=0){ unpack(nd[sn].k,d); double v=0; for(int i=0;i<N;i++) v+=dl*d[i]; o[1]=hs; o[2]=v; int ns=0; for(int i=0;i<N;i++) ns+=(d[i]>0); o[3]=ns; } else { o[1]=-1; o[2]=-1; o[3]=-1; }
  int t; long S=0; for(t=1;t<=T2;t++){ w+=dw; if(relaxR()<0){ t=T2+1; break; } S=0; for(int i=0;i<N;i++) S+=kx[i]-q[i]; if(S>0) break; }
  o[4]=(t<=T2)?t*dw:-1; o[5]=dl*S;
  for(int i=0;i<N;i++) kx[i]=q[i]; w=w0; }
int main(int argc,char**argv){
  if(argc<12){ fprintf(stderr,"usage: restlemma N c m2 dl Gam BR seed nland ntrial T dw [T2]\n"); return 1; }
  N=atoi(argv[1]); c=atof(argv[2]); m2=atof(argv[3]); dl=atof(argv[4]); Gam=atof(argv[5]); BR=atoi(argv[6]);
  long seed=atol(argv[7]); int nland=atoi(argv[8]), ntrial=atoi(argv[9]), T=atoi(argv[10]); double dw=atof(argv[11]); int T2=(argc>12)?atoi(argv[12]):300;
  if(getenv("RF")) RFs=atof(getenv("RF")); if(getenv("LMAX")) Lmax=atol(getenv("LMAX")); if(getenv("KEEP")) keep=atoi(getenv("KEEP")); int brute=getenv("BRUTE")?atoi(getenv("BRUTE")):0; int first=getenv("FIRST")?1:0; FILE*fo=getenv("OBS")?fopen(getenv("OBS"),"w"):0;
  if(N<3||N>8||T>TMAX){ fprintf(stderr,"3<=N<=8, T<=%d\n",TMAX); return 1; }
  rs1^=(uint64_t)seed*0x9E3779B97F4A7C15ULL; rs2^=(uint64_t)(seed+7777)*0xC2B2AE3D27D4EB4FULL; for(int i=0;i<20;i++){urand(&rs1);urand(&rs2);}
  for(int i=0;i<N;i++){ F[i]=malloc(sizeof(double)*Lmax); F0[i]=malloc(sizeof(double)*Lmax); }
  nd=malloc(sizeof(Node)*MAXNODES); ht=malloc(sizeof(int)*HC); used=malloc(sizeof(unsigned)*MAXNODES); hp=malloc(sizeof(HE)*MAXHEAP); for(unsigned i=0;i<HC;i++) ht[i]=-1;
  long n_nt=0,looksum=0,n_rest_nt=0,n_rest_nt_same=0; long n_rest=0,n_rest_same=0,n_rest_traj=0,n_not=0,n_not_same=0,n_ctl=0,n_ctl_diff=0,n_bad=0,br_n=0,br_ok=0,nl_used=0; double adv=0;
  static long tr0[TMAX][MAXN];
  for(int L=0;L<nland;L++){
    gen(&rs1); for(int i=0;i<N;i++) memcpy(F0[i],F[i],sizeof(double)*Lmax);
    if(brute && L<3){ // check the algorithm against the definition: site-wise minimum of all configurations at rest in a box
      for(int i=0;i<N;i++) kx[i]=K0; w=dl*K0; relaxR();
      for(int t=0;t<T;t++){ long kb[MAXN],ks[MAXN]; for(int i=0;i<N;i++) kb[i]=kx[i]; w+=dw; if(relaxR()<0) break; int ok=1; for(int i=0;i<N;i++){ ks[i]=kx[i]; if(ks[i]-kb[i]>brute-1) ok=0; }
        if(ok){ long mn[MAXN]; for(int i=0;i<N;i++) mn[i]=1<<30; long tot=1; for(int i=0;i<N;i++) tot*=(brute+1);
          for(long u=0;u<tot;u++){ long uu=u; int o[MAXN]; for(int i=0;i<N;i++){ o[i]=uu%(brute+1); uu/=(brute+1); kx[i]=kb[i]+o[i]; } if(at_rest()) for(int i=0;i<N;i++) if(o[i]<mn[i]) mn[i]=o[i]; }
          int eq=1; for(int i=0;i<N;i++) if(kb[i]+mn[i]!=ks[i]) eq=0; br_n++; br_ok+=eq; }
        for(int i=0;i<N;i++) kx[i]=ks[i]; } }
    int rc=run(T,dw,1); if(rc<0){ n_bad++; continue; } nl_used++;
    long q[MAXN]; double wq=w; for(int i=0;i<N;i++){ q[i]=kx[i]; adv+=dl*(q[i]-K0); } memcpy(tr0,traj,sizeof(long)*TMAX*MAXN);
    int ts0=T-1; while(ts0>0){ int eq=1; for(int i=0;i<N;i++) if(traj[ts0-1][i]!=q[i]) eq=0; if(!eq) break; ts0--; }
    int nontriv=0; long look=0; if(ts0>0) for(int i=0;i<N;i++) if(seen[ts0-1][i]>=q[i]+keep){ nontriv=1; if(seen[ts0-1][i]-q[i]-keep+1>look) look=seen[ts0-1][i]-q[i]-keep+1; } n_nt+=nontriv; looksum+=look;
    double oa[6]; observe(dw,T2,oa); int gotB=0; double ob[6];
    for(int r=0;r<ntrial;r++){
      for(int i=0;i<N;i++) memcpy(F[i],F0[i],sizeof(double)*Lmax); redraw_ahead(q,&rs2);
      for(int i=0;i<N;i++) kx[i]=q[i]; w=wq; int rest=at_rest();
      if(rest && !gotB){ observe(dw,T2,ob); gotB=1; }
      if(rest || r<2){ rc=run(T,dw,1); if(rc<0){ n_bad++; continue; } int same=1; for(int i=0;i<N;i++) if(kx[i]!=q[i]) same=0;
        int ts=1; for(int t=0;t<T&&ts;t++) for(int i=0;i<N;i++) if(traj[t][i]!=tr0[t][i]){ ts=0; break; }
        if(rest){ n_rest++; n_rest_same+=same; n_rest_traj+=ts; if(nontriv){ n_rest_nt++; n_rest_nt_same+=(same&&ts); } if(first) break; } else { n_not++; n_not_same+=same; } }
      else n_not++; }
    // control: redraw one cell just behind the line
    { for(int i=0;i<N;i++) memcpy(F[i],F0[i],sizeof(double)*Lmax); int j=(int)(urand(&rs2)*N); if(j>=N)j=N-1;
      if(BR){ double sh=sqrt(2*sig*dl)*grand(&rs2); for(long l=q[j]-1;l<Lmax;l++) F[j][l]+=sh; } else F[j][q[j]-1]=RFs*grand(&rs2);
      rc=run(T,dw,0); if(rc>=0){ int same=1; for(int i=0;i<N;i++) if(kx[i]!=q[i]) same=0; n_ctl++; n_ctl_diff+=!same; } }
    if(fo && gotB){ fprintf(fo,"%d",L); for(int k=0;k<6;k++) fprintf(fo," %.6f",oa[k]); for(int k=0;k<6;k++) fprintf(fo," %.6f",ob[k]); fprintf(fo,"\n"); }
  }
  printf("N=%d c=%g m2=%g dl=%g Gam=%g BR=%d RF=%g keep=%d Lmax=%ld T=%d dw=%g landscapes=%ld (bad %ld) mean advance per site=%.2f\n",N,c,m2,dl,Gam,BR,RFs,keep,Lmax,T,dw,nl_used,n_bad,adv/(nl_used*N));
  printf("jumps over a pass=%ld, with saddle on >=2 sites=%ld; searches=%ld, mean nodes closed=%.0f, overflow flag=%ld (in rest tests %ld, in the 3-Gamma pass search %ld)\n",njump,njump2,nsearch,(double)nclosedtot/nsearch,overflow,ovf_rest,ovf_obs);
  printf("redrawn ahead, still at rest: %ld ; same final state: %ld ; same whole trajectory: %ld\n",n_rest,n_rest_same,n_rest_traj);
  printf("landscapes in which an earlier state had examined cells that were redrawn: %ld of %ld (mean depth %.1f cells); still-at-rest redraws in those: %ld, same trajectory: %ld\n",n_nt,nl_used,n_nt?(double)looksum/n_nt:0.0,n_rest_nt,n_rest_nt_same);
  printf("redrawn ahead, not at rest: %ld ; of those rerun, same final state: %ld\n",n_not,n_not_same);
  printf("control (one cell behind redrawn): %ld ; final state changed: %ld\n",n_ctl,n_ctl_diff);
  if(brute) printf("brute-force definition checked on %ld updates, agreed on %ld\n",br_n,br_ok);
  if(fo) fclose(fo); return 0; }

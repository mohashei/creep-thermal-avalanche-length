// ms.c -- Brownian force ring, heights on a fine grid h, rule at barrier resolution Gamma,
// searched with hat-shaped moves at several scales b (windows of Wc coarse nodes).
// A coarse move is a sequence of unit moves of single sites, and every configuration on the way is counted,
// so a barrier found here is the barrier of a real path: the search can miss an exit, it cannot invent one.
// usage: ./ms N c m2 h Gamma seed nevents outfile Wc STEP Lmax b1 [b2 b3 b4]
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#include <string.h>
#define MAXN 256
#define HB 22
#define HC (1u<<HB)
#define MAXNODES 2000000
#define MAXHEAP (3*MAXNODES)
#define MAXSC 4
#define MAXW 8
static int N,STEP=4,Wc=5,nsc,bs[MAXSC]; static double c,m2,h,Gam;
static double *F[MAXN]; static long Lmax,kx[MAXN]; static double w;
static int foff[MAXN]; static int cv,cb;
typedef struct { uint64_t k; double dA,key; int dS,sad,sadS; unsigned char closed; } Node;
typedef struct { double key; float k2; int idx; } HE;
static Node *nd; static int nn; static int *ht; static unsigned *used; static int nused; static HE *hp; static int hn; static long ovf=0;
static uint64_t rs=88172645463325252ULL;
static double urand(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return (rs>>11)*(1.0/9007199254740992.0); }
static double grand(void){ double u=urand(),v=urand(); if(u<1e-300)u=1e-300; return sqrt(-2*log(u))*cos(6.283185307179586*v); }
static inline unsigned hsh(uint64_t a){ uint64_t x=a*0x9E3779B97F4A7C15ULL; x^=x>>29; x*=0xBF58476D1CE4E5B9ULL; x^=x>>32; return (unsigned)(x&(HC-1)); }
static inline int lt(HE a,HE b){ return a.key<b.key || (a.key==b.key && a.k2<b.k2); }
static void hpush(double key,double k2,int idx){ if(hn>=MAXHEAP){ovf=1;return;} int i=hn++; HE e={key,(float)k2,idx}; while(i>0){ int p=(i-1)/2; if(lt(e,hp[p])){hp[i]=hp[p]; i=p;} else break; } hp[i]=e; }
static HE hpop(void){ HE top=hp[0]; HE e=hp[--hn]; int i=0; for(;;){ int l=2*i+1,r=l+1,m=i; HE b=e; if(l<hn&&lt(hp[l],b)){m=l;b=hp[l];} if(r<hn&&lt(hp[r],b)){m=r;b=hp[r];} if(m==i)break; hp[i]=hp[m]; i=m; } hp[i]=e; return top; }
static void reset(void){ for(int i=0;i<nused;i++) ht[used[i]]=-1; nused=0; nn=0; hn=0; }
static int find(uint64_t a){ unsigned x=hsh(a); for(;;){ int j=ht[x]; if(j<0){ if(nn>=MAXNODES){ovf=1;return -1;} ht[x]=nn; used[nused++]=x; nd[nn].k=a; nd[nn].closed=0; nd[nn].key=1e300; return nn++; } if(nd[j].k==a) return j; x=(x+1)&(HC-1); } }
static inline void unpack(uint64_t a,unsigned char*d){ for(int i=0;i<8;i++){ d[i]=a&255; a>>=8; } }
static inline uint64_t pack(const unsigned char*d){ uint64_t x=0; for(int i=7;i>=0;i--) x=(x<<8)|d[i]; return x; }
static inline int md(int j){ return ((j%N)+N)%N; }
static inline double dE1(int i,int dir){ long ka=kx[i]+foff[i]; double e=0;
  if(N>=3){ long kp=kx[md(i+1)]+foff[md(i+1)], kq=kx[md(i-1)]+foff[md(i-1)]; e+=0.5*c*h*h*(2.0*dir*(ka-kp)+1.0)+0.5*c*h*h*(2.0*dir*(ka-kq)+1.0); }
  else if(N==2){ long kp=kx[1-i]+foff[1-i]; e+=0.5*c*h*h*(2.0*dir*(ka-kp)+1.0); }
  e+=0.5*m2*h*(2.0*dir*(h*ka-w)+h); if(dir>0) e-=h*F[i][ka]; else e+=h*F[i][ka-1]; return e; }
static void clearfoff(void){ for(int j=cv-cb;j<=cv+Wc*cb;j++) foff[md(j)]=0; }
static void setfoff(const unsigned char*a){ clearfoff(); for(int q=0;q<Wc;q++) if(a[q]) for(int d=-(cb-1);d<=cb-1;d++) foff[md(cv+q*cb+d)]+=a[q]*(STEP*(cb-abs(d))/cb); }
// coarse move of node q by dir, as unit moves; foff is changed. vmax: largest search value on the way; sS: area there.
static void cmove(int q,int dir,int mode,double dA0,int dS0,double*dA1,int*dS1,double*vmax,int*sS){
  int p=cv+q*cb, ns=2*cb-1; double dA=dA0, vm=-1e300, unit=m2*h; int dS=dS0, vs=dS0;
  for(int tt=0;tt<STEP;tt++){ int t=(dir>0)?tt+1:STEP-tt;
    for(int z=0;z<ns;z++){ int zz=(dir>0)?z:ns-1-z; int dd=(zz==0)?0:(zz+1)/2; int sg=(zz%2)?1:-1;
      int nj=STEP*(cb-dd)/cb; if(nj<STEP-t+1) continue; int j=md(p+sg*dd);
      dA+=dE1(j,dir); foff[j]+=dir; dS+=dir;
      if(dS>0){ double val=(mode==0)?dA:(dA-Gam)/(unit*dS); if(val>vm){vm=val;vs=dS;} } } }
  *dA1=dA; *dS1=dS; *vmax=vm; *sS=vs; }
static int search(int mode,double*dwbest,int*act,int*sadn,int*sadS,long*nclosed){
  reset(); unsigned char a[MAXW]; memset(a,0,MAXW); int r=find(pack(a)); nd[r].dA=0; nd[r].dS=0; nd[r].sad=r; nd[r].sadS=0; nd[r].key=(mode==0)?0.0:-1e300; hpush(nd[r].key,0.0,r);
  double best=1e300, unit=m2*h; int bexit=-1,bact=0,bsad=-1,bsS=0; long ncl=0;
  while(hn>0){ HE e=hpop(); int n=e.idx; if(nd[n].closed) continue; if(e.key>nd[n].key) continue; nd[n].closed=1; ncl++;
    if(mode==0){ if(nd[n].key>Gam) break; if(nd[n].dA<-1e-13){ clearfoff(); *nclosed=ncl; return n; } }
    else { if(nd[n].key>=best) break; if(n!=r){ double sl=nd[n].dA/(unit*nd[n].dS); double cand=nd[n].key>sl?nd[n].key:sl; if(cand<best){ best=cand; bexit=n; bact=(nd[n].key>sl); bsad=nd[n].sad; bsS=nd[n].sadS; } } }
    unpack(nd[n].k,a);
    for(int q=0;q<Wc;q++) for(int dir=1;dir>=-1;dir-=2){ if(dir<0&&a[q]==0) continue; if(dir>0&&a[q]>=250){ovf=2;continue;}
      setfoff(a); double dA2,vm; int dS2,vs; cmove(q,dir,mode,nd[n].dA,nd[n].dS,&dA2,&dS2,&vm,&vs);
      a[q]+=dir; uint64_t kk=pack(a); a[q]-=dir; int j=find(kk); if(j<0){ clearfoff(); *nclosed=ncl; return -2; } if(nd[j].closed) continue;
      double nk; int s2,sS2; if(vm>nd[n].key){ nk=vm; s2=j; sS2=vs; } else { nk=nd[n].key; s2=nd[n].sad; sS2=nd[n].sadS; }
      if(nk<nd[j].key){ nd[j].key=nk; nd[j].dA=dA2; nd[j].dS=dS2; nd[j].sad=s2; nd[j].sadS=sS2; hpush(nk,dA2,j); } } }
  clearfoff(); *nclosed=ncl; if(mode==0) return -1; *dwbest=best; *act=bact; *sadn=bsad; *sadS=bsS; return bexit; }
int main(int argc,char**argv){
  if(argc<13){ fprintf(stderr,"usage: ms N c m2 h Gamma seed nevents outfile Wc STEP Lmax b1 [b2 ...]\n"); return 1; }
  N=atoi(argv[1]); c=atof(argv[2]); m2=atof(argv[3]); h=atof(argv[4]); Gam=atof(argv[5]); rs^=(uint64_t)atol(argv[6])*0x9E3779B97F4A7C15ULL; for(int i=0;i<20;i++)urand();
  long nev=atol(argv[7]); FILE*fo=fopen(argv[8],"w"); Wc=atoi(argv[9]); STEP=atoi(argv[10]); Lmax=atol(argv[11]); nsc=argc-12; for(int s=0;s<nsc;s++) bs[s]=atoi(argv[12+s]);
  for(int i=0;i<N;i++){ F[i]=malloc(sizeof(double)*Lmax); double f=0; for(long l=0;l<Lmax;l++){ 
#ifdef RF
      F[i][l]=RF*sqrt(0.2/h)*grand();   /* random field: independent force per grid cell; RF is the r.m.s. at grid 0.2, scaled so that the continuum strength RF^2*0.2 does not depend on h */
#else
      F[i][l]=f; f+=sqrt(2*h)*grand();
#endif
 } kx[i]=10; }
  nd=malloc(sizeof(Node)*MAXNODES); ht=malloc(sizeof(int)*HC); used=malloc(sizeof(unsigned)*MAXNODES); hp=malloc(sizeof(HE)*MAXHEAP);
  for(unsigned i=0;i<HC;i++) ht[i]=-1; nused=0; w=h*10; memset(foff,0,sizeof(foff));
  int NW=nsc*N; char *dirty=malloc(NW),*stale=malloc(NW); double *wsw=malloc(sizeof(double)*NW); int *actw=malloc(sizeof(int)*NW),*sSw=malloc(sizeof(int)*NW);
  double *Pw=malloc(sizeof(double)*NW),*spw=malloc(sizeof(double)*NW),*mxw=malloc(sizeof(double)*NW),*exw=malloc(sizeof(double)*NW);
  memset(dirty,1,NW); memset(stale,1,NW); long ev=0,ncl,kb[MAXN]; double maxlake=0; unsigned char a[MAXW];
  #define MARK(site) { for(int s=0;s<nsc;s++){ int b=bs[s]; for(int v=(site)-Wc*b-1;v<=(site)+b+1;v++){ int id=s*N+md(v); dirty[id]=1; stale[id]=1; } } }
  for(;;){
    for(;;){
      for(;;){ int bi=-1; double be=-1e-13; for(int i=0;i<N;i++){ double e=dE1(i,1); if(e<be){be=e;bi=i;} } if(bi<0)break; kx[bi]++; MARK(bi); }
      int any=0; for(int id=0;id<NW&&!any;id++) if(dirty[id]){ cb=bs[id/N]; cv=id%N; int s=search(0,0,0,0,0,&ncl); if(s==-2){ fprintf(stderr,"overflow in relax\n"); goto done; }
          if(s<0){ dirty[id]=0; continue; } unpack(nd[s].k,a); setfoff(a); for(int j=cv-cb;j<=cv+Wc*cb;j++){ int jj=md(j); if(foff[jj]){ kx[jj]+=foff[jj]; foff[jj]=0; MARK(jj); } } any=1; }
      if(!any) break; }
    for(int i=0;i<N;i++) if(kx[i]>Lmax-4000) goto done;
    if(ev>0){ double S=0; int nm=0; for(int i=0;i<N;i++){ S+=h*(kx[i]-kb[i]); nm+=(kx[i]>kb[i]); } fprintf(fo," %.6f %d\n",S,nm); }
    if(ev>=nev) break;
    for(int i=0;i<N;i++) kb[i]=kx[i];
    for(int id=0;id<NW;id++) if(stale[id]){ cb=bs[id/N]; cv=id%N; double dw; int act,sadn,sS; int ex=search(1,&dw,&act,&sadn,&sS,&ncl); if(ex<0){ fprintf(stderr,"no exit / overflow %ld\n",ovf); goto done; }
        wsw[id]=w+dw; actw[id]=act; sSw[id]=sS; exw[id]=h*nd[ex].dS; if(ncl>maxlake) maxlake=ncl; stale[id]=0;
        if(act){ unpack(nd[sadn].k,a); setfoff(a); double s1=0,s2=0,mx=0; int lo=1<<30,hi=-(1<<30); for(int j=cv-cb;j<=cv+Wc*cb;j++){ double x=h*foff[md(j)]; s1+=x; s2+=x*x; if(x>mx) mx=x; }
          for(int j=cv-cb;j<=cv+Wc*cb;j++){ double x=h*foff[md(j)]; if(x>=0.1*mx&&x>0){ if(j<lo)lo=j; if(j>hi)hi=j; } } clearfoff(); Pw[id]=(s2>0)?s1*s1/s2:0; spw[id]=(hi>=lo)?hi-lo+1:0; mxw[id]=mx; } else { Pw[id]=0; spw[id]=0; mxw[id]=0; } }
    int ib=0; for(int id=1;id<NW;id++) if(wsw[id]<wsw[ib]) ib=id;
    fprintf(fo,"%d %.9f %d %.5f %.5f %.4f %.0f %.4f",actw[ib],wsw[ib],bs[ib/N],h*sSw[ib],exw[ib],Pw[ib],spw[ib],mxw[ib]);
    double dw=wsw[ib]-w; w=wsw[ib]+1e-9*(1.0+fabs(dw)); for(int id=0;id<NW;id++) if(wsw[id]<=w) dirty[id]=1; ev++; }
done:
  fclose(fo); fprintf(stderr,"N=%d c=%g m2=%g h=%g Gam=%g Wc=%d STEP=%d events=%ld maxlake=%.0f overflow=%ld\n",N,c,m2,h,Gam,Wc,STEP,ev,maxlake,ovf); return 0; }

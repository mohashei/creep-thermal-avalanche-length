// droplet.c -- Brownian force model on a ring of N sites, heights on a grid,
// driven by a parabolic well, with the rule at barrier resolution Gamma.
// State = least forward-stable configuration (Theorem A of continuous_system.md).
// usage: ./droplet N c m2 delta Gamma seed nevents outfile
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#include <string.h>
#define MAXN 64
#define HB 23
#define HC (1u<<HB)
#define MAXNODES 3000000
#define MAXHEAP (3*MAXNODES)
static int N; static double c, m2, dl, Gam;
static double *F[MAXN]; static long Lmax;
static long kx[MAXN]; static double w; static int wl=0, WW=1; static double TB=1.0; static int LR=0; static double alpha=0, Jd[MAXN], Jtot=0, G[MAXN]; static long br_n=0,br_agree=0,br_meetstable=0,tr_n=0,tr_ok=0; static unsigned char dfull[MAXN];
typedef struct { uint64_t k0,k1; double dA, key; int dS, sad; unsigned char closed; } Node;
typedef struct { double key; float k2; int idx; } HE;
static Node *nd; static int nn; static int *ht; static unsigned *used; static int nused;
static HE *hp; static int hn; static long overflow_flag=0;
static uint64_t rs=88172645463325252ULL;
static double urand(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return (rs>>11)*(1.0/9007199254740992.0); }
static double grand(void){ double u=urand(),v=urand(); if(u<1e-300)u=1e-300; return sqrt(-2*log(u))*cos(6.283185307179586*v); }
static inline unsigned hsh(uint64_t a,uint64_t b){ uint64_t x=a*0x9E3779B97F4A7C15ULL ^ (b+0x7F4A7C15ULL)*0xC2B2AE3D27D4EB4FULL; x^=x>>29; x*=0xBF58476D1CE4E5B9ULL; x^=x>>32; return (unsigned)(x&(HC-1)); }
static inline int lt(HE a,HE b){ return a.key<b.key || (a.key==b.key && a.k2<b.k2); }
static void hpush(double key,double k2,int idx){ if(hn>=MAXHEAP){overflow_flag=1;return;} int i=hn++; HE e={key,(float)k2,idx};
  while(i>0){ int p=(i-1)/2; if(lt(e,hp[p])){hp[i]=hp[p]; i=p;} else break; } hp[i]=e; }
static HE hpop(void){ HE top=hp[0]; HE e=hp[--hn]; int i=0; for(;;){ int l=2*i+1,r=l+1,m=i; HE b=e;
    if(l<hn && lt(hp[l],b)){m=l;b=hp[l];} if(r<hn && lt(hp[r],b)){m=r;b=hp[r];} if(m==i)break; hp[i]=hp[m]; i=m; } hp[i]=e; return top; }
static void reset(void){ for(int i=0;i<nused;i++) ht[used[i]]=-1; nused=0; nn=0; hn=0; }
static int find(uint64_t a,uint64_t b,int create){ unsigned h=hsh(a,b);
  for(;;){ int j=ht[h]; if(j<0){ if(!create) return -1; if(nn>=MAXNODES){overflow_flag=1;return -1;}
      ht[h]=nn; used[nused++]=h; nd[nn].k0=a; nd[nn].k1=b; nd[nn].closed=0; nd[nn].key=1e300; return nn++; }
    if(nd[j].k0==a && nd[j].k1==b) return j; h=(h+1)&(HC-1); } }
static inline void unpack(const Node*n,unsigned char*d){ uint64_t a=n->k0,b=n->k1; for(int i=0;i<8;i++){d[i]=a&255;a>>=8;d[8+i]=b&255;b>>=8;} }
static inline void pack(const unsigned char*d,uint64_t*a,uint64_t*b){ uint64_t x=0,y=0; for(int i=7;i>=0;i--){x=(x<<8)|d[i]; y=(y<<8)|d[8+i];} *a=x;*b=y; }
// energy change (at the current w) for moving site i by dir, given offsets d
static inline double dAmove(int i,int dir){ long ka=kx[i]+dfull[i]; double e=0;
  if(LR){ double g=G[i]+dfull[i]*Jtot; for(int q=0;q<WW;q++){ int s2=(wl+q)%N; if(dfull[s2] && s2!=i){ int dd=abs(s2-i); if(dd>N-dd) dd=N-dd; g-=Jd[dd]*dfull[s2]; } } e+=dl*dl*(dir*g+0.5*Jtot); }
  else { int nb[2],nnb=0; if(N==2){nb[0]=1-i;nnb=1;} else if(N>=3){nb[0]=(i+1)%N; nb[1]=(i+N-1)%N; nnb=2;}
  for(int q=0;q<nnb;q++){ long kj=kx[nb[q]]+dfull[nb[q]]; e+=0.5*c*dl*dl*(2.0*dir*(ka-kj)+1.0); } }
  e+=0.5*m2*dl*(2.0*dir*(dl*ka-w)+dl);
  if(dir>0) e-=dl*F[i][ka]; else e+=dl*F[i][ka-1];
  return e; }
// mode 0: fixed w, minimax in energy, band Gam. returns node index of first sink, or -1 if forward-stable.
// mode 1: parametric in w. returns exit node; *dwbest = advance of the well; *act=1 if a saddle binds; *sadn = saddle node.
static int search(int mode,double*dwbest,int*act,int*sadn,long*nclosed){
  reset(); unsigned char d[16]; memset(d,0,16); uint64_t a,b; pack(d,&a,&b);
  int r=find(a,b,1); nd[r].dA=0; nd[r].dS=0; nd[r].sad=r; nd[r].key=(mode==0)?0.0:-1e300; hpush(nd[r].key,0.0,r);
  double best=1e300; int bexit=-1,bact=0,bsad=-1; long ncl=0; double unit=m2*dl;
  while(hn>0){ HE e=hpop(); int n=e.idx; if(nd[n].closed) continue; if(e.key>nd[n].key) continue; nd[n].closed=1; ncl++;
    if(mode==0){ if(nd[n].key>Gam) break; if(nd[n].dA<-1e-13){ *nclosed=ncl; return n; } }
    else { if(nd[n].key>=best) break;
      if(n!=r){ double sl=nd[n].dA/(unit*nd[n].dS); double cand=nd[n].key>sl?nd[n].key:sl;
        if(cand<best){ best=cand; bexit=n; bact=(nd[n].key>sl); bsad=nd[n].sad; } } }
    unpack(&nd[n],d); for(int q=0;q<WW;q++) dfull[(wl+q)%N]=d[q];
    for(int q=0;q<WW;q++) for(int dir=1;dir>=-1;dir-=2){ int i=(wl+q)%N;
      if(dir<0 && d[q]==0) continue; if(dir>0 && d[q]>=250){ overflow_flag=2; continue; }
      double dA2=nd[n].dA+dAmove(i,dir); d[q]+=dir; pack(d,&a,&b); d[q]-=dir;
      int j=find(a,b,1); if(j<0) { for(int q2=0;q2<WW;q2++) dfull[(wl+q2)%N]=0; *nclosed=ncl; return -2; } if(nd[j].closed) continue;
      int dS2=nd[n].dS+dir; double val,nk; int sad2;
      if(mode==0){ val=dA2; } else { val=(dA2-Gam)/(unit*dS2); }
      if(val>nd[n].key){ nk=val; sad2=j; } else { nk=nd[n].key; sad2=nd[n].sad; }
      if(nk<nd[j].key){ nd[j].key=nk; nd[j].dA=dA2; nd[j].dS=dS2; nd[j].sad=sad2; hpush(nk,TB*dA2,j); }
    }
    for(int q=0;q<WW;q++) dfull[(wl+q)%N]=0; }
  *nclosed=ncl; if(mode==0) return -1; *dwbest=best; *act=bact; *sadn=bsad; return bexit; }
static void recompG(void){ if(!LR) return; for(int i=0;i<N;i++){ double g=0; for(int j=0;j<N;j++) if(j!=i){ int dd=abs(i-j); if(dd>N-dd) dd=N-dd; g+=Jd[dd]*(double)(kx[i]-kx[j]); } G[i]=g; } }
static void bump(int i,long n){ kx[i]+=n; if(LR){ G[i]+=n*Jtot; for(int j=0;j<N;j++) if(j!=i){ int dd=abs(i-j); if(dd>N-dd) dd=N-dd; G[j]-=n*Jd[dd]; } } }
static double energy_of(const int*o){ double e=0; for(int i=0;i<N;i++) dfull[i]=0; for(int i=0;i<N;i++){ for(int t=0;t<o[i];t++){ e+=dAmove(i,1); dfull[i]++; } } for(int i=0;i<N;i++) dfull[i]=0; return e; }
int main(int argc,char**argv){
  if(argc<10){ fprintf(stderr,"usage: droplet2 N c m2 delta Gamma seed nevents outfile W\n"); return 1; }
  N=atoi(argv[1]); c=atof(argv[2]); m2=atof(argv[3]); dl=atof(argv[4]); Gam=atof(argv[5]); rs^=(uint64_t)atol(argv[6])*0x9E3779B97F4A7C15ULL; for(int i=0;i<20;i++)urand();
  long nev=atol(argv[7]); if(getenv("TB")) TB=atof(getenv("TB")); if(getenv("ALPHA")){ LR=1; alpha=atof(getenv("ALPHA")); } FILE*fo=fopen(argv[8],"w"); WW=atoi(argv[9]); if(WW>N)WW=N; if(WW>16){fprintf(stderr,"W<=16\n");return 1;} double sigma=1.0;
  int NWIN=(WW>=N)?1:N;
  Lmax=1500000; if(N>16) Lmax=600000; for(int i=0;i<N;i++){ F[i]=malloc(sizeof(double)*Lmax); double f=0; for(long l=0;l<Lmax;l++){ 
#ifdef RF
      F[i][l]=RF*grand();              /* random field on the grid: independent force in every cell, r.m.s. RF */
#else
      F[i][l]=f; f+=sqrt(2*sigma*dl)*grand();
#endif
 } kx[i]=10; }
  nd=malloc(sizeof(Node)*MAXNODES); ht=malloc(sizeof(int)*HC); used=malloc(sizeof(unsigned)*MAXNODES); hp=malloc(sizeof(HE)*MAXHEAP);
  for(unsigned i=0;i<HC;i++) ht[i]=-1; nused=0; w=dl*10; memset(dfull,0,sizeof(dfull));
  if(LR){ double Z=0; for(int j=1;j<N;j++){ int dd=j; if(dd>N-dd) dd=N-dd; Z+=pow((double)dd,-(1.0+alpha)); } for(int d2=1;d2<=N/2;d2++) Jd[d2]=2.0*c*pow((double)d2,-(1.0+alpha))/Z; Jtot=2.0*c; recompG(); }
  double Icum=0, wprev=w; long cn=0; double c_band=0,c_lake=0,c_sink=0,c_sinkfar=0;
  int dirty[MAXN], stale[MAXN]; double wsw[MAXN]; int actw[MAXN]; unsigned char sadw[MAXN][16], exw[MAXN][16]; long lakew[MAXN];
  for(int i=0;i<N;i++){ dirty[i]=1; stale[i]=1; }
  double ubprev=0; long ev=0, nsub=0; double maxlake=0; unsigned char d[16]; long kb[MAXN]; long ncl;
  #define MARK(site) { if(LR){ for(int ww=0;ww<NWIN;ww++){ dirty[ww]=1; stale[ww]=1; } } else for(int q=-WW;q<=1;q++){ int ww=((site)+q+2*N)%N; if(NWIN==1) ww=0; dirty[ww]=1; stale[ww]=1; } }
  for(;;){
    // relax at fixed w
    for(;;){
      for(;;){ int bi=-1; double be=-1e-13; for(int i=0;i<N;i++){ double e=dAmove(i,1); if(e<be){be=e;bi=i;} } if(bi<0)break; bump(bi,1); MARK(bi); }
      int any=0; for(int v=0;v<NWIN;v++) if(dirty[v]){ wl=v; int s=search(0,0,0,0,&ncl); if(s==-2){ fprintf(stderr,"node overflow in relax\n"); goto done; }
          if(s<0){ dirty[v]=0; continue; } unpack(&nd[s],d); for(int q=0;q<WW;q++) if(d[q]){ int i=(v+q)%N; bump(i,d[q]); MARK(i); } nsub++; any=1; break; }
      if(!any){ int left=0; for(int v=0;v<NWIN;v++) left+=dirty[v]; if(!left) break; } }
    for(int i=0;i<N;i++) if(kx[i]>Lmax-2000) goto done;
    if(getenv("BRUTE") && ev>0){ int R=atoi(getenv("BRUTE")); long ks[MAXN]; int ok=1; for(int i=0;i<N;i++){ ks[i]=kx[i]; if(kx[i]-kb[i]>R-8) ok=0; }
      if(ok){ long mn[MAXN]; for(int i=0;i<N;i++) mn[i]=1<<30; long tot=1; for(int i=0;i<N;i++) tot*=(R+1);
        for(long t=0;t<tot;t++){ long tt=t; int o[MAXN]; for(int i=0;i<N;i++){ o[i]=tt%(R+1); tt/=(R+1); kx[i]=kb[i]+o[i]; } recompG();
          wl=0; int s=search(0,0,0,0,&ncl); if(s==-1){ for(int i=0;i<N;i++) if(o[i]<mn[i]) mn[i]=o[i]; } }
        for(int i=0;i<N;i++) kx[i]=kb[i]+mn[i]; recompG(); wl=0; int s=search(0,0,0,0,&ncl); int eq=1; for(int i=0;i<N;i++) if(kb[i]+mn[i]!=ks[i]) eq=0;
        br_n++; if(s==-1) br_meetstable++; if(eq) br_agree++; }
      for(int i=0;i<N;i++) kx[i]=ks[i]; recompG(); }
    if(getenv("COUNT") && ev>20 && ev%5==0){ int R=atoi(getenv("COUNT")); wl=0; long lk; search(0,0,0,0,&lk);
      long tot=1; for(int i=0;i<N;i++) tot*=(R+1); long nb_=0,ns_=0,nsf=0; int o[MAXN];
      for(long t=1;t<tot;t++){ long tt=t; for(int i=0;i<N;i++){ o[i]=tt%(R+1); tt/=(R+1); } double e=energy_of(o);
        if(e<-1e-12){ ns_++; } else if(e<=Gam) nb_++; }
      cn++; c_band+=nb_; c_lake+=lk-1; c_sink+=ns_; (void)nsf; }
    if(ev>0){ double S=0; int nm=0; for(int i=0;i<N;i++){ S+=dl*(kx[i]-kb[i]); nm+=(kx[i]>kb[i]); } fprintf(fo," %.6f %ld %d %.9f %.6f\n",S,nsub,nm,Icum,ubprev); }
    if(ev>=nev) break;
    for(int i=0;i<N;i++) kb[i]=kx[i]; nsub=0;
    for(int v=0;v<NWIN;v++) if(stale[v]){ wl=v; double dw; int act,sadn; int ex=search(1,&dw,&act,&sadn,&ncl);
        if(ex<0){ fprintf(stderr,"no exit / overflow (%ld)\n",overflow_flag); goto done; }
        wsw[v]=w+dw; actw[v]=act; lakew[v]=ncl; unpack(&nd[ex],exw[v]); if(act) unpack(&nd[sadn],sadw[v]); else memset(sadw[v],0,16); stale[v]=0; if(ncl>maxlake) maxlake=ncl; }
    int vb=0; for(int v=1;v<NWIN;v++) if(wsw[v]<wsw[vb]) vb=v;
    { double ub=0; for(int i=0;i<N;i++) ub+=dl*kx[i]; ub/=N; double a1=wsw[vb]-ub, a0=wprev-ub; Icum+=0.5*(a1*a1-a0*a0); ubprev=ub; wprev=wsw[vb]; }
    double Sx=0; for(int q=0;q<WW;q++) Sx+=dl*exw[vb][q];
    fprintf(fo,"%d %.9f %.5f %ld",actw[vb],wsw[vb],Sx,lakew[vb]);
    for(int q=0;q<WW;q++) fprintf(fo," %d",sadw[vb][q]);
    if(getenv("BRUTE")){ double wk=w; w=wsw[vb]-1e-7*(1.0+fabs(wsw[vb]-wk)); int bad=0; for(int v=0;v<NWIN;v++){ wl=v; if(search(0,0,0,0,&ncl)!=-1) bad=1; } tr_n++; if(!bad) tr_ok++; w=wk; }
    double dw=wsw[vb]-w; w=wsw[vb]+1e-9*(1.0+fabs(dw)); for(int v=0;v<NWIN;v++) dirty[v]=1; ev++; }
done:
  if(getenv("COUNT")) fprintf(stderr,"COUNT: states %ld; configurations ahead in the box with energy in the band %.1f; of these reachable (lake) %.1f; configurations lower than the state %.1f\n",cn,c_band/cn,c_lake/cn,c_sink/cn);
  if(getenv("BRUTE")) fprintf(stderr,"BRUTE: avalanches checked %ld; least forward-stable configuration is itself stable %ld; equal to the state reached %ld; triggers checked %ld, stable just before %ld\n",br_n,br_meetstable,br_agree,tr_n,tr_ok);
  fclose(fo); fprintf(stderr,"N=%d W=%d c=%g m2=%g dl=%g Gam=%g events=%ld maxlake=%.0f overflow=%ld\n",N,WW,c,m2,dl,Gam,ev,maxlake,overflow_flag); return 0; }

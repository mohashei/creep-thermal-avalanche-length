// Exits from one cell of the cusp chain = level crossings of a stationary Ornstein-Uhlenbeck vector.
// Ring of N sites, du_i = [-(kap+m2) u_i + c (u_{i+1}+u_{i-1}-2u_i)] dt + sqrt(2 T dt) xi,  eta = 1.  No absorption: the cell is kept.
// Every upward crossing of the level x by any site is recorded; the rate of well-separated crossings is read from the
// exponential tail of the gaps between successive crossings (gaps longer than tc), which is free of recrossing clusters.
// usage: ouexit N c m2 T x dt nev seed
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint64_t s[2];
static inline uint64_t nx(void){ uint64_t a=s[0],b=s[1]; s[0]=b; a^=a<<23; s[1]=a^b^(a>>17)^(b>>26); return s[1]+b; }
static inline double gauss(void){ static int have=0; static double sp; if(have){have=0;return sp;} double u1=((nx()>>11)+0.5)/9007199254740992.0,u2=((nx()>>11)+0.5)/9007199254740992.0; double r=sqrt(-2*log(u1)); sp=r*sin(6.283185307179586*u2); have=1; return r*cos(6.283185307179586*u2); }
int main(int ac,char**av){ int N=atoi(av[1]); double c=atof(av[2]),m2=atof(av[3]),T=atof(av[4]),x=atof(av[5]),dt=atof(av[6]); long nev=atol(av[7]); s[0]=atoll(av[8])*0x9E3779B97F4A7C15ULL+1; s[1]=0x2545F4914F6CDD1DULL;
  double kap=1.0, b=kap+m2+2*c, G0=(N==1)?1.0/(kap+m2):1/sqrt(b*b-4*c*c), sq=sqrt(2*T*dt);
  double *u=calloc(N,8),*un=calloc(N,8); char*up=calloc(N,1); double t=0,tl=-1; long ng=0, nall=0, ndbl=0; double tc[3]={0.5,1.0,2.0}; long cnt[3]={0,0,0}; double sum[3]={0,0,0}; int lasti=-1;
  long nb=(long)(20.0/dt); for(long k=0;k<nb;k++){ for(int i=0;i<N;i++){ int ip=(i+1)%N, im=(i+N-1)%N; double lap=(N==1)?0:c*(u[ip]+u[im]-2*u[i]); un[i]=u[i]+dt*(-(kap+m2)*u[i]+lap)+sq*gauss(); } double*tmp=u;u=un;un=tmp; }
  for(int i=0;i<N;i++) up[i]=(u[i]>=x);
  while(cnt[1]<nev){ for(int i=0;i<N;i++){ int ip=(i+1)%N, im=(i+N-1)%N; double lap=(N==1)?0:c*(u[ip]+u[im]-2*u[i]); un[i]=u[i]+dt*(-(kap+m2)*u[i]+lap)+sq*gauss(); } double*tmp=u;u=un;un=tmp; t+=dt;
    for(int i=0;i<N;i++){ char a=(u[i]>=x); if(a&&!up[i]){ nall++; if(tl>=0){ double g=t-tl; for(int k=0;k<3;k++) if(g>tc[k]){ cnt[k]++; sum[k]+=g-tc[k]; } if(g<0.2&&N>1&&lasti>=0){ int d=abs(i-lasti); if(d>N/2)d=N-d; if(d==1) ndbl++; } } tl=t; lasti=i; ng++; } up[i]=a; } }
  double xe=x+0.5826*sq, kf=(xe/G0)/sqrt(2*3.141592653589793*T*G0)*exp(-xe*xe/(2*G0*T)), kf0=(x/G0)/sqrt(2*3.141592653589793*T*G0)*exp(-x*x/(2*G0*T));
  printf("N %d c %g T %g x %g dt %g  B/T %.2f  time %.0f crossings %ld (incl. recrossings)  neighbour pairs within 0.2: %ld\n",N,c,T,x,dt,x*x/(2*G0*T),t,nall,ndbl);
  for(int k=0;k<3;k++){ double kt=cnt[k]/sum[k]; printf("   tail of gaps > %.1f: %ld gaps, rate of separated crossings per site = %.5f +- %.5f ;  formula (level corrected for the time step) %.5f, ratio %.3f ;  uncorrected formula %.5f\n",tc[k],cnt[k],kt/N,kt/N/sqrt((double)cnt[k]),kf,kt/N/kf,kf0); }
  return 0; }

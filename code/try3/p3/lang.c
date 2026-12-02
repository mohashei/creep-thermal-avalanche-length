// Langevin dynamics of the same ring (same disorder as cusp.c): eta du/dt = -kap(u-a) + c lap u + m2 (w-u) + noise, w = w0 + v t.
// Writes the lag Y = (hopped mass)/N - w averaged in bins of 0.25 in w, in the same convention as the trace of cusp.c.
// usage: lang N m2 c T v dt W seedD seedN out      (starts at w0 = FINIT/th in well 0, like cusp.c)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include "dis.h"
#define FINIT 0.38
static uint64_t s[2]; static inline uint64_t nxt(void){ uint64_t a=s[0],b=s[1]; s[0]=b; a^=a<<23; s[1]=a^b^(a>>17)^(b>>26); return s[1]+b; }
int main(int ac,char**av){ int N=atoi(av[1]); double m2=atof(av[2]),c=atof(av[3]),T=atof(av[4]),v=atof(av[5]),dt=atof(av[6]),W=atof(av[7]); uint64_t sD=atoll(av[8]); s[0]=atoll(av[9])*0x9E3779B97F4A7C15ULL+1; s[1]=0x1234567ULL;
  double kap=1, th=m2/(kap+m2), w0=FINIT/th, dtr=0.25; long nb=(long)(W/dtr)+2; double*tr=calloc(nb,8),*cnt=calloc(nb,8);
  double*u=malloc(8*N),*a=malloc(8*N),*Df=malloc(8*N),*Db=malloc(8*N),*f=malloc(8*N); long*n=calloc(N,sizeof(long)); double M=0;
  for(int i=0;i<N;i++){ a[i]=offset0(sD,i); Df[i]=spacing(sD,i,0); Db[i]=spacing(sD,i,-1); u[i]=a[i]; }
  double amp=sqrt(2*T*dt)*sqrt(12.0), w=w0; long nst=(long)(W/(v*dt)); 
  for(long st=0;st<nst;st++){ w=w0+v*dt*st;
    for(int i=0;i<N;i++){ int ip=i+1==N?0:i+1, im=i==0?N-1:i-1; f[i]=-kap*(u[i]-a[i])+c*(u[ip]+u[im]-2*u[i])+m2*(w-u[i]); }
    for(int i=0;i<N;i++){ u[i]+=dt*f[i]+amp*((nxt()>>11)*(1.0/9007199254740992.0)-0.5);
      while(u[i]>a[i]+0.5*Df[i]){ M+=Df[i]; a[i]+=Df[i]; n[i]++; Db[i]=Df[i]; Df[i]=spacing(sD,i,n[i]); }
      while(u[i]<a[i]-0.5*Db[i]){ M-=Db[i]; a[i]-=Db[i]; n[i]--; Df[i]=Db[i]; Db[i]=spacing(sD,i,n[i]-1); } }
    long ib=(long)((w-w0)/dtr); tr[ib]+=M/N-w; cnt[ib]+=1; }
  FILE*fo=fopen(av[10],"wb"); for(long ib=0;ib<nb;ib++) tr[ib]=cnt[ib]>0?tr[ib]/cnt[ib]:0; fwrite(tr,8,nb,fo); fclose(fo); return 0; }

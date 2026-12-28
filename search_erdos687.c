#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
static unsigned long long rngs;
static unsigned rnd(){ rngs^=rngs<<13; rngs^=rngs>>7; rngs^=rngs<<17; return (unsigned)(rngs>>32); }
static double rndd(){ return (rnd()>>8)*(1.0/16777216.0); }
int K,L; int *pr,*a,*best_a; short *cover; int unc;
void apply_move(int i,int na){
 int p=pr[i], oa=a[i]; if(oa==na) return;
 for(int j=oa==0?p:oa;j<=L;j+=p){ if(--cover[j]==0) unc++; }
 for(int j=na==0?p:na;j<=L;j+=p){ if(cover[j]==0) unc--; cover[j]++; }
 a[i]=na;
}
int delta_move(int i,int na){
 int p=pr[i], oa=a[i]; if(oa==na) return 0; int d=0;
 for(int j=oa==0?p:oa;j<=L;j+=p) if(cover[j]==1) d++;
 for(int j=na==0?p:na;j<=L;j+=p) if(cover[j]==0) d--;
 return d;
}
int main(int argc,char**argv){
 K=atoi(argv[1]); L=atoi(argv[2]); double seconds=atof(argv[3]); rngs=strtoull(argv[4],0,10)|1;
 pr=malloc(K*sizeof(int)); a=malloc(K*sizeof(int)); best_a=malloc(K*sizeof(int)); cover=calloc(L+1,sizeof(short));
 int cnt=0; for(int n=2;cnt<K;n++){int isp=1; for(int i=0;i<cnt&&(long long)pr[i]*pr[i]<=n;i++) if(n%pr[i]==0){isp=0;break;} if(isp) pr[cnt++]=n;}
 struct timespec t0,t1; clock_gettime(CLOCK_MONOTONIC,&t0);
 int global_best=1e9;
 long long total_moves=0;
 while(1){
  // restart: random residues, coordinate descent few passes via best response sampling? just random
  memset(cover,0,(L+1)*sizeof(short)); unc=L;
  for(int i=0;i<K;i++){ a[i]=rnd()%pr[i]; int p=pr[i]; for(int j=a[i]==0?p:a[i];j<=L;j+=p){ if(cover[j]==0) unc--; cover[j]++; } }
  double T0=2.0,T1=0.05;
  long long moves=2000000LL*K/300; if(moves<500000) moves=500000;
  for(long long m=0;m<moves && unc>0;m++){
   double frac=(double)m/moves; double T=T0*pow(T1/T0,frac);
   int i,na;
   if(rndd()<0.85){
     // pick random uncovered point by rejection
     int u=0; for(int t=0;t<50;t++){int cand=1+rnd()%L; if(cover[cand]==0){u=cand;break;}}
     if(!u) continue;
     // pick prime biased: uniform in index, sometimes large
     i=rnd()%K; na=u%pr[i];
   } else { i=rnd()%K; na=rnd()%pr[i]; }
   int d=delta_move(i,na);
   if(d<=0 || rndd()<exp(-d/T)) apply_move(i,na);
   total_moves++;
   if((m&0x3FFFF)==0){ clock_gettime(CLOCK_MONOTONIC,&t1); if(t1.tv_sec-t0.tv_sec+(t1.tv_nsec-t0.tv_nsec)*1e-9>seconds) goto done; }
  }
  if(unc<global_best){ global_best=unc; memcpy(best_a,a,K*sizeof(int)); clock_gettime(CLOCK_MONOTONIC,&t1); printf("best unc=%d t=%.1f moves=%lld\n",unc,t1.tv_sec-t0.tv_sec+(t1.tv_nsec-t0.tv_nsec)*1e-9,total_moves); fflush(stdout); if(unc==0) break; }
  clock_gettime(CLOCK_MONOTONIC,&t1); if(t1.tv_sec-t0.tv_sec+(t1.tv_nsec-t0.tv_nsec)*1e-9>seconds) break;
 }
 done:
 printf("FINAL K=%d L=%d unc=%d moves=%lld\n",K,L,global_best,total_moves);
 if(global_best<1e9){ printf("RESIDUES"); for(int i=0;i<K;i++) printf(" %d",best_a[i]); printf("\n"); }
 return 0;
}

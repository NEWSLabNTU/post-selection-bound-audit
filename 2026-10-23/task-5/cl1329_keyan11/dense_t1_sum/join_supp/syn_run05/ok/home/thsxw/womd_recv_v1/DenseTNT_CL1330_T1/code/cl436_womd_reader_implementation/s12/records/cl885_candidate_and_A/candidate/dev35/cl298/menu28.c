/* PC synthetic timing only. Row-major [menu,30,2] against [queries,30,2].
   Each lane owns its own 30-frame reduction. No fast-math or FMA. */
#include <immintrin.h>
#include <math.h>
#include <omp.h>
typedef __m256d vec;
static inline vec frame(const double *a, const double *b) {
    vec lo=_mm256_sub_pd(_mm256_loadu_pd(a),_mm256_loadu_pd(b));
    vec hi=_mm256_sub_pd(_mm256_loadu_pd(a+4),_mm256_loadu_pd(b+4));
    vec p=_mm256_mul_pd(lo,lo), q=_mm256_mul_pd(hi,hi);
    return _mm256_sqrt_pd(_mm256_permute4x64_pd(_mm256_hadd_pd(p,q),0xd8));
}
static inline double reduce30(const double *a,const double *b) {
    vec x=frame(a,b), y=frame(a+8,b+8);
    for(int k=16;k<48;k+=16){
        x=_mm256_add_pd(x,frame(a+k,b+k));
        y=_mm256_add_pd(y,frame(a+k+8,b+k+8));
    }
    double p[4],r[4];
    _mm256_storeu_pd(p,x);_mm256_storeu_pd(r,y);
    double z=((p[0]+p[1])+(p[2]+p[3]))+((r[0]+r[1])+(r[2]+r[3]));
    double v[4];
    _mm256_storeu_pd(v,frame(a+48,b+48));
    for(int k=0;k<4;k++) z+=v[k];
    for(int k=56;k<60;k+=2){
        double dx=a[k]-b[k],dy=a[k+1]-b[k+1];
        z+=sqrt(dx*dx+dy*dy);
    }
    return (1000.*z)/30.;
}
void ade(const double *a,const double *b,double *c,int n,int m,int threads){
    #pragma omp parallel for schedule(static) num_threads(threads) if(threads>1 && m*n>=4096)
    for(int j=0;j<m;j++)
        for(int i=0;i<n;i++)c[j*n+i]=reduce30(a+60*i,b+60*j);
}

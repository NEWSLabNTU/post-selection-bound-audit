// SUPP04 B3 in-process CPU kernel. In the candidate module directory on Linux:
// g++ -O3 -std=c++17 -fopenmp -march=native -ffp-contract=off -fno-fast-math -fno-math-errno -fPIC -shared paired_cpu.cpp -o paired_cpu.so
// No Python headers, fast math, fused multiply-add, subprocess or input/output files.
#include <algorithm>
#include <cmath>
#include <cstddef>
#include <cstdint>
#include <limits>
#include <utility>
#include <vector>
#ifdef _OPENMP
#include <omp.h>
#endif
#if defined(__AVX__) || defined(__AVX2__)
#include <immintrin.h>
#define FOUR_LANES 1
#endif
#ifdef _WIN32
#define EXPORT extern "C" __declspec(dllexport)
#else
#define EXPORT extern "C" __attribute__((visibility("default")))
#endif
#ifdef __FAST_MATH__
#error Strict double precision is required
#endif

namespace {
using std::size_t;
using Pair = std::pair<double,double>;
static_assert(sizeof(double)==8 && std::numeric_limits<double>::is_iec559,"binary64");
inline double norm(double x,double y){return std::sqrt(x*x+y*y);}
inline int workers(int jobs){
#ifdef _OPENMP
    return std::min({14,omp_get_max_threads(),jobs});
#else
    return 1;
#endif
}
inline int slot(){
#ifdef _OPENMP
    return omp_get_thread_num();
#else
    return 0;
#endif
}

double bound(const double* z,int n,int step,double x,double y){
    double sx=0,sy=0;
    int hit=0;
    for(int j=0;j<n;++j){
        const double* p=z+size_t(j)*step;
        double a=x-p[0],b=y-p[1],r=norm(a,b);
        if(r==0){++hit;continue;}
        sx+=a/r;sy+=b/r;
    }
    double len=norm(sx,sy);
    if(len<=hit)return 0;
    double gap=-std::numeric_limits<double>::infinity();
    for(int j=0;j<n;++j){
        const double* p=z+size_t(j)*step;
        gap=std::max(gap,sx*(x-p[0])+sy*(y-p[1]));
    }
    return (1-hit/len)*gap/n;
}

// Keep the original Newton, line search, vertex check and fallback in their
// original arithmetic order. Each cloud is independent of all menus.
Pair solve(const double* z,int n,int step,double* scratch){
    double x0=z[0],y0=z[1],dx=0,dy=0,x=0,y=0;
    for(int i=0;i<n;++i){
        const double* p=z+size_t(i)*step;
        x+=p[0];y+=p[1];
        if(dx==0 && dy==0){dx=p[0]-x0;dy=p[1]-y0;}
    }
    if(dx==0 && dy==0)return {x0,y0};
    bool line=true;
    for(int i=0;i<n;++i){
        const double* p=z+size_t(i)*step;
        if((p[0]-x0)*dy!=(p[1]-y0)*dx){line=false;break;}
    }
    if(line){
        double* xs=scratch;
        double* ys=xs+n;
        for(int i=0;i<n;++i){
            const double* p=z+size_t(i)*step;
            xs[i]=p[0];ys[i]=p[1];
        }
        std::sort(xs,xs+n);std::sort(ys,ys+n);
        return {(xs[n/2]+xs[(n-1)/2])*.5,(ys[n/2]+ys[(n-1)/2])*.5};
    }
    x/=n;y/=n;
    int prev=-1;
    for(int turn=0;turn<2048;++turn){
        double sx=0,sy=0,w=0,a=0,b=0,c=0,obj=0,mind=std::numeric_limits<double>::max(),maxd=0;
        int hit=0,at=-1;
        for(int i=0;i<n;++i){
            const double* p=z+size_t(i)*step;
            double u=x-p[0],v=y-p[1],r=norm(u,v);
            if(r<mind){mind=r;at=i;}
            if(r==0){++hit;continue;}
            maxd=std::max(maxd,r);
            double h=1/r;
            u*=h;v*=h;
            sx+=u;sy+=v;w+=h;
            a+=v*v*h;b-=u*v*h;c+=u*u*h;
            obj+=r;
        }
        double mag=norm(sx,sy);
        if(mag<=hit || (mag-hit)*maxd<=n*1e-13)return {x,y};
        if(at!=prev && mind<1e-5*std::max(1.,maxd)){
            prev=at;
            const double* p=z+size_t(at)*step;
            double e=bound(z,n,step,p[0],p[1]);
            if(e==0 || (e<1e-13 && e<bound(z,n,step,x,y)))return {p[0],p[1]};
        }
        double det=a*c-b*b;
        bool use_newton=hit==0 && det>1e-18*w*w;
        if(use_newton){
            dx=(c*sx-b*sy)/det;dy=(a*sy-b*sx)/det;
            if(norm(dx,dy)>.35*mind){
                bool ok=false;
                for(int j=0;j<14;++j){
                    double test=0;
                    for(int i=0;i<n;++i){
                        const double* p=z+size_t(i)*step;
                        test+=norm(x-dx-p[0],y-dy-p[1]);
                    }
                    if(test<=obj-0.0001*(dx*sx+dy*sy)){ok=true;break;}
                    dx*=.5;dy*=.5;
                }
                use_newton=ok;
            }
        }
        if(!use_newton){
            double s=(1-hit/mag)/w;
            dx=s*sx;dy=s*sy;
        }
        if(x-dx==x && y-dy==y)break;
        x-=dx;y-=dy;
    }
    return {x,y};
}

void med(const double* z,int clouds,int n,int stride,double* out){
    const int len=(n+stride-1)/stride,nt=workers(clouds);
    std::vector<double> work(size_t(nt)*len*2);
#pragma omp parallel for schedule(dynamic,1) num_threads(nt)
    for(int g=0;g<clouds;++g){
        double* dst=out+size_t(g)*61;
        double* scratch=work.data()+size_t(slot())*len*2;
        dst[60]=0;
        for(int f=0;f<60;f+=2){
            const double* p=z+size_t(g)*n*60+f;
            Pair m=solve(p,len,stride*60,scratch);
            dst[f]=m.first;dst[f+1]=m.second;
            dst[60]+=bound(p,len,stride*60,m.first,m.second)/30;
        }
    }
}

// Match the Vector256<double> per-frame lanes and the pairwise horizontal sum.
// Both rankings use the same interleaved shifted cloud and the same padding.
inline double sum4(const double* x){return (x[0]+x[1])+(x[2]+x[3]);}
#ifdef FOUR_LANES
inline __m256d dist4(const double* p,int pitch,__m256d x,__m256d y){
    __m256d a=_mm256_sub_pd(_mm256_loadu_pd(p),x);
    __m256d b=_mm256_sub_pd(_mm256_loadu_pd(p+pitch),y);
    return _mm256_sqrt_pd(_mm256_add_pd(_mm256_mul_pd(a,a),_mm256_mul_pd(b,b)));
}
#endif
inline Pair cost(const double* t,int pitch,int u,const double* m){
    double full[4]={},sub[4]={};
#ifdef FOUR_LANES
    __m256d all=_mm256_setzero_pd(),odd=all;
    for(int f=0;f<60;f+=2){
        __m256d x=_mm256_set1_pd(m[f]),y=_mm256_set1_pd(m[f+1]);
        __m256d part=_mm256_setzero_pd();
        const double* p=t+size_t(f)*pitch;
        int j=0;
        for(;j<u;j+=4)part=_mm256_add_pd(part,dist4(p+j,pitch,x,y));
        odd=_mm256_add_pd(odd,part);
        for(;j<pitch;j+=4)part=_mm256_add_pd(part,dist4(p+j,pitch,x,y));
        all=_mm256_add_pd(all,part);
    }
    _mm256_storeu_pd(full,all);_mm256_storeu_pd(sub,odd);
#else
    for(int f=0;f<60;f+=2){
        const double* p=t+size_t(f)*pitch;
        double part[4]={};
        int j=0;
        for(;j<u;++j)part[j%4]+=norm(p[j]-m[f],p[j+pitch]-m[f+1]);
        for(int k=0;k<4;++k)sub[k]+=part[k];
        for(;j<pitch;++j)part[j%4]+=norm(p[j]-m[f],p[j+pitch]-m[f+1]);
        for(int k=0;k<4;++k)full[k]+=part[k];
    }
#endif
    return {sum4(full),sum4(sub)};
}

void correction(const double* t,int pitch,int odd,int u,int n,
                double init,double* dst){
    double loss=0,err=0;
    for(int f=0;f<60;f+=2){
        const double* p=t+size_t(f)*pitch;
        double x=dst[6+f],y=dst[7+f],sx=0,sy=0,gap=0;
        int hit=0;
        for(int j=0;j<n;++j){
            int k=j<odd?j:j+u-odd;
            double a=x-p[k],b=y-p[k+pitch],r=norm(a,b);
            loss+=r;
            if(r==0)++hit;else{sx+=a/r;sy+=b/r;}
        }
        double len=norm(sx,sy);
        if(len>hit){
            for(int j=0;j<n;++j){
                int k=j<odd?j:j+u-odd;
                gap=std::max(gap,sx*(x-p[k])+sy*(y-p[k+pitch]));
            }
            err+=gap*(1-hit/len)/n;
        }
    }
    dst[1]=(init-loss)*1000/(30*n);
    dst[5]=err*1000/30;
}
} // namespace

EXPORT int paired_median(int clouds,int n,const double* z,double* out) noexcept {
    try {
        med(z,clouds,n,1,out);
        return 0;
    } catch(...){return -1;}
}

EXPORT int paired_score(int both,int N,int H,int G,int J,
        const int32_t* group,const int32_t* cuts,const double* menu,
        const double* prior,const double* eps,double* out) noexcept {
    try {
        const int odd=both?(J+1)/2:0,u=(odd+3)/4*4,v=(J-odd+3)/4*4,pitch=u+v;
        const int width=both?132:5, nt=workers(N);
        std::vector<double> centers,sub;
        if(both){
            centers.resize(size_t(H)*G*61);sub.resize(centers.size());
            med(eps,H*G,J,1,centers.data());med(eps,H*G,J,2,sub.data());
        }
        const double zero[60]={};
        std::vector<double> work(size_t(nt)*pitch*60);
#pragma omp parallel for schedule(dynamic,1) num_threads(nt)
        for(int i=0;i<N;++i){
            double* t=work.data()+size_t(slot())*pitch*60;
            for(int h=0;h<H;++h){
                size_t row=size_t(i)*H+h,g=size_t(h)*G+group[i];
                double* dst=out+row*width;
                for(int f=0;f<60;++f){
                    double shift=prior[row*60+f];
                    const double* e=eps+g*J*60+f;
                    double* p=t+size_t(f)*pitch;
                    for(int j=0;j<odd;++j)p[j]=shift+e[120*j];
                    std::fill(p+odd,p+u,0.);
                    for(int j=0;j<J-odd;++j)p[u+j]=shift+e[both?60+120*j:60*j];
                    std::fill(p+u+(J-odd),p+pitch,0.);
                    if(both){
                        dst[6+f]=shift+centers[g*61+f];
                        dst[72+f]=shift+sub[g*61+f];
                    }
                }
                const Pair init=cost(t,pitch,u,zero);
                dst[1]=0;
                for(int arm=0;arm<2;++arm){
                    int first=cuts[2*i+arm],last=cuts[2*i+arm+1];
                    double best=-std::numeric_limits<double>::infinity(),bo=best;
                    int ix=-1,iy=-1;
                    for(int j=first;j<last;++j){
                        const double* m=menu+size_t(j)*60;
                        const Pair loss=cost(t,pitch,u,m);
                        double pad=0;
                        if(pitch!=J)for(int f=0;f<60;f+=2)pad+=norm(m[f],m[f+1]);
                        double score=(init.first-(loss.first-(pitch-J)*pad))*1000/(30*J);
                        if(score>best){best=score;ix=j-first;}
                        if(both){
                            double so=(init.second-(loss.second-(u-odd)*pad))*1000/(30*odd);
                            if(so>bo){bo=so;iy=j-first;}
                        }
                    }
                    const double nan=-std::numeric_limits<double>::quiet_NaN();
                    dst[2*arm]=ix<0?nan:best;dst[3+arm]=ix;
                    if(both){dst[66+2*arm]=iy<0?nan:bo;dst[69+arm]=iy;}
                }
                if(both){
                    correction(t,pitch,odd,u,J,init.first,dst);
                    correction(t,pitch,odd,u,odd,init.second,dst+66);
                }
            }
        }
        return 0;
    } catch(...){return -1;}
}

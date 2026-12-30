from math import fsum,dist
import sys
print('Independent little cases, Python',sys.version,'mm')
def group(m,truth,n):
    k={200:80,201:80,101:40}[n]
    Q=[-1.]*k+[0.]*(n-2*k)+[1.]*k
    p=(m[0]+1,m[1]);t=(m[0],m[1]+.8)
    def risk(d,axis):
        return fsum(dist(d,(m[0]+(x if axis==0 else 0),m[1]+(0 if axis==0 else x))) for x in Q)/n
    G=lambda d:risk((0,0),truth)-risk(d,truth)
    a=int(risk((0,0),0)-risk(p,0)>.05)
    b=int(dist((0,0),m)-dist(m,t)>.05)
    assert risk(p,0)<risk(t,0) and dist(t,m)<dist(p,m)
    z=G(p)-G(t)
    return [a,b,a*z,z,a*G(p)-b*G(t)]
for n in (200,201,101):
    H=group((2.,2.),0,n);L=group((.9,0.),1,n)
    A,F,P=[(a+b)/2 for a,b in zip(H[2:],L[2:])]
    print('size',n,'gates high/low',H[:2],L[:2],'expected [1,1] [0,1], frozen,forced,own',A,F,P,'expected +,-,-')
    assert H[:2]==[1,1] and L[:2]==[0,1] and A>0 and F<0 and P<0
    if n==200:
        assert abs(A-.09225)<1e-5 and abs(F+.09344)<1e-5
    # Single-axis, empirical point vs distribution
    a={200:98,201:98,101:49}[n]
    Q=[2]*a+[3]*(n-a)
    j=lambda d:fsum(abs(d-t) for t in Q)/n
    m=Q[n//2];mu=fsum(Q)/n
    q=j(3.2)-j(2)
    h=abs(2-m)-abs(3.2-m)
    print('gain + sacrifice, r+displacement, 2r',q+h,j(m)+abs(mu-m),2*j(m),'expected equal')
    assert abs(q+h-2*j(m))<1.e-12 and abs(q+h-(j(m)+abs(mu-m)))<1.e-12
print('PASS')
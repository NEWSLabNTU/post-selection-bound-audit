"""Exhaustive guard sensitivity of second synthetic null for all training mixtures through N=3250.
No external inputs. r7 #24 and #26: effect of 0.001-mm smoothing, all rational sign fractions.
Compute in the variable r = remaining horizontal residual of majority type; from [0,300].
Symmetry reduces to T+ >= T-. All residual vectors have length >= 0.1 mm.
"""
import numpy as np
print('numpy',np.__version__,'criterion .001 mm; synthetic plateau, 1 to 3250 training rows')
tiny=1e-6
mn=1e99
worst=np.zeros(6)
pairs=rows=0
for n0 in range(1,3251,100):
    ns=np.arange(n0,min(n0+100,3251))[:,None]
    ds=np.arange(0,ns.max()+1)[None,:]
    i,j=np.where((ds<=ns)&((ds+ns)%2==0))
    q=ds[0,j]/ns[i,0]
    p=(1+q)/2
    rows+=len(q);pairs+=len(q)+(q>0).sum()
    l=np.zeros_like(q);h=np.full_like(q,300.)
    for k in range(57):
        a=(l+h)/2
        b=a-600;u=(a-300)/200
        r=np.sqrt(a*a+.01+tiny);s=np.sqrt(b*b+.01+tiny);m=np.sqrt(u*u+1+tiny)
        g=2600*(p*a/r+(1-p)*b/s)+.5*u/m
        h,l=np.where(g>0,a,h),np.where(g>0,l,a)
    a=np.where(q==0,300.,a);b=a-600;u=(a-300)/200
    r=np.sqrt(a*a+.01+tiny);s=np.sqrt(b*b+.01+tiny);m=np.sqrt(u*u+1+tiny)
    H=26e4*(.01+tiny)*(p/r**3+(1-p)/s**3)+.25*(1+tiny)/m**3
    eta=(.5*60*u/m**3)/H
    # X-projected smooth score is zero analytically. Check computed magnitude of its residue.
    station=abs(2600*(p*a/r+(1-p)*b/s)+.5*u/m)/30
    # smoothed vs raw unit direction along entire residualized S, two independent choices of T,W
    deltas=[]
    for v,R in ((a,r),(b,s)):
        for W in (-1,1):
            dv=-2600*v*eta*(1/R-1/np.hypot(v,.1))
            du=(-.5*u*eta-60)*(1/m-1/np.hypot(u,1))
            dw=(60+6*W)*(100/np.sqrt(10000+tiny)-1)
            deltas.append(np.max(abs(dv+du+dw))/30)
    # dual from smoothed optimizer, analytic gap no more than eps^2/(2*rmin).
    mn=min(mn,H.min()/30)
    worst=np.maximum(worst,[np.max(station),max(deltas),np.max(abs(eta)),np.max(abs(2600*eta)),np.max(abs(1-m**-1)),np.max(q)])
print('mixtures via symmetry',rows,'ordered types',pairs,'expected',3250*3253//2)
print('minimum curvature first column with smoothing',mn,'expected positive')
print('max stationarity residual',worst[0],'expected near zero')
print('max actual observed absolute smooth-minus-raw slope',worst[1],'compare .001')
print('exact-arithmetic dual gap bound',tiny/(2*.1),'compare .001')
print('max |eta1|',worst[2],'max q',worst[5])
print('identity substitution S=cXj: h = cH[:,j], H positive definite by independent support, eta=c e_j, residualized S zero.')
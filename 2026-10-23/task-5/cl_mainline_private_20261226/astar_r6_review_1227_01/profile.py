"""Independent refit check, one speed-by-evaluation block.
For tau=0 there are only two observable training types. Integrate all n+1 possibilities.
For tau>0 the mean derivative at zero is unchanged, NOT the whole curve."""
import numpy as np, math,sys
print(sys.version,np.__version__,sys.argv)
def masses(n):
    p=np.arange(n+1)/n
    q=np.array([math.comb(n,i)/2**n for i in range(n+1)])
    assert abs(q.sum()-1.)<1.e-12
    return p,q
def expected(p,q,t):
    # Fit a free signed horizontal distance in physical units by the training score.
    a=100-60*t
    b=100+60*t
    left=-np.full_like(p,200.)
    right=-left
    for j in range(58):
        x=(left+right)/2
        sc=p*(a-x)/np.hypot(a-x,b)-(1-p)*(a+x)/np.hypot(a+x,b)
        left=np.where(sc>0,x,left)
        right=np.where(sc<0,x,right)
    per=(np.hypot(a-x,b)+np.hypot(a+x,b))/2
    return q@per,np.hypot(a,b),x
for n in [325,650,1300,2600,5200]:
    p,q=masses(n)
    E,F,d=expected(p,q,0)
    qp,qm=np.hypot(100-d,100.),np.hypot(100+d,100.)
    # Orthogonal-response derivative evaluated independently of the finite steps.
    a=p/qp**3
    b=(1-p)/qm**3
    shift=60*((2-d/100)*a-(2+d/100)*b)/(a+b)
    z=-.5*(60*d*(1/qp-1/qm)+shift*((100-d)/qp-(100+d)/qm))
    dz=q@z
    eps=1.e-4
    Er,Fr,dr=expected(p,q,eps)
    El,Fl,dl=expected(p,q,-eps)
    print('train count, slope by two re-fits, slope by H, local expansion, profiled true slope',n,(El-Er)/(2*eps),dz,4*60/math.sqrt(2)/n,(Fl-Fr)/(2*eps))
    print('absolute difference expected <=1e-6 observed',abs(dz-(El-Er)/(2*eps)))
    assert abs(dz-(El-Er)/(2*eps))<1.e-6
    if n==1300:
        print('t, gain at trained rule vs Bc(0), gain at population optimizer vs F(0), decrease in misfit')
        for t in [0,.001,.0025,.005,.01,.1]:
            e,f,_=expected(p,q,t)
            print(t,'%.10f %.10f %.10f'%(E-e,F-f,(E-F)-(e-f)))
        print('Training optimism is not needed here: the test set is the exact population.')
print('RESULT: PASS')
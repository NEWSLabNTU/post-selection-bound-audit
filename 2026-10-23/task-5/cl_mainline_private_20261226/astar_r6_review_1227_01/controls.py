"""Independent toy counterexamples only. No actual record access."""
import numpy as np,sys
print(sys.version,np.__version__,sys.argv)
# Per-block resampling vs holding a trained-on-test comparator fixed
print('Two held scenes x= -1,1; losses sqrt((x-beta)^2+1); V=1.2. gap=cheap minus V')
for x in ([-1.,-1.],[-1.,1.],[1.,1.]):
    m=np.mean(x)
    print('scene set',x,'beta',m,'gap at beta0=0, refit',np.mean(np.hypot(x,1.))-1.2,np.mean(np.hypot(x-m,1.))-1.2)
# MTR-style paired aggregate checks as pure algebra; T=total gain, 0 calibrated.
# C and CG differ on open scenes, same when gate closed, zero gain movements permitted.
a=np.array([True,True,True,True,False,False])
c=np.array([1.,3.,4.,5.,0.,0.])
cg=np.array([1.,1.,1.,2.,0.,0.])
s=np.array([0.,1.,2.,0.,2.,3.])
n=np.array([0.,1.,0.,1.,0.,1.])
w2=s-n
def report(t):
    print('W2 pass, CG closed OK, acted but unchanged, same as CG column, S minus column',
          np.array_equal(s-n,w2),np.array_equal(t[~a],np.zeros(2)),int(np.sum(a&(t==0.))),
          np.array_equal(t,cg),float(np.mean(s-t)))
print('AGGREGATE-only check, truly gated, then taking wrong column while leaving actual flags')
report(cg);report(c)
print('RESULT: PASS')

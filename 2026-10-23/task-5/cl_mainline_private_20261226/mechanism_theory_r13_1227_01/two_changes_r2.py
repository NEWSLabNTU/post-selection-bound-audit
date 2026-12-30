"""Closed-control R13 tests. No protected experiment rows. Unit in mm; identical frames may be copied 30 times."""
from pathlib import Path
import hashlib
from fractions import Fraction as F
import numpy as np
for f,h in [["cl1329_keyan11\\da29\\r2\\collect_01\\fit29\\cl298_core.py","9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468"],["cl1329_keyan11\\da29\\r2\\collect_01\\fit29\\cl259_core.py","cbd7725a2a193e5c922b9d16951b07b9d937097992de75c05d666c466d319bae"]]:
    a=hashlib.sha256(Path(f).read_bytes()).hexdigest()
    print('source',f,a,'expected',h)
    assert a==h
def ck(n,x,t):
    print(n,'observed',x,'expected',t)
    assert np.allclose(x,t,rtol=1e-11,atol=1e-12)
q=lambda x:np.quantile(x,.025)
# Rebuild from the distribution of the number of plus signs at identical 100-scene support.
g=np.random.default_rng(270013).binomial(100, .5, size=2000)
x=(21+2*g-100)/100
y=(21-2*g+100)/100
small=np.minimum(x,y)
ck('IUT Qx Qy minQ Qmin',[q(x),q(y),min(q(x),q(y)),q(small)],[.03,.01,.01,-.01])
print('nonpositive x, y, positive joint',np.count_nonzero(x<=0),np.count_nonzero(y<=0),np.count_nonzero(small>0),'contrast threshold joint',1950)
ck('joint threshold met',np.count_nonzero(small>0)>=1950,False)
# Under null difference events: two normal margins perfectly anti-correlated,
# inflated interval decisions possible vs old procedure (deterministic case above).
# Z: target=(1,0), direct columns along y only, V motion (.5,0), W=(1,0).
# All draws identical. Columns can be repeated across all seeds, speed groups and folds.
ck('both separated, yet joint fails',[1-.5,0-.5],[.5,-.5])
# Counterexample to an overall bound carrying over to Z or vice versa
# Per 4 scenes: A 3: u=(0,.1), CG along x, N=0, w=(0,1), v=(0,.1).
# Z 1: u=(0,1), p_G along x only; w=(0,1), v=(0,.8).
# Separate actual CG directions free; best x=0. Minimize weighted absolute residual.
# Common donor coefficient minimizes at median .1, Z-only 1. V=0.05.
res=lambda a,z:np.array([.75*abs(.1-a),.25*abs(1-z)])
p=.1
ck('common Z after V / individual Z after V / W Z after V',
   [res(p,p)[1]-.05,res(p,1)[1]-.05,res(1,1)[1]-.05],[.175,-.05,-.05])
ck('unpartitioned choice is optimal',res(p,p).sum()<=min(res(0,0).sum(),res(1,1).sum()),True)
# reverse assertion: even with proper separate weights, all groups need not pass when one does.
# A u=y-axis: 1, CG along x, W=-1, v=.9 ; Z u=1, W=1, v=.8.
ck('both groups fitted independently: global positive but Z negative',[.75*(1-.1)+.25*(0-.2),.25*(0-.2)],[.625,-.05])
# 6 equally weighted classes: loss |1-a| + |1-.6a| per positive pair.
# Direct minimum at 1 (weighted median), donor alone, mixture weight .4.
p=np.array([1.,1.,.6,.6,0.,0.])
w=np.array([0.,0.,1.,1.,0.,0.])
v=np.array([1.,1.,1.,1.,0.,0.])
loss=lambda a,b:np.abs(v-a*p-b*w).mean()
ck('6class exact optimistic oracle gains / small / mixed gap',[loss(0,0),loss(0,0)-loss(1,0),loss(0,0)-loss(0,1),min(loss(1,0),loss(0,1)),loss(1,.4)],[2/3,8/15,1/3,2/15,0])
rng=np.random.default_rng(122713); c=rng.multinomial(6,np.ones(6)/6,size=2000)
# exact optimum for K2 per draw and two witnesses for K3
d2=np.min([c@np.abs(v-a*p)/6 for a in (0,1,5/3)],0); dW=c@np.abs(v-w)/6
r3=c@np.abs(v-p-.4*w)/6
ck('6class draws nesting violations',np.count_nonzero(r3>np.minimum(d2,dW)+1e-12),0)
# exact, positive action cost; shortcut of negative donor weight is illegal
ck('sign test u=x, direct along y, donor=-x, v=.75x: nonnegative vs signed',
   [abs(1-0*(-1))-.25,abs(1-(-1)*(-1))-.25],[.75,-.25])
# Exact polar witnesses on this cone: p_G=y, w=-x/4. V=(.0004,0); u=(1,0).
# exact common optimal q=(1,0) or use feasible (.9992,0) for K2.
u=F(1); V=F(2499,2500); l2=F(1249,1250); l3=F(1); W=F(5,4)
assert 0<l2<=l3<=1 and l3*(-F(1,4))<=0 and u-l2<F(1,1000)
ck('valid certified endpoints: K2, W, K3, inherited K2',
    [float(t-V) for t in (l2,W,l3,max(l2,l3))],[-.0004,.2504,.0004,.0004])
# For the same arm and group, unbounded importance in a single state must not be confused with signed slope
# 8 classes all depend on prior. 1st case gain, direct constant, W moved at 2nd.
vv=np.eye(8)[0]; ww=np.eye(8)[1]
# at a=b=0 polar [1,0,-1,0,...] works
z=np.array([1,0,-1,0,0,0,0,0])
ck('pure prior construction movement residual by dual and primal',[z.sum(),z@ww,z@vv/8,np.abs(vv).mean()],[0,0,.125,.125])
print('RESULT: PASS')
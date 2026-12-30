"""Registered text, property 25/29 reprojection. python -B direction25.py."""
import sys
from pathlib import Path
from hashlib import sha256
for p,h in [(Path(__file__).with_name('witness.py'),'1b43956ae975b5f00b61a5035d7bc8546427be445c74b937aa40305330aef27e'),(Path(r'cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r15_THREE_TABLES.md'),'8048eabd9287861f8028ad00d7c359b7d28b2e70f361cfefaf6a955b8b7098f2')]:
    obs=sha256(p.read_bytes()).hexdigest()
    print(p,obs,'expected',h);assert obs==h
from witness import *
print(sys.version,np.__version__)
x=np.array([[[1.,0.]],[[1.,0.]]])
b=np.array([[[0.,0.]],[[2.,0.]]])
u=np.array([[[2.,1.]],[[0.,1.]]])
v=x+np.array([0.,.5])
c=np.ones(2,dtype=np.int64)
q=unit(u-x)
for name,X,free,opt,zz in [
  ('three columns',np.stack([x,b,x],axis=-1),[0],math.sqrt(2),q),
  ('add dependent nonnegative sum',np.stack([x,b,x,x+b],axis=-1),[0],math.sqrt(2),q),
  ('permute dependent sum',np.stack([x+b,x,b,x],axis=-1),[1],math.sqrt(2),q),
  ('add dependent FREE sum; this actually enlarges family',np.stack([x,b,x,x+b],axis=-1),[0,3],1.,unit(u-(2*x-b))),
  ('release original positive constraint',np.stack([x,b,x],axis=-1),[0,1],1.,unit(u-(2*x-b)))]:
    L,info=Proof(X,u,free,True).cert(c,zz,audit=True)
    L/=2
    U=fixed(c,ade_up(u-v))/2
    print(name,'L',L,'numeric',float(L),'expected optimal',opt,'gap',opt-float(L),'L-Vup',float(L-U),'expected',opt-math.sqrt(1.25))
    assert 0<=opt-float(L)<2.e-9
    assert (L>U)==(opt>math.sqrt(1.25))
z=np.trunc(q*Q).astype(np.int64)
g=F(int(np.sum(z[:,0,0]))*2+int(np.sum(z[:,0,1])),4*Q)
N=F(1,2)
print('g for original, N',float(g),float(N),'expected',1/math.sqrt(8),.5)
assert abs(float(g)-1/math.sqrt(8))<1e-9
print("RESULT: PASS")
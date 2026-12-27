from base25 import *
import numpy as np,dataclasses
sys.path.insert(0,str(U))
from k6r3.fixed19 import Fixed,cross,reduce_cells
C=Y/'dense'
old=g(11);new=C/'k6r3/capture19.py'
def split(f,sep):
 a,b=t(f).split(sep,1)
 return a,b[b.index('    ids='):].split('\n\n\ndef first_kept')[0].strip()
assert split(old,'    extra=')==split(new,'    need(not short')
print('Before/after controls same source, including gate, tap, fit, refit, and selection')
def function(f,n):
 return next(k for k in ast.parse(t(f)).body if getattr(k,'name','')==n)
f=next(U.rglob('items18.py'))
gate={}
exec(compile(ast.Module(body=[function(f,'usability_gate')],type_ignores=[]),str(f),'exec'),{'math':math},gate)
for upper,passed in [(-1e-12,True),(0,False),(1e-12,False),(None,False)]:
 r=gate['usability_gate']({'model_minus_CV':dict(n=15,mean=-1.,ci95=[-2.,upper])})
 assert r['pass']==passed
print('strict CV boundary PASS',h(f))
rng=np.random.default_rng(2500)
def independent(policy,y):
 x=np.hypot(*(policy.other-y[:,None]).transpose(3,0,1,2)).mean(axis=2)*1000
 return np.stack([x[:,0]-x[:,1],x[:,1]-x[:,2]],axis=-1)
def policy(key):
 y,r,c,d=rng.normal(size=(4,5858,30,2))
 c[::3]=0;d[::5]=0
 other=np.stack([y+r,y+r-c,y+r+d],axis=1)
 p=Fixed(key,y,r,c,d,other,np.zeros((len(y),2)),int((d!=0).any((1,2)).sum()))
 return Fixed(key,y,r,c,d,other,independent(p,y),p.acted)
for view in ('F0-29','F0-36-weight6'):
 arrays=[];refs=[]
 for seed in (20261006,20261007,20261008):
  bg=policy((seed,view));z=policy((seed,view))
  result=cross(bg,z)
  exp=np.stack([z.diag,bg.diag,*[independent(p,x.y) for p in (z,bg) for x in (z,bg)]],axis=-1)
  np.testing.assert_allclose(result,exp,rtol=0,atol=1e-6)
  arrays.append(result);refs.append(exp)
 values=reduce_cells(arrays)
 np.testing.assert_allclose([dataclasses.astuple(values[k]) for k in ('W4','W2')],np.mean(refs,axis=0).mean(0),rtol=0,atol=1e-6)
 bad=z.other.copy();bad[0,1,:,:]+=100
 try:cross(bg,Fixed(z.key,z.y,z.r,z.c,z.d,bad,z.diag,z.acted))
 except ValueError:pass
 else:raise AssertionError('undetected physical change')
 print(view,'3 synthetic seeds x 5858 rows; W4/W2 g11,g10,g01,g00 fixed policies + independent check + seed mean PASS, corruption rejected')
print('Synthetic arithmetic only. No actual score_ext fit, training bank, private inputs or production paths used.')

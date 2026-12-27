from pathlib import Path
import sys,os,hashlib,importlib.util,numpy as np,time,inspect
from types import SimpleNamespace as NS
from numpy.random import default_rng
q=Path('cl1325_keyan10/work/verify25.py')
assert hashlib.sha256(q.read_bytes()).hexdigest()=='7050edc073fafcc78f89ded337b8b1ab506fa53209819409f8fbde0546673fea'
f=q.read_text()
gp=Path('cl1324_keyan10/dense/numeric_a02_r2/cl436_womd_reader_implementation/k31_cl1027/cl1114_h/policies/policies.py')
assert hashlib.sha256(gp.read_bytes()).hexdigest()=='23fa02647aa2c3fc865d7d3c90c65d8f9f347d82ad8f598907323a9829b4b455'
spec=importlib.util.spec_from_file_location('policies',gp)
p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p)
import torch
rng=default_rng(225)
exec(f[f.index('def controls():'):f.index(' N=len(scenes);')]+' return scenes,history\n')
scenes,history=controls()
c=p.core
cfg=c.Config()
print(sys.version,np.__version__,torch.__version__,cfg.as_dict(),hashlib.sha256(Path(c.__file__).read_bytes()).hexdigest())
# Measure the original training loop from step 11 through 110. No output use.
source=inspect.getsource(c.train)
assert source.count('            opt.step()')==2
source=source.replace('            opt.step()', '            opt.step()\n            if step in (10,110): marks.append(tick())')
env=dict(vars(c),tick=time.perf_counter_ns,marks=[])
exec(source,env)
for si,s in enumerate(c.SYSTEMS):
 d,l,_,_=p.tables(scenes,history,s)
 a=si;b=si+1
 days=set(range(len(d.day_names)))-d.fold_days(a)-d.fold_days(b)
 for policy in c.LEARNED[si:]+c.LEARNED[:si]:
  marks=env['marks']=[]
  log=[]
  env['train'](d,l,si,policy,days,c.derived_seed(s,a,b),cfg,110,log)
  print(s,policy,log[0]['train_rows'],(marks[1]-marks[0])/1e6/100,'ms/step')
"""Offline only. Synthetic histories and observations. No site paths opened."""
import sys,types,io,os,json
from pathlib import Path
from types import SimpleNamespace as NS,ModuleType
from unittest.mock import patch
from contextlib import contextmanager
import numpy as np
w=Path(__file__).resolve().parent
app=w.parent/'review7/code';cpu=w.parents[1]/'cl1309_mt_a02_bound/code'
sys.path[:0]=[str(app),str(cpu)]
for n in ('fcntl','resource'):sys.modules[n]=ModuleType(n)
sys.modules['h5py']=h=ModuleType('h5py')
import cl254_core as K,check_train,train,history,origin241,parent241,private_io as prv,roles,contract as c,cpu_origin
from cpu_origin import pack,sha
from cl131 import cache_build as CB
h.HardLink=type('HardLink',(),{})
class DS:
 is_virtual=False;external=False
 def __init__(self,a):
  self.a=np.array(a)
  self.shape=self.a.shape;self.dtype=self.a.dtype
 def __getitem__(self,k):return self.a[k]
h.Dataset=DS
class G(dict):
 def get(self,n,getlink):return h.HardLink()
data=c.tables(cpu);pins,rows,_=origin241.tables(*data)
pin=pins[0];role=list(parent241.schedule(*data))[2]
keys=[(r['root_id'],'synthetic'+str(i),'ego') for i,r in enumerate(rows)]
roster=sha(pack(keys))
src=w/'sample03/predictions.private'
req=dict(run=c.RUN,role='pair',seed=role.seed,origin=c.CLOSED,roster=roster,ego=len(keys),pin=sha(pack(pin)),source=sha(pack(roles.original(pin))),start=c.START,predictions=sha(src.read_bytes()),prediction_close=sha(b'fixture'))
att=NS(request=req,grant=sha(pack(req)),array_bytes=c.SIZES,check_namespace_and_grant=lambda st:st.seed==role.seed)
class Index:
 count=len(keys)
 @contextmanager
 def ordered_keys(self,p):yield iter(keys)
class Pair(roles.Pair):
 def __init__(self,a,st,p):
  roles.Role.__init__(self,a,st,p)
  self.index=Index()
 def training_bytes(self,*a):return b'fixture'
 @contextmanager
 def training_snapshot(self,r,role):
  i=rows.index(r)
  q=np.zeros((32,21,39),dtype=np.float32);q[0,:,32]=np.arange(21)/10;q[0,:,35]=i+1
  g=G(scenario_id=DS(keys[i][1]),center_objects_id=DS(keys[i][2]),track_index_to_predict=DS(0),
        obj_trajs=DS(q),obj_trajs_mask=DS(np.ones((32,21),bool)),center_gt_trajs_mask=DS(np.ones(60,bool)),
        center_gt_trajs=DS(np.full((60,4),i,dtype=np.float32)))
  class H(dict):
   mode='r';filename=r['train_mtr_241'];id=NS(links=NS(get_info=lambda n:NS(type=0,u=1)))
  yield H(record=g)
prv.OUT=w/sys.argv[1]
prv.OUT.mkdir()
import calibration
def mapped(name):return src if str(name)=='/input/predictions.private' else Path(name)
with patch.object(roles,'Pair',Pair),patch.object(prv,'Path',mapped),patch.object(cpu_origin,'syncdir',lambda *a:None),patch.object(calibration,'checked',lambda b,h:b),patch.object(train,'bind',lambda *args:{k:{'record_key':'record'} for k in keys}):
 receipt=roles.dispatch(att,role,pin,NS(train=train,check_train=check_train,K=K,CB=CB),data)
assert receipt==sha((prv.OUT/'candidate.json').read_bytes())
assert json.loads((prv.OUT/'fit.private').read_bytes())['support']==[10]*10
print('synthetic 100 rows through PairIO, calibration.pairs, cl254_core, train.residuals, dual_table, candidate OK')

